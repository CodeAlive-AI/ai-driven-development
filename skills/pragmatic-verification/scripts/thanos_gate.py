#!/usr/bin/env python3
"""Mechanical gate over the records of Thanos workers. It checks and never decides.

    thanos_gate.py --manifest cases.txt [--root REPO] [--guarded guarded.txt]
                   [--cut-out cut.txt] [--moves-out moves.txt] [--json] RECORDS...

RECORDS      JSONL files written by workers (references/thanos-worker.md), or directories
             that hold them as *.jsonl
--manifest   every case handed to the workers, one per line: an id such as
             "tests/test_a.py::test_x[1]", or {"test": id, "file": path, "line": n}.
             Without "file" the part before "::" is the file
--root       repository root. With it, every quote is looked up in its test file, and with
             "line" in the manifest, inside the cases the record names
--guarded    ids of guarded cases, one per line; an entry may end in *. A record with a
             "guard" field is guarded too
--cut-out    write the ids of delete and merge verdicts, for `suite_overlap.py delta --cut`.
             After a failed gate the list starts with a comment that says so
--moves-out  write the ids of move verdicts
--json       print the result as one JSON object

What is checked: receipts (every file of the manifest has a record, no case has two
verdicts, the counts of every file add up), quotes, required fields and their types, and the
witness graph
(a witness exists, stays, is not cut itself, does not sit at a lower level than the case it
stands for). A case no verdict record names counts as kept: the counts say how many.
What is not: whether a verdict is right, real dependencies, gates, coverage. See thanos.md.

Exit status: 0 clean, 1 problems found, 2 usage error. A reason or a quote over its length
limit, a move with nothing to check, a level that is not given and source files a worker
did not read are warnings and do not change the status. Standard library only, Python 3.9+.
"""
import argparse
import json
import os
import sys
from collections import Counter

VERDICTS = ("keep", "delete", "merge", "move", "gap", "unsure")
CUT = ("delete", "merge", "move")
CLASSES = {
    "no-oracle", "self-confirming", "mock-mirror",
    "type-redundant", "trivial", "framework", "cosmetic", "tooling", "dead-subject",
    "always-off", "unreachable-input",
    "twin", "redundant-row", "implementation-pin",
    "rule-table", "fake-height", "carrier", "heavy-harness",
}
WITNESS_CLASSES = {"twin", "redundant-row", "implementation-pin"}
MOVE_CLASSES = {"rule-table", "fake-height", "carrier", "heavy-harness"}
LEVELS = {"unit": 0, "component": 1, "integration": 2, "contract": 2, "e2e": 3}
MAX_QUOTE = 200
MAX_WHY_WORDS = 30


def usage_error(message):
    print(f"thanos_gate: {message}", file=sys.stderr)
    sys.exit(2)


def read_lines(path):
    try:
        with open(path, encoding="utf-8") as handle:
            return handle.read().splitlines()
    except OSError as exc:
        usage_error(f"cannot read {path}: {exc.strerror}")


def load_manifest(path):
    """Return {case id: file} in file order, and {case id: line} where the manifest gives it."""
    cases, lines = {}, {}
    for number, line in enumerate(read_lines(path), 1):
        line = line.strip()
        if not line:
            continue
        file, at = None, None
        if line.startswith("{"):
            try:
                obj = json.loads(line)
            except ValueError:
                usage_error(f"{path}:{number}: not JSON")
            case = obj.get("test")
            file = obj.get("file")
            at = obj.get("line")
        else:
            case = line
        if not isinstance(case, str) or not case:
            usage_error(f"{path}:{number}: no case id")
        if case in cases:
            usage_error(f"{path}:{number}: case listed twice: {case}")
        cases[case] = file or case.split("::", 1)[0]
        if isinstance(at, int) and at > 0:
            lines[case] = at
    if not cases:
        usage_error(f"{path}: no cases")
    return cases, lines


def load_guarded(path):
    exact, prefixes = set(), []
    for line in read_lines(path):
        line = line.strip()
        if not line:
            continue
        if line.endswith("*"):
            prefixes.append(line[:-1])
        else:
            exact.add(line)
    return exact, prefixes


def record_files(paths):
    found = []
    for path in paths:
        if os.path.isdir(path):
            names = sorted(n for n in os.listdir(path) if n.endswith(".jsonl"))
            found.extend(os.path.join(path, n) for n in names)
        elif os.path.isfile(path):
            found.append(path)
        else:
            usage_error(f"no such records file or directory: {path}")
    if not found:
        usage_error("no records files")
    return found


class Gate:
    def __init__(self, manifest, lines, root, guarded):
        self.manifest = manifest
        self.lines = lines
        self.starts = {}
        for case, at in lines.items():
            self.starts.setdefault(manifest[case], set()).add(at)
        self.root = root
        self.guarded_exact, self.guarded_prefixes = guarded
        self.problems = []
        self.warnings = []
        self.files = {}          # test file -> its file record
        self.verdict = {}        # case -> verdict record that names it
        self.records = []        # verdict records, in order
        self.text_cache = {}

    def problem(self, code, where, detail):
        self.problems.append({"code": code, "where": where, "detail": detail})

    def warning(self, code, where, detail):
        self.warnings.append({"code": code, "where": where, "detail": detail})

    def is_guarded(self, case):
        """Guarded by the coordinator's list, or by a mark the worker found and recorded."""
        rec = self.verdict.get(case)
        if rec is not None and rec.get("guard"):
            return True
        return case in self.guarded_exact or any(case.startswith(p) for p in self.guarded_prefixes)

    # -- loading -----------------------------------------------------------------------

    def load(self, path):
        files, verdicts, end, stage = [], [], None, 0
        for number, line in enumerate(read_lines(path), 1):
            if not line.strip():
                continue
            where = f"{path}:{number}"
            try:
                rec = json.loads(line)
            except ValueError:
                self.problem("parse", where, "not a JSON object: " + line.strip()[:60])
                continue
            kind = rec.get("t") if isinstance(rec, dict) else None
            if kind not in ("file", "verdict", "end"):
                self.problem("parse", where, f"unknown record type: {kind!r}")
                continue
            order = ("file", "verdict", "end").index(kind)
            if order < stage or end is not None:
                self.problem("order", where, f"a {kind} record after a later kind")
            stage = max(stage, order)
            if not self.well_typed(rec, kind, where):
                continue
            rec["_where"] = where
            if kind == "file":
                files.append(rec)
            elif kind == "verdict":
                verdicts.append(rec)
            else:
                end = rec
        if end is None:
            self.problem("no-end", path, "no end record: the output may be cut short")
        else:
            total = sum(f.get("cases", 0) for f in files if isinstance(f.get("cases"), int))
            if end.get("files") != len(files) or end.get("cases") != total:
                self.problem("end-count", end["_where"],
                             f"end says {end.get('files')} files and {end.get('cases')} cases, "
                             f"the file records give {len(files)} and {total}")
            if end.get("not_read"):
                self.warning("not-read", end["_where"], f"not read in full: {end['not_read']}")
        for rec in files:
            name = rec.get("file")
            if name in self.files:
                self.problem("duplicate-file", rec["_where"], f"{name} has a second file record")
                continue
            self.files[name] = rec
        self.records.extend(verdicts)

    def well_typed(self, rec, kind, where):
        """The field types later checks rely on. A worker's output is data: report it, never crash on it."""
        text = {"file": ("file", "level"), "verdict": ("file", "class", "why", "quote", "to", "stays"), "end": ()}[kind]
        bad = [key for key in text if rec.get(key) is not None and not isinstance(rec[key], str)]
        if kind == "file" and not rec.get("file"):
            bad.append("file")
        witness = rec.get("witness")
        if kind == "verdict" and isinstance(witness, list) and not all(isinstance(w, str) for w in witness):
            bad.append("witness")
        if bad:
            self.problem("bad-field", where, "not text where text belongs: " + ", ".join(sorted(set(bad))))
        return not bad

    def source(self, name):
        """The lines of a test file under the root, or None. A record cannot point outside the root."""
        if name not in self.text_cache:
            lines = None
            if isinstance(name, str) and name:
                root = os.path.realpath(self.root)
                path = os.path.realpath(os.path.join(root, name))
                try:
                    if os.path.commonpath([root, path]) == root:
                        with open(path, encoding="utf-8", errors="replace") as handle:
                            lines = handle.read().splitlines()
                except (OSError, ValueError):
                    lines = None
            self.text_cache[name] = lines
        return self.text_cache[name]

    # -- checks ------------------------------------------------------------------------

    def check_files(self):
        per_file = Counter(self.manifest.values())
        for name, rec in self.files.items():
            where = rec["_where"]
            if name not in per_file:
                # A helper file read for context has no case of its own: a record with 0 cases is fine.
                if rec.get("cases") != 0:
                    self.problem("unknown-file", where, f"{name} has no case in the manifest")
                continue
            counts = [rec.get(v) for v in VERDICTS]
            if not all(isinstance(c, int) and c >= 0 for c in counts):
                self.problem("counts", where, f"{name}: a verdict count is missing")
            elif sum(counts) != rec.get("cases"):
                self.problem("counts", where,
                             f"{name}: the verdict counts add up to {sum(counts)}, cases says {rec.get('cases')}")
            if rec.get("cases") != per_file[name]:
                self.problem("cases-mismatch", where,
                             f"{name}: {rec.get('cases')} cases reported, {per_file[name]} in the manifest")
            if rec.get("read") != "full":
                self.problem("not-read", where, f"{name}: read is {rec.get('read')!r}")
        missing = Counter(f for f in self.manifest.values() if f not in self.files)
        for name, count in sorted(missing.items()):
            self.problem("no-verdict", name, f"{count} cases and no file record")

    def check_records(self):
        for rec in self.records:
            where = rec["_where"]
            verdict = rec.get("v")
            cases = rec.get("cases")
            if verdict not in VERDICTS:
                self.problem("bad-verdict", where, f"unknown verdict: {verdict!r}")
                continue
            if not isinstance(cases, list) or not cases or not all(isinstance(c, str) for c in cases):
                self.problem("no-cases", where, "cases must list the id of every case covered")
                continue
            for case in cases:
                if case not in self.manifest:
                    self.problem("unknown-case", where, f"not in the manifest: {case}")
                elif case in self.verdict:
                    self.problem("duplicate-verdict", where, f"a second verdict for {case}")
                else:
                    self.verdict[case] = rec
                    if self.manifest[case] != rec.get("file"):
                        self.problem("file-mismatch", where,
                                     f"{case} belongs to {self.manifest[case]}, the record says {rec.get('file')}")
            self.check_fields(rec, verdict, where)
            self.check_quote(rec, where)

    def check_fields(self, rec, verdict, where):
        cls = rec.get("class")
        if isinstance(cls, str) and not cls.strip():
            cls = rec["class"] = None  # an empty class is no class
        witness = rec.get("witness") or []
        if cls is not None and cls not in CLASSES:
            self.problem("bad-class", where, f"unknown class: {cls!r}")
        if verdict == "delete" and cls is None:
            self.problem("no-class", where, "a delete names the class that says what is missing")
        if cls in MOVE_CLASSES and verdict in ("delete", "merge"):
            self.problem("class-verdict", where, f"{cls} is a move, the record says {verdict}")
        if verdict == "move" and cls is None:
            self.problem("no-class", where, "a move names its class: " + ", ".join(sorted(MOVE_CLASSES)))
        elif verdict == "move" and cls in CLASSES and cls not in MOVE_CLASSES:
            self.problem("class-verdict", where, f"{cls} is not a class of move")
        if verdict == "move" and not (rec.get("to") and rec.get("stays")):
            self.problem("no-target", where, "a move names `to` and what `stays` above")
        if not isinstance(witness, list):
            self.problem("no-witness", where, "witness must be a list of case ids")
            rec["witness"] = witness = []
        if (verdict == "merge" or (verdict in CUT and cls in WITNESS_CLASSES)) and not witness:
            self.problem("no-witness", where, f"{verdict} as {cls or 'merge'} names its witness")
        why = rec.get("why") or ""
        if verdict != "keep" and not why.strip():
            self.problem("no-why", where, "no reason given")
        elif len(why.split()) > MAX_WHY_WORDS:
            self.warning("why-long", where, f"why has {len(why.split())} words, the limit is {MAX_WHY_WORDS}")
        if verdict == "move" and not witness:
            self.warning("move-no-witness", where,
                         "the move names no case that stays or already exists: nothing here can be checked")
        if verdict in CUT:
            guarded = [c for c in rec["cases"] if self.is_guarded(c)]
            if guarded and not witness:
                self.problem("guarded-no-witness", where, f"guarded and cut with no witness: {guarded[0]}")

    def check_quote(self, rec, where):
        quote = rec.get("quote")
        if not isinstance(quote, str) or not quote.strip():
            self.problem("no-quote", where, "no location, no verdict: the quote is missing")
            return
        if len(quote) > MAX_QUOTE:
            self.warning("quote-long", where, f"quote has {len(quote)} characters, the limit is {MAX_QUOTE}")
        if self.root is None:
            return
        name = rec.get("file")
        lines = self.source(name)
        if lines is None:
            self.problem("no-file", where, f"cannot read {name} under the root")
            return
        found = [number for number, line in enumerate(lines, 1) if quote.strip() in line]
        if not found:
            self.problem("quote", where, f"not found in {name}: {quote.strip()[:80]}")
            return
        # With case lines in the manifest, the quote must sit inside one of the cases it stands
        # for: from that case's first line to the line before the next case of the file.
        at = [self.lines.get(case) for case in rec.get("cases", []) if case in self.manifest]
        if at and all(at):
            starts = sorted(self.starts.get(name, ()))
            spans = set()
            for first in at:
                later = [start for start in starts if start > first]
                spans.add((first, later[0] - 1 if later else len(lines)))
            if not any(first <= number <= last for number in found for first, last in spans):
                # A cut rests on its quote. A keep, gap or unsure that quotes a helper loses nothing.
                report = self.problem if rec.get("v") in CUT else self.warning
                inside = ", ".join(f"{first}-{last}" for first, last in sorted(spans))
                report("quote-elsewhere", where,
                       f"the quote is in {name}, outside lines {inside} of the cases it stands for")

    def final(self, case):
        rec = self.verdict.get(case)
        if rec is not None:
            return rec["v"]
        return "keep" if self.manifest.get(case) in self.files else None

    def chain_end(self, case, seen):
        """Follow witnesses of cut witnesses. Return 'cycle' or the kept cases at the end."""
        if case in seen:
            return "cycle"
        rec = self.verdict.get(case)
        if rec is None or rec["v"] not in CUT:
            return [case] if self.final(case) == "keep" else []
        ends = []
        for witness in rec.get("witness") or []:
            if witness not in self.manifest:
                continue
            end = self.chain_end(witness, seen | {case})
            if end == "cycle":
                return "cycle"
            ends.extend(end)
        return ends

    def check_witnesses(self):
        for rec in self.records:
            verdict = rec.get("v")
            cases = rec.get("cases")
            if verdict not in CUT or not isinstance(cases, list):
                continue
            where = rec["_where"]
            level = LEVELS.get((self.files.get(rec.get("file")) or {}).get("level"))
            for witness in rec.get("witness") or []:
                if witness not in self.manifest:
                    self.problem("witness-unknown", where, f"witness is not in the manifest: {witness}")
                    continue
                if witness in cases:
                    self.problem("witness-self", where, f"a case is its own witness: {witness}")
                    continue
                state = self.final(witness)
                if state is None:
                    self.problem("witness-unread", where, f"no record covers the witness: {witness}")
                elif state != "keep":
                    end = self.chain_end(witness, frozenset(c for c in cases if c in self.manifest))
                    if end == "cycle":
                        self.problem("witness-cycle", where,
                                     f"{witness} is cut, and its witnesses lead back to this record")
                    else:
                        tail = ", ".join(sorted(set(end))) or "nothing that stays"
                        self.problem("witness-cut", where, f"{witness} is itself {state}; its chain ends in: {tail}")
                if verdict == "move" or self.manifest[witness] == rec.get("file"):
                    continue
                below = LEVELS.get((self.files.get(self.manifest[witness]) or {}).get("level"))
                if level is None or below is None:
                    self.warning("level-unknown", where,
                                 f"the level of {rec.get('file')} or of {self.manifest[witness]} is not given: "
                                 "a lower-level witness cannot be ruled out")
                elif below < level:
                    self.problem("witness-below", where,
                                 f"{witness} sits at a lower level than the case it stands for: a move, not a {verdict}")

    def check_counts_against_records(self):
        named = {}
        for case, rec in self.verdict.items():
            named.setdefault(self.manifest[case], Counter())[rec["v"]] += 1
        for name, rec in self.files.items():
            got = named.get(name, Counter())
            for verdict in VERDICTS[1:]:
                if isinstance(rec.get(verdict), int) and rec[verdict] != got[verdict]:
                    self.problem("counts", rec["_where"],
                                 f"{name}: the file record says {rec[verdict]} {verdict}, "
                                 f"the verdict records name {got[verdict]}")

    # -- result ------------------------------------------------------------------------

    def result(self):
        totals = Counter()
        for case in self.manifest:
            totals[self.final(case) or "none"] += 1
        classes = Counter()
        for case, rec in self.verdict.items():
            if rec["v"] != "keep":
                classes[rec.get("class") or rec["v"]] += 1
        guarded_cuts = [c for c in self.ids(CUT) if self.is_guarded(c)]
        return {
            "cases": len(self.manifest),
            "files": len(set(self.manifest.values())),
            "verdicts": {v: totals[v] for v in VERDICTS + ("none",) if totals[v] or v != "none"},
            "classes": dict(sorted(classes.items())),
            "guarded_cuts": guarded_cuts,
            "problems": self.problems,
            "warnings": self.warnings,
            "clean": not self.problems,
        }

    def ids(self, verdicts):
        return [c for c in self.manifest if c in self.verdict and self.verdict[c]["v"] in verdicts]


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="thanos_gate.py", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("records", nargs="+")
    parser.add_argument("--manifest", required=True)
    parser.add_argument("--root")
    parser.add_argument("--guarded")
    parser.add_argument("--cut-out")
    parser.add_argument("--moves-out")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    if args.root is not None and not os.path.isdir(args.root):
        usage_error(f"no such root: {args.root}")
    cases, lines = load_manifest(args.manifest)
    gate = Gate(cases, lines, args.root, load_guarded(args.guarded) if args.guarded else (set(), []))
    for path in record_files(args.records):
        gate.load(path)
    gate.check_files()
    gate.check_records()
    gate.check_counts_against_records()
    gate.check_witnesses()
    result = gate.result()

    for path, verdicts in ((args.cut_out, ("delete", "merge")), (args.moves_out, ("move",))):
        if path:
            with open(path, "w", encoding="utf-8") as handle:
                if not result["clean"]:
                    handle.write(f"# thanos_gate: {len(result['problems'])} problems. For measuring, not for applying.\n")
                handle.writelines(case + "\n" for case in gate.ids(verdicts))

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"thanos_gate: {result['cases']} cases in {result['files']} files")
        print("verdicts: " + ", ".join(f"{v} {n}" for v, n in result["verdicts"].items()))
        if result["classes"]:
            print("classes: " + ", ".join(f"{c} {n}" for c, n in result["classes"].items()))
        if result["guarded_cuts"]:
            print(f"guarded cuts, for the coordinator's reading, the review and a probe: {len(result['guarded_cuts'])}")
            for case in result["guarded_cuts"]:
                print(f"  {case}")
        print(f"problems: {len(result['problems'])}")
        for item in result["problems"]:
            print(f"  [{item['code']}] {item['where']}: {item['detail']}")
        if result["warnings"]:
            print(f"warnings: {len(result['warnings'])}")
            for item in result["warnings"]:
                print(f"  [{item['code']}] {item['where']}: {item['detail']}")
    return 0 if result["clean"] else 1


if __name__ == "__main__":
    sys.exit(main())
