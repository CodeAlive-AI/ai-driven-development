#!/usr/bin/env python3
"""Set algebra over what tests execute and which seeded faults they detect.

The deterministic half of a Thanos pass (references/thanos-signals.md). It measures. It
never decides: every output is a fact about one recorded run, not a verdict on a test.
Standard library only, Python 3.9+.

  suite_overlap.py import lcov-dir DIR [--branches]            > cover.jsonl
  suite_overlap.py import go-cover-dir DIR                     > cover.jsonl
  suite_overlap.py import coverage-py .coverage [--branches]   > cover.jsonl
  suite_overlap.py import mutation-report mutation.json        > kills.jsonl
  suite_overlap.py facts --cover cover.jsonl [--kills kills.jsonl] [--cost cost.jsonl]
                         [--levels levels.jsonl [--suite-cover runs.jsonl]]
  suite_overlap.py delta --cut cut.txt --cover cover.jsonl [--kills kills.jsonl]
  suite_overlap.py witness --pairs records/*.jsonl --cover cover.jsonl [--kills kills.jsonl]

Give facts, delta and witness the runner's own list with --tests executed.txt: a record
for a test the runner did not execute (a whole-suite profile left among the per-test ones)
would otherwise stand as a test that survives every cut.

Normalized inputs, one JSON object per line:

  cover  {"test": "<id>", "units": ["<file>:<line>", ...]}
         A unit is whatever was measured: a line, a branch, a function. An empty list is a
         fact (the test executed no measured code). A test that is absent is unknown.
  kills  {"mutant": "<id>", "status": "Killed", "covered_by": [<test id>, ...] or null,
          "killed_by": [<test id>, ...]}
         A record with killers and no status is Killed. One with neither is unknown: say
         "Survived" for a fault that every test let through.
  cost   {"test": "<id>", "seconds": 1.25}
  levels {"test": "<id>", "level": "integration"}
         The id may end in "*" to name every test with that prefix. An exact id wins over a
         prefix, and a longer prefix over a shorter one. --level-order lists the levels from
         the lowest up, and names joined by "=" share a rank. A test with no level, or with a
         level outside the order, is compared with nothing and stands for no lower test.
  suite-cover  cover records of whole runs (a lower suite recorded as one run), each named in
         levels. A run counts as code run at its level and is no test: it gets no facts.
  cut, accept, only, tests: one id per line, or {"test": "<id>"} / {"tests": ["<id>", ...]}.
         An accept entry is a unit, a mutant, or a cut test known not to run (skipped, off
         on this platform). It may end in "*" to accept every name with that prefix.
  pairs  {"test": "<cut id>", "witness": ["<id>", ...]}, or the verdict records of Thanos
         workers as they are: {"v": "delete", "cases": ["<id>", ...], "witness": [...]}. A
         record with no witness is skipped, and so is a verdict outside --verdicts.

Test ids must be the same strings in every input. Rename them first when tools differ.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sqlite3
import sys
from collections import Counter, defaultdict

# A timed-out mutant was stopped by the suite, by a test nobody can name: it counts as
# detected for the suite and never for or against one test.
DETECTED = {"Killed", "Timeout"}
CONCLUSIVE = {"Killed", "Survived"}
# The ranks thanos_gate.py gives the same level names.
DEFAULT_LEVEL_ORDER = "unit,component,integration=contract,e2e"


def die(message):
    print(f"suite_overlap: {message}", file=sys.stderr)
    sys.exit(2)


def strings(value, where, field):
    """A list of non-empty strings. A bare string here would be read letter by letter."""
    if not isinstance(value, list) or not all(isinstance(item, str) and item for item in value):
        die(f"{where}: \"{field}\" must be a list of non-empty strings")
    return value


def name_of(record, where, field):
    value = record.get(field)
    if not isinstance(value, str) or not value:
        die(f"{where}: \"{field}\" must be a non-empty string")
    return value


def read_jsonl(path):
    try:
        handle = open(path, encoding="utf-8")
    except OSError as exc:
        die(f"cannot read {path}: {exc}")
    with handle:
        for number, line in enumerate(handle, 1):
            line = line.strip()
            if not line:
                continue
            try:
                record = json.loads(line)
            except json.JSONDecodeError as exc:
                die(f"{path}:{number}: not JSON: {exc}")
            if not isinstance(record, dict):
                die(f"{path}:{number}: expected an object")
            yield number, record


def read_ids(path):
    ids = []
    try:
        handle = open(path, encoding="utf-8")
    except OSError as exc:
        die(f"cannot read {path}: {exc}")
    with handle:
        for number, line in enumerate(handle, 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if line.startswith("{"):
                try:
                    record = json.loads(line)
                except json.JSONDecodeError as exc:
                    die(f"{path}:{number}: not JSON: {exc}")
                where = f"{path}:{number}"
                if not isinstance(record, dict) or not ("test" in record or "tests" in record):
                    die(f"{where}: expected {{\"test\": id}} or {{\"tests\": [ids]}}")
                if "test" in record:
                    ids.append(name_of(record, where, "test"))
                if "tests" in record:
                    ids.extend(strings(record["tests"], where, "tests"))
            else:
                ids.append(line)
    return ids


class Cover:
    """Tests and the units each one executed, with units interned to integers."""

    def __init__(self):
        self.unit_index = {}
        self.units = []
        self.sets = {}

    def add(self, test, units):
        bucket = self.sets.setdefault(test, set())
        for unit in units:
            index = self.unit_index.get(unit)
            if index is None:
                index = len(self.units)
                self.unit_index[unit] = index
                self.units.append(unit)
            bucket.add(index)

    def inverted(self):
        inverted = [[] for _ in self.units]
        for test, bucket in self.sets.items():
            for index in bucket:
                inverted[index].append(test)
        return inverted


def load_cover(path):
    cover = Cover()
    for number, record in read_jsonl(path):
        where = f"{path}:{number}"
        cover.add(name_of(record, where, "test"), strings(record.get("units"), where, "units"))
    return cover


def not_in_run(cover, path):
    """Cover records for tests the runner did not execute, removed from the matrix."""
    if cover is None or not path:
        return []
    executed = set(read_ids(path))
    phantom = sorted(test for test in cover.sets if test not in executed)
    for test in phantom:
        del cover.sets[test]
    return phantom


def load_kills(path):
    mutants = []
    for number, record in read_jsonl(path):
        where = f"{path}:{number}"
        covered = record.get("covered_by")
        killers = set(strings(record.get("killed_by") or [], where, "killed_by"))
        status = record.get("status")
        if status is not None and not isinstance(status, str):
            die(f"{where}: \"status\" must be a string")
        mutants.append(
            {
                "id": name_of(record, where, "mutant"),
                # Killers with no status: killed. Neither: nobody said how it ended.
                "status": status or ("Killed" if killers else "Unknown"),
                "covered_by": None if covered is None else set(strings(covered, where, "covered_by")),
                "killed_by": killers,
            }
        )
    return mutants


def load_cost(path):
    cost = {}
    for number, record in read_jsonl(path):
        where = f"{path}:{number}"
        seconds = record.get("seconds")
        if isinstance(seconds, bool) or not isinstance(seconds, (int, float)):
            die(f"{where}: \"seconds\" must be a number")
        test = name_of(record, where, "test")
        cost[test] = cost.get(test, 0.0) + float(seconds)
    return cost


def load_levels(path):
    """The level each entry names: exact ids, and prefixes with the longest first."""
    exact, prefixes = {}, {}
    for number, record in read_jsonl(path):
        where = f"{path}:{number}"
        test = name_of(record, where, "test")
        level = name_of(record, where, "level")
        if test == "*":
            die(f"{where}: an entry of \"*\" alone gives every test one level: name a prefix")
        table, key = (prefixes, test[:-1]) if test.endswith("*") else (exact, test)
        if table.setdefault(key, level) != level:
            die(f"{where}: \"{test}\" already has the level \"{table[key]}\"")
    return exact, sorted(prefixes.items(), key=lambda item: (-len(item[0]), item[0]))


def level_of(test, exact, prefixes):
    if test in exact:
        return exact[test]
    for prefix, level in prefixes:
        if test.startswith(prefix):
            return level
    return None


def level_order(text):
    """Ranks from the lowest up. Names joined by "=" share a rank."""
    ranks = [[name.strip() for name in part.split("=")] for part in text.split(",")]
    names = [name for rank in ranks for name in rank]
    if len(ranks) < 2 or not all(names) or len(set(names)) != len(names):
        die(
            "--level-order needs two or more ranks, the lowest first, every level named once: "
            f"{DEFAULT_LEVEL_ORDER}"
        )
    return ranks


def unit_file(unit):
    """The file part of a unit id: src/a.py:12, C:\\src\\a.cs:12:3, src/a.py::name."""
    if "::" in unit:
        return unit.split("::", 1)[0]
    match = re.match(r"^(.*?):\d", unit)
    if match and match.group(1):
        return match.group(1)
    return unit.rsplit(":", 1)[0] if ":" in unit[2:] else unit


# ---------------------------------------------------------------- facts


def command_facts(args):
    cover = load_cover(args.cover) if args.cover else Cover()
    mutants = load_kills(args.kills) if args.kills else []
    cost = load_cost(args.cost) if args.cost else {}
    if not args.cover and not args.kills:
        die("facts needs --cover, --kills or both")
    for option in ("level_order", "suite_cover"):
        if getattr(args, option) is not None and args.levels is None:
            die(f"--{option.replace('_', '-')} needs --levels")
    if args.levels is not None and not args.cover:
        die("--levels needs --cover")

    sets = cover.sets
    inverted = cover.inverted()
    fanout = [len(tests) for tests in inverted]
    ubiquitous_from = max(args.common * len(sets), 10)

    signatures = defaultdict(list)
    for test, bucket in sets.items():
        if bucket:
            signatures[frozenset(bucket)].append(test)

    covered_mutants = Counter()
    inconclusive = Counter()
    killed_mutants = defaultdict(list)
    sole_kills = defaultdict(list)
    for mutant in mutants:
        for test in mutant["covered_by"] or ():
            covered_mutants[test] += 1
            if mutant["status"] not in CONCLUSIVE:
                inconclusive[test] += 1
        if mutant["status"] in DETECTED:
            for test in mutant["killed_by"]:
                killed_mutants[test].append(mutant["id"])
        if len(mutant["killed_by"]) == 1 and mutant["status"] in DETECTED:
            sole_kills[next(iter(mutant["killed_by"]))].append(mutant["id"])

    names = set(sets) | set(covered_mutants) | set(killed_mutants)
    executed = set(read_ids(args.tests)) if args.tests else set()
    names |= executed
    only = set(read_ids(args.only)) if args.only else None
    summary = Counter()
    across, rank = across_levels(args, names, cover, cost, executed) if args.levels is not None else (None, {})

    def nameable(test, other):
        # With levels, a card never names a case of a higher level: that a wider test runs
        # the same code is no reason to look at the narrower one. A case with no rank may be
        # that wider test, so it and a case with a rank never name each other.
        mine, theirs = rank.get(test), rank.get(other)
        if mine is None or theirs is None:
            return mine is theirs
        return theirs <= mine

    out = open(args.out, "w", encoding="utf-8") if args.out else sys.stdout

    for test in sorted(names):
        record = {"test": test}
        flags = []
        if test in cost:
            record["seconds"] = round(cost[test], 3)
        if across:
            fields, level_flags = across(test)
            record.update(fields)
            flags += level_flags

        if test in sets:
            bucket = sets[test]
            unique = sorted(cover.units[i] for i in bucket if fanout[i] == 1)
            same = sorted(
                other for other in signatures.get(frozenset(bucket), ()) if other != test and nameable(test, other)
            )
            supersets = []
            if bucket:
                rarest = min(bucket, key=fanout.__getitem__)
                supersets = [
                    other
                    for other in inverted[rarest]
                    if other != test
                    and len(sets[other]) > len(bucket)
                    and bucket <= sets[other]
                    and nameable(test, other)
                ]
                supersets.sort(key=lambda other: (len(sets[other]), other))
            record["units"] = len(bucket)
            record["unique_units"] = len(unique)
            if unique:
                record["unique_sample"] = unique[: args.sample]
            if same:
                record["same_as"] = same[: args.sample]
                record["same_as_n"] = len(same)
            if supersets:
                record["subsumed_by"] = supersets[:3]
                record["subsumed_by_n"] = len(supersets)
            near = nearest(test, sets, inverted, fanout, ubiquitous_from, args, nameable)
            if near:
                record["near"] = near
            if args.tests and test not in executed:
                # The recorder has a record the runner has no test for: a whole-suite
                # artifact or a stale one. Every unit it runs looks shared because of it.
                flags.append("not-in-run")
            if not bucket:
                flags.append("no-measured-code")
            elif unique:
                flags.append("unique-unit")
            if same:
                flags.append("same-signature")
            if supersets:
                flags.append("subsumed")
        elif args.cover and test in executed:
            # Executed, yet the recorder has nothing for it: unknown, not "ran no code".
            flags.append("not-in-cover")

        if mutants:
            record["mutants_covered"] = covered_mutants.get(test, 0)
            record["mutants_killed"] = len(killed_mutants.get(test, ()))
            if killed_mutants.get(test):
                flags.append("kills")
            if args.all_killers:
                record["sole_kills"] = len(sole_kills.get(test, ()))
                if sole_kills.get(test):
                    record["sole_kill_sample"] = sorted(sole_kills[test])[: args.sample]
                    flags.append("sole-killer")
                # Only when every mutant it covers ended as killed or survived: a timeout
                # or a crash may be this test's doing.
                if covered_mutants.get(test) and not killed_mutants.get(test) and not inconclusive.get(test):
                    flags.append("kills-nothing")

        record["flags"] = flags
        summary.update(flags)
        if only is None or test in only:
            out.write(json.dumps(record, ensure_ascii=False) + "\n")

    if out is not sys.stdout:
        out.close()
    parts = [f"{len(names)} tests", f"{len(cover.units)} units", f"{len(mutants)} mutants"]
    parts += [f"{flag}: {count}" for flag, count in sorted(summary.items())]
    print("suite_overlap facts: " + ", ".join(parts), file=sys.stderr)
    with_units = sum(1 for bucket in sets.values() if bucket)
    if with_units >= 3 and fanout and sum(1 for n in fanout if n == 1) >= 0.9 * len(fanout):
        print(
            "suite_overlap facts: warning: nearly every unit is run by exactly one test. "
            "Check that the recorder does not credit a unit to its first test only.",
            file=sys.stderr,
        )
    return 0


def across_levels(args, names, cover, cost, executed):
    """What each case above the lowest rank runs that no test of a lower rank runs.

    One direction only, on purpose: a lower test gets no fact about the cases above it. That a
    wide test also executes a function says nothing about whether anything checks it there.
    """
    ranks = level_order(args.level_order if args.level_order is not None else DEFAULT_LEVEL_ORDER)
    position = {name: index for index, rank in enumerate(ranks) for name in rank}
    exact, prefixes = load_levels(args.levels)
    level = {test: level_of(test, exact, prefixes) for test in names}
    rank = {test: position[name] for test, name in level.items() if name in position}
    sets = cover.sets

    # The lowest rank at which each unit is run. A record counts when it has a rank and
    # stands for a test of this run. What any other record runs may or may not be below.
    lowest = [None] * len(cover.units)
    measured = set()
    unplaced = set()

    def lower(index, mine):
        if lowest[index] is None or mine < lowest[index]:
            lowest[index] = mine

    placed = []
    for test, bucket in sets.items():
        if test not in rank or (args.tests and test not in executed):
            unplaced.update(bucket)
            continue
        placed.append(test)
        if bucket:
            measured.add(rank[test])
        for index in bucket:
            lower(index, rank[test])

    runs = Counter()
    for number, record in read_jsonl(args.suite_cover) if args.suite_cover is not None else ():
        where = f"{args.suite_cover}:{number}"
        name = name_of(record, where, "test")
        units = strings(record.get("units"), where, "units")
        its = level_of(name, exact, prefixes)
        if name in names:
            die(f"{where}: \"{name}\" is also a test in the other inputs: a whole run is no test")
        if its not in position:
            die(f"{where}: the levels file gives \"{name}\" no level of --level-order")
        runs[its] += 1
        if units:
            measured.add(position[its])
        for unit in units:
            if unit in cover.unit_index:
                lower(cover.unit_index[unit], position[its])

    above, groups = {}, defaultdict(list)
    for test in placed:
        mine = rank[test]
        if mine == 0:
            continue
        above[test] = frozenset(index for index in sets[test] if lowest[index] == mine)
        groups[(mine, above[test])].append(test)

    def say(message):
        print(f"suite_overlap facts: {message}", file=sys.stderr)

    counts = Counter(level.values())
    parts = [f"{name}: {counts[name]}" for name in position if counts[name]]
    say("levels: " + ", ".join(parts) + (f"; tests with no level: {counts[None]}" if counts[None] else ""))
    outside = sorted(name for name in counts if name is not None and name not in position)
    if outside:
        listed = ", ".join(f"{name}: {counts[name]}" for name in outside)
        say(f"levels outside --level-order, not compared: {listed}")
    if runs:
        say("whole runs counted below: " + ", ".join(f"{name}: {runs[name]}" for name in position if runs[name]))
    top = max((rank[test] for test in above if sets[test]), default=0)
    blind = Counter(level[test] for test in names if test in rank and test not in sets and rank[test] < top)
    if blind:
        listed = ", ".join(f"{name}: {blind[name]}" for name in position if blind[name])
        say(
            f"warning: tests with no coverage record sit below measured cases ({listed}). "
            "A remainder above them may be smaller than reported."
        )
    for index, names_of_rank in enumerate(ranks):
        mine = [test for test in above if rank[test] == index and sets[test]]
        if not mine:
            continue
        label = "/".join(name for name in names_of_rank if counts[name])
        if not any(other < index for other in measured):
            say(f"{label}: no test of a lower level ran measured code, so below_units is 0 for every case.")
        elif all(len(above[test]) == len(sets[test]) for test in mine):
            say(
                f"warning: no {label} case runs a unit that a lower level runs. "
                "Check that every runner names files the same way."
            )
        if len(mine) > 2:
            # What every case of a level runs tells no two of them apart. In a level of many
            # different cases it is start-up code; two cases of one route share the route.
            floor = set.intersection(*(sets[test] for test in mine))
            shared = sum(1 for unit in floor if lowest[unit] < index)
            if shared:
                say(
                    f"{label}: {len(floor)} units are run by every case of the level, {shared} of "
                    f"them also below. Where they are start-up code, a below_units of {shared} "
                    "shares nothing else with the tests below."
                )

    def facts_of(test):
        fields, flags = {}, []
        if level[test] is None:
            return fields, ["no-level"]
        fields["level"] = level[test]
        if test not in above:
            return fields, flags
        bucket, rest = sets[test], above[test]
        # A record with no rank, or of no test in this run, runs part of the remainder:
        # that part may be run below after all.
        unsure = not unplaced.isdisjoint(rest)
        fields["below_units"] = len(bucket) - len(rest)
        fields["above_units"] = len(rest)
        if rest:
            by_file = Counter(unit_file(cover.units[index]) for index in rest)
            top_files = sorted(by_file.items(), key=lambda item: (-item[1], item[0]))
            fields["above_files"] = dict(top_files[: args.sample])
            group = groups[(rank[test], rest)]
            same = sorted(other for other in group if other != test)
            if same:
                fields["same_above_as"] = same[: args.sample]
                fields["same_above_as_n"] = len(same)
                if all(member in cost for member in group):
                    fields["same_above_seconds"] = round(sum(cost[member] for member in group), 3)
                flags.append("same-above")
            if unsure:
                flags.append("below-unknown")
        elif bucket:
            flags.append("nothing-above")
        if bucket and len(rest) == len(bucket) and not unsure:
            flags.append("nothing-below")
        return fields, flags

    return facts_of, rank


def nearest(test, sets, inverted, fanout, ubiquitous_from, args, nameable):
    """Tests that share rare units with this one, by Jaccard over non-ubiquitous units."""
    bucket = sets[test]
    if not bucket or args.near <= 0:
        return []
    shared = Counter()
    for index in bucket:
        if fanout[index] <= args.fanout:
            for other in inverted[index]:
                if other != test and nameable(test, other):
                    shared[other] += 1
    mine = {i for i in bucket if fanout[i] <= ubiquitous_from}
    if not mine:
        return []
    scored = []
    for other, _ in shared.most_common(args.near * 4):
        theirs = {i for i in sets[other] if fanout[i] <= ubiquitous_from}
        both = len(mine & theirs)
        jaccard = both / (len(mine) + len(theirs) - both)
        if jaccard >= args.min_jaccard:
            scored.append((-jaccard, other, both))
    scored.sort()
    return [
        {"test": other, "jaccard": round(-negative, 3), "shared": both}
        for negative, other, both in scored[: args.near]
    ]


# ---------------------------------------------------------------- delta


def command_delta(args):
    if not args.cover and not args.kills:
        die("delta needs --cover, --kills or both")
    cut = set(read_ids(args.cut))
    accepted = read_ids(args.accept) if args.accept else []
    if "*" in accepted:
        die("an accept entry of \"*\" alone accepts every loss: name a prefix")
    accept_exact = {entry for entry in accepted if not entry.endswith("*")}
    accept_prefix = tuple(entry[:-1] for entry in accepted if entry.endswith("*"))

    def is_accepted(name):
        return name in accept_exact or (accept_prefix and name.startswith(accept_prefix))

    known = set()
    unclear = set()
    holders = defaultdict(lambda: {"units": [], "mutants": []})
    lost_units = []
    by_file = Counter()

    measured = None
    phantom = []
    if args.cover:
        cover = load_cover(args.cover)
        phantom = not_in_run(cover, args.tests)
        known |= set(cover.sets)
        measured = set(cover.sets)
        for index, tests in enumerate(cover.inverted()):
            if not tests or not cut.issuperset(tests):
                continue
            unit = cover.units[index]
            if is_accepted(unit):
                continue
            lost_units.append(unit)
            by_file[unit_file(unit)] += 1
            for test in tests:
                holders[test]["units"].append(unit)

    lost_kills, recheck, unattributed = [], [], []
    if args.kills:
        for mutant in load_kills(args.kills):
            known |= mutant["killed_by"] | (mutant["covered_by"] or set())
            if mutant["status"] not in DETECTED or is_accepted(mutant["id"]):
                continue
            killers, covering = mutant["killed_by"], mutant["covered_by"]
            if killers and not killers <= cut:
                continue
            if killers:
                # Every listed killer is cut. Another test may still kill it, unless the
                # matrix lists all killers or no covering test remains.
                certain = args.all_killers or (covering is not None and covering <= cut)
            elif covering is None:
                unattributed.append(mutant["id"])
                continue
            elif not covering & cut:
                continue
            else:
                certain = covering <= cut
            (lost_kills if certain else recheck).append(mutant["id"])
            if certain:
                for test in killers or covering:
                    holders[test]["mutants"].append(mutant["id"])
            else:
                unclear |= (killers or covering) & cut

    # A cut test the matrix does not know was not measured: its loss is unknown, not zero.
    # With a cover matrix that matrix decides, since a kill matrix lists only tests that
    # cover or kill a mutant.
    unknown = sorted(test for test in cut - (known if measured is None else measured) if not is_accepted(test))
    report = {
        "checked": {"cover": bool(args.cover), "kills": bool(args.kills)},
        "cut": len(cut),
        "cut_unknown": unknown,
        "cover_not_in_run": phantom[: args.sample],
        "cover_not_in_run_n": len(phantom),
        "lost_units": len(lost_units),
        "lost_units_by_file": dict(by_file.most_common()),
        "lost_kills": sorted(lost_kills),
        "recheck_kills": sorted(recheck),
        "kills_unattributed": len(unattributed),
        "kills_unattributed_sample": sorted(unattributed)[: args.sample],
        "holders": [
            {
                "test": test,
                "units_n": len(held["units"]),
                "units": sorted(held["units"])[: args.sample],
                "mutants": sorted(held["mutants"]),
            }
            for test, held in sorted(
                holders.items(), key=lambda item: (-len(item[1]["units"]), item[0])
            )
        ],
    }
    report["cut_clean"] = len((cut & known) - set(holders) - unclear - set(unknown))
    json.dump(report, sys.stdout, ensure_ascii=False, indent=1)
    sys.stdout.write("\n")
    return 1 if lost_units or lost_kills or recheck or unknown or unattributed or phantom else 0


# ---------------------------------------------------------------- witness


def read_pairs(path, verdicts):
    """Pairs of a cut case and its witnesses, and how many records another verdict left out."""
    pairs, skipped = [], 0
    for number, record in read_jsonl(path):
        where = f"{path}:{number}"
        witness = record.get("witness")
        if not witness:
            continue
        # A worker record says what it is. A keep with a remark, an unsure or a move is not
        # a deletion: a move's lower witness does not run the upper code, and should not.
        if "v" in record and record["v"] not in verdicts:
            skipped += 1
            continue
        strings(witness, where, "witness")
        if "cases" in record:
            cases = strings(record["cases"], where, "cases")
        elif "test" in record:
            cases = [name_of(record, where, "test")]
        else:
            die(f"{where}: a pair needs \"test\" or \"cases\"")
        pairs.extend((case, list(witness)) for case in cases)
    return pairs, skipped


def command_witness(args):
    """For each cut test: does its named witness run all of its code and detect its faults?"""
    if not args.cover and not args.kills:
        die("witness needs --cover, --kills or both")
    verdicts = {name.strip() for name in args.verdicts.split(",") if name.strip()}
    pairs, skipped = [], 0
    for path in args.pairs:
        found, left_out = read_pairs(path, verdicts)
        pairs += found
        skipped += left_out
    cover = load_cover(args.cover) if args.cover else None
    phantom = not_in_run(cover, args.tests)
    mutants = load_kills(args.kills) if args.kills else []
    in_kills = set()
    for mutant in mutants:
        in_kills |= mutant["killed_by"] | (mutant["covered_by"] or set())

    failing, unknown, clean = [], [], 0
    for case, witnesses in pairs:
        group = set(witnesses)
        if case in group:
            unknown.append({"test": case, "witness": witnesses, "reason": "the case is its own witness"})
            continue
        if cover is not None:
            absent = [test for test in [case] + witnesses if test not in cover.sets]
            if absent:
                unknown.append(
                    {
                        "test": case,
                        "witness": witnesses,
                        "not_in_cover": absent,
                        "reason": "not in the cover matrix",
                    }
                )
                continue
        # Nothing was measured for this case: it ran no measured code and no seeded fault
        # names it. The pair is not clean, it is unmeasured. Reading and a probe decide it.
        if not (cover is not None and cover.sets[case]) and case not in in_kills:
            unknown.append({"test": case, "witness": witnesses, "reason": "nothing measured for the case"})
            continue
        units = []
        if cover is not None:
            ran = set()
            for witness in witnesses:
                ran |= cover.sets[witness]
            units = sorted(cover.units[index] for index in cover.sets[case] - ran)
        missed, recheck = [], []
        for mutant in mutants:
            killers = mutant["killed_by"]
            if mutant["status"] not in DETECTED or case not in killers or killers & group:
                continue
            # The witness is not a listed killer. That is certain when the matrix lists
            # every killer, or when no witness even covers the mutant.
            covering = mutant["covered_by"]
            certain = args.all_killers or (covering is not None and not covering & group)
            (missed if certain else recheck).append(mutant["id"])
        if units or missed or recheck:
            failing.append(
                {
                    "test": case,
                    "witness": witnesses,
                    "units_n": len(units),
                    "units": units[: args.sample],
                    "missed_kills": sorted(missed),
                    "recheck_kills": sorted(recheck),
                }
            )
        else:
            clean += 1

    report = {
        "checked": {"cover": bool(args.cover), "kills": bool(args.kills)},
        "pairs": len(pairs),
        "skipped_verdicts": skipped,
        "clean": clean,
        "failing": failing,
        "unknown": unknown,
        "cover_not_in_run": phantom[: args.sample],
        "cover_not_in_run_n": len(phantom),
    }
    if mutants:
        # With first-killer data a pair is checked only for the faults whose listed killer
        # is the cut test. The faults it would also have killed are not in the data.
        report["kills_complete"] = bool(args.all_killers)
    json.dump(report, sys.stdout, ensure_ascii=False, indent=1)
    sys.stdout.write("\n")
    return 1 if failing or unknown or phantom else 0


# ---------------------------------------------------------------- import


def emit_cover(tests):
    for test in sorted(tests):
        record = {"test": test, "units": sorted(tests[test])}
        sys.stdout.write(json.dumps(record, ensure_ascii=False) + "\n")


def import_lcov_dir(args):
    """One LCOV tracefile per test or per test file; a non-empty TN: record names the test."""
    tests = {}
    found = 0
    for directory, _, names in sorted(os.walk(args.source)):
        for name in sorted(names):
            if not name.endswith((".info", ".lcov")):
                continue
            found += 1
            path = os.path.join(directory, name)
            default = os.path.splitext(os.path.relpath(path, args.source))[0]
            test, source, records = default, None, 0
            with open(path, encoding="utf-8", errors="replace") as handle:
                for line in handle:
                    line = line.strip()
                    if line.startswith("TN:"):
                        test = line[3:].strip() or default
                    elif line.startswith("SF:"):
                        source = line[3:]
                        records += 1
                        tests.setdefault(test, set())
                    elif line == "end_of_record":
                        source = None
                    elif source and line.startswith("DA:"):
                        fields = line[3:].split(",")
                        if len(fields) >= 2 and fields[1] not in ("0", "-"):
                            tests[test].add(f"{source}:{fields[0]}")
                    elif source and args.branches and line.startswith("BRDA:"):
                        fields = line[5:].split(",")
                        if len(fields) == 4 and fields[3] not in ("0", "-"):
                            tests[test].add(f"{source}:{fields[0]}:b{fields[1]}.{fields[2]}")
            if not records:
                # An empty tracefile is a fact: this test executed no measured code.
                tests.setdefault(default, set())
    if not found:
        die(f"no .info or .lcov file under {args.source}")
    emit_cover(tests)


def import_go_cover_dir(args):
    """One Go cover profile per test: go test -run '^TestX$' -coverprofile=TestX.out."""
    tests = {}
    for directory, _, names in sorted(os.walk(args.source)):
        for name in sorted(names):
            if not name.endswith((".out", ".cov", ".coverprofile")):
                continue
            path = os.path.join(directory, name)
            test = os.path.splitext(os.path.relpath(path, args.source))[0]
            units = tests.setdefault(test, set())
            with open(path, encoding="utf-8", errors="replace") as handle:
                if not handle.readline().startswith("mode:"):
                    die(f"{path} is not a Go cover profile: it does not start with \"mode:\"")
                for line in handle:
                    fields = line.split()
                    # example.com/fee/fee.go:3.44,5.18 2 1  = block, statements, count
                    if len(fields) == 3 and not line.startswith("mode:") and fields[2] != "0":
                        units.add(fields[0])
    if not tests:
        die(f"no .out, .cov or .coverprofile file under {args.source}")
    emit_cover(tests)


def import_coverage_py(args):
    """A coverage.py data file recorded with a dynamic context per test."""
    try:
        connection = sqlite3.connect(f"file:{args.source}?mode=ro", uri=True)
        files = dict(connection.execute("select id, path from file"))
        contexts = dict(connection.execute("select id, context from context"))
        line_rows = list(connection.execute("select file_id, context_id, numbits from line_bits"))
        arc_rows = list(connection.execute("select file_id, context_id, fromno, tono from arc"))
    except sqlite3.Error as exc:
        die(f"{args.source} is not a coverage.py data file: {exc}")
    named = {key: re.sub(r"\|(setup|run|teardown)$", "", value) for key, value in contexts.items()}
    if not any(named.values()):
        die("no test contexts recorded: run coverage with a dynamic context per test")
    tests = {name: set() for name in named.values() if name}

    def path_of(file_id):
        path = files[file_id]
        return os.path.relpath(path) if args.relative and os.path.isabs(path) else path

    for file_id, context_id, numbits in line_rows:
        test = named[context_id]
        if not test:
            continue
        for byte_index, byte in enumerate(bytes(numbits)):
            for bit in range(8):
                if byte & (1 << bit):
                    tests[test].add(f"{path_of(file_id)}:{byte_index * 8 + bit}")
    for file_id, context_id, start, end in arc_rows:
        test = named[context_id]
        if not test:
            continue
        for line in (start, end):
            if line > 0:
                tests[test].add(f"{path_of(file_id)}:{line}")
        if args.branches:
            tests[test].add(f"{path_of(file_id)}:{start}->{end}")
    emit_cover(tests)


def import_mutation_report(args):
    """A report in the mutation-testing-report-schema format (the Stryker family)."""
    try:
        with open(args.source, encoding="utf-8") as handle:
            report = json.load(handle)
    except (OSError, json.JSONDecodeError) as exc:
        die(f"cannot read {args.source}: {exc}")
    names, seen = {}, Counter()
    for path, test_file in (report.get("testFiles") or {}).items():
        for test in test_file.get("tests", []):
            # Two tests of one file may share a display name. Keep them apart the way a
            # manifest does: the second occurrence is "name#2", in the report's order.
            name = f"{path}::{test.get('name', test['id'])}"
            seen[name] += 1
            names[test["id"]] = name if seen[name] == 1 else f"{name}#{seen[name]}"
    repeated = sum(1 for count in seen.values() if count > 1)
    if repeated:
        print(
            f"suite_overlap import: {repeated} test names repeat within a file; "
            "later occurrences carry #2, #3 in the report's order. Check them against the manifest.",
            file=sys.stderr,
        )
    for path, mutated in sorted((report.get("files") or {}).items()):
        for mutant in mutated.get("mutants", []):
            line = (mutant.get("location") or {}).get("start", {}).get("line", 0)
            covered = mutant.get("coveredBy")
            record = {
                "mutant": f"{path}:{line}:{mutant.get('mutatorName', '')}:{mutant['id']}",
                "status": mutant.get("status"),
                "covered_by": None if covered is None else [names.get(i, i) for i in covered],
                "killed_by": [names.get(i, i) for i in mutant.get("killedBy") or []],
            }
            sys.stdout.write(json.dumps(record, ensure_ascii=False) + "\n")


IMPORTERS = {
    "go-cover-dir": import_go_cover_dir,
    "lcov-dir": import_lcov_dir,
    "coverage-py": import_coverage_py,
    "mutation-report": import_mutation_report,
}


# ---------------------------------------------------------------- command line


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Set algebra over what tests execute and which seeded faults they detect.",
        epilog="Formats and meaning of every output field: references/thanos-signals.md.",
    )
    commands = parser.add_subparsers(dest="command", required=True)

    facts = commands.add_parser("facts", help="per-test facts: unique, shared, subsumed, near, kills")
    facts.add_argument("--cover", help="cover JSONL")
    facts.add_argument("--kills", help="kills JSONL")
    facts.add_argument("--cost", help="cost JSONL")
    facts.add_argument(
        "--levels",
        help="levels JSONL: adds, per case above the lowest level, the code no lower level runs",
    )
    facts.add_argument(
        "--level-order",
        help=f"levels from the lowest up, \"=\" joins levels of one rank (default {DEFAULT_LEVEL_ORDER})",
    )
    facts.add_argument(
        "--suite-cover",
        help="cover JSONL of whole runs, named in --levels: code run at their level, by no single test",
    )
    facts.add_argument(
        "--tests", help="ids of every executed test: exposes tests with no record and records with no test"
    )
    facts.add_argument("--only", help="ids to print; the facts still consider every test")
    facts.add_argument("--out", help="write here instead of standard output")
    facts.add_argument(
        "--all-killers",
        action="store_true",
        help="the kill matrix lists every killing test, not the first one",
    )
    facts.add_argument("--near", type=int, default=5, help="neighbours per test (default 5)")
    facts.add_argument("--min-jaccard", type=float, default=0.5, help="default 0.5")
    facts.add_argument(
        "--fanout",
        type=int,
        default=50,
        help="a unit run by more tests than this proposes no neighbours (default 50)",
    )
    facts.add_argument(
        "--common",
        type=float,
        default=0.2,
        help="a unit run by a larger share of tests is ignored in similarity (default 0.2)",
    )
    facts.add_argument("--sample", type=int, default=5, help="examples per list (default 5)")
    facts.set_defaults(run=command_facts)

    delta = commands.add_parser(
        "delta",
        help="what a cut list would leave unexecuted and undetected; exit 1 on a loss or an unknown",
    )
    delta.add_argument("--cut", required=True, help="ids proposed for removal")
    delta.add_argument("--cover", help="cover JSONL")
    delta.add_argument("--kills", help="kills JSONL")
    delta.add_argument(
        "--accept", help="units and mutants whose loss was judged acceptable; cut tests known not to run"
    )
    delta.add_argument("--tests", help="ids of every executed test; a cover record outside it fails the check")
    delta.add_argument("--all-killers", action="store_true", help="as for facts")
    delta.add_argument("--sample", type=int, default=10, help="units listed per test (default 10)")
    delta.set_defaults(run=command_delta)

    witness = commands.add_parser(
        "witness",
        help="per cut: code its witness does not run, faults its witness does not detect; exit 1 on any",
    )
    witness.add_argument(
        "--pairs", required=True, nargs="+", help="cut tests with their witnesses, or worker records"
    )
    witness.add_argument("--cover", help="cover JSONL")
    witness.add_argument("--kills", help="kills JSONL")
    witness.add_argument("--tests", help="as for delta")
    witness.add_argument(
        "--verdicts",
        default="delete,merge",
        help="worker verdicts to check (default delete,merge); add move once its record names what stays",
    )
    witness.add_argument("--all-killers", action="store_true", help="as for facts")
    witness.add_argument("--sample", type=int, default=10, help="units listed per pair (default 10)")
    witness.set_defaults(run=command_witness)

    importer = commands.add_parser("import", help="convert a tool's output to the normalized form")
    importer.add_argument("format", choices=sorted(IMPORTERS))
    importer.add_argument("source")
    importer.add_argument("--branches", action="store_true", help="also emit branch units")
    importer.add_argument(
        "--relative", action="store_true", help="coverage-py: paths relative to the current directory"
    )
    importer.set_defaults(run=lambda args: IMPORTERS[args.format](args) or 0)

    args = parser.parse_args(argv)
    return args.run(args)


if __name__ == "__main__":
    sys.exit(main())
