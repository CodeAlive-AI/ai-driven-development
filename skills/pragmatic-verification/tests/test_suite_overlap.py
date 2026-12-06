"""Tests for scripts/suite_overlap.py through its command line.

Expected values are worked out by hand from the small matrices below, not taken from the
script's output. Run: python3 -m unittest discover -s tests (from the skill directory).
"""

import json
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "suite_overlap.py"

# f:1 and f:2 are run by A, B, C, D; f:3 by A and D; g:9 only by D; h:1 only by F.
COVER = [
    {"test": "A", "units": ["f:1", "f:2", "f:3"]},
    {"test": "B", "units": ["f:1", "f:2"]},
    {"test": "C", "units": ["f:1", "f:2"]},
    {"test": "D", "units": ["f:1", "f:2", "f:3", "g:9"]},
    {"test": "E", "units": []},
    {"test": "F", "units": ["h:1"]},
]
KILLS = [
    {"mutant": "m1", "status": "Killed", "covered_by": ["A", "B", "D"], "killed_by": ["A", "D"]},
    {"mutant": "m2", "status": "Killed", "covered_by": ["B", "C"], "killed_by": ["B"]},
    {"mutant": "m3", "status": "Survived", "covered_by": ["A"], "killed_by": []},
    {"mutant": "m4", "status": "Killed", "covered_by": None, "killed_by": ["F"]},
    {"mutant": "m5", "status": "Timeout", "covered_by": ["C", "D"], "killed_by": []},
]


class Workspace(unittest.TestCase):
    def setUp(self):
        self._directory = tempfile.TemporaryDirectory()
        self.addCleanup(self._directory.cleanup)
        self.root = Path(self._directory.name)

    def write(self, name, content):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(content, list):
            content = "".join(json.dumps(record) + "\n" for record in content)
        path.write_text(content, encoding="utf-8")
        return str(path)

    def run_script(self, *arguments):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *arguments], capture_output=True, text=True, cwd=self.root
        )

    def facts(self, *arguments):
        result = self.run_script("facts", *arguments)
        self.assertEqual(result.returncode, 0, result.stderr)
        records = [json.loads(line) for line in result.stdout.splitlines()]
        return {record["test"]: record for record in records}

    def delta(self, *arguments):
        result = self.run_script("delta", *arguments)
        self.assertIn(result.returncode, (0, 1), result.stderr)
        return result.returncode, json.loads(result.stdout)


class FactsFromCoverage(Workspace):
    def setUp(self):
        super().setUp()
        self.by_test = self.facts("--cover", self.write("cover.jsonl", COVER))

    def test_unit_run_by_one_test_is_unique_to_it(self):
        self.assertEqual(self.by_test["D"]["unique_units"], 1)
        self.assertEqual(self.by_test["D"]["unique_sample"], ["g:9"])
        self.assertIn("unique-unit", self.by_test["D"]["flags"])
        self.assertEqual(self.by_test["A"]["unique_units"], 0)

    def test_equal_sets_are_one_signature(self):
        self.assertEqual(self.by_test["B"]["same_as"], ["C"])
        self.assertEqual(self.by_test["C"]["same_as"], ["B"])
        self.assertNotIn("same_as", self.by_test["A"])

    def test_strict_supersets_are_listed_smallest_first(self):
        self.assertEqual(self.by_test["B"]["subsumed_by"], ["A", "D"])
        self.assertEqual(self.by_test["A"]["subsumed_by"], ["D"])
        self.assertNotIn("subsumed_by", self.by_test["D"])
        self.assertNotIn("subsumed_by", self.by_test["F"])

    def test_test_that_ran_no_measured_code_is_a_fact_not_a_gap(self):
        self.assertEqual(self.by_test["E"]["units"], 0)
        self.assertEqual(self.by_test["E"]["flags"], ["no-measured-code"])

    def test_neighbours_are_ranked_by_jaccard(self):
        near = [(entry["test"], entry["jaccard"]) for entry in self.by_test["A"]["near"]]
        # A and D share 3 of 4 units; A and B, A and C share 2 of 3.
        self.assertEqual(near, [("D", 0.75), ("B", 0.667), ("C", 0.667)])
        self.assertNotIn("near", self.by_test["F"])

    def test_only_filters_output_but_not_the_comparison(self):
        only = self.write("only.txt", "B\n")
        by_test = self.facts("--cover", self.write("cover.jsonl", COVER), "--only", only)
        self.assertEqual(list(by_test), ["B"])
        self.assertEqual(by_test["B"]["subsumed_by"], ["A", "D"])


class InstrumentChecks(Workspace):
    def test_executed_test_missing_from_the_matrix_is_unknown_not_empty(self):
        cover = self.write("cover.jsonl", COVER)
        by_test = self.facts("--cover", cover, "--tests", self.write("tests.txt", "A\nE\nG\n"))
        self.assertEqual(by_test["G"]["flags"], ["not-in-cover"])
        self.assertNotIn("units", by_test["G"])
        self.assertEqual(by_test["E"]["flags"], ["no-measured-code"])

    def test_record_for_a_test_the_runner_did_not_execute_is_flagged(self):
        # A whole-suite profile left among the per-test ones becomes a "test" that runs everything.
        cover = self.write("cover.jsonl", COVER + [{"test": "coverage", "units": ["f:1", "f:2", "f:3", "g:9", "h:1"]}])
        by_test = self.facts("--cover", cover, "--tests", self.write("tests.txt", "A\nB\nC\nD\nE\nF\n"))
        self.assertIn("not-in-run", by_test["coverage"]["flags"])
        self.assertNotIn("not-in-run", by_test["A"]["flags"])
        self.assertNotIn("not-in-run", self.facts("--cover", cover)["coverage"]["flags"])

    def test_matrix_where_each_unit_has_one_runner_draws_a_warning(self):
        # What a recorder that credits a line to its first test only produces.
        first_hit = [{"test": name, "units": [f"f:{n}"]} for n, name in enumerate("ABCDE")]
        result = self.run_script("facts", "--cover", self.write("first.jsonl", first_hit))
        self.assertIn("first test only", result.stderr)
        shared = self.run_script("facts", "--cover", self.write("cover.jsonl", COVER))
        self.assertNotIn("warning", shared.stderr)


# Three levels. U* are unit tests of the fee rule, A* go through the API, E* through the browser.
# fee:1 and fee:2 are run by unit tests; fee:3 by no unit test. route:* and err:1 are the API's
# own code, ui:1 the browser's. X1 has no level, C1 has a level outside the order: nobody
# knows whether they sit below the API cases whose code they run.
LEVEL_COVER = [
    {"test": "U1", "units": ["fee:1"]},
    {"test": "U2", "units": ["fee:1", "fee:2"]},
    {"test": "A1", "units": ["route:1", "route:2", "fee:1"]},
    {"test": "A2", "units": ["route:1", "route:2", "fee:1", "fee:2"]},
    {"test": "A3", "units": ["route:1", "route:2", "fee:1", "fee:3"]},
    {"test": "A4", "units": ["route:1", "err:1"]},
    {"test": "A5", "units": ["fee:1", "fee:2"]},
    {"test": "A6", "units": ["fee:1"]},
    {"test": "A8", "units": ["route:1", "err:2"]},
    {"test": "E1", "units": ["ui:1", "route:1", "route:2", "fee:1"]},
    {"test": "E2", "units": ["ui:1", "route:1", "fee:1", "fee:2"]},
    {"test": "X1", "units": ["err:1"]},
    {"test": "C1", "units": ["route:2"]},
]
LEVELS = [
    {"test": "U*", "level": "unit"},
    {"test": "A*", "level": "integration"},
    {"test": "E*", "level": "e2e"},
    {"test": "C1", "level": "smoke"},
]
LEVEL_FIELDS = {"below_units", "above_units", "above_files", "same_above_as", "same_above_as_n", "same_above_seconds"}


class FactsAcrossLevels(Workspace):
    def setUp(self):
        super().setUp()
        self.cover = self.write("cover.jsonl", LEVEL_COVER)
        self.levels = self.write("levels.jsonl", LEVELS)
        self.by_test = self.facts("--cover", self.cover, "--levels", self.levels)

    def test_upper_case_splits_into_code_run_below_and_code_run_only_at_its_level(self):
        a1 = self.by_test["A1"]
        self.assertEqual(a1["level"], "integration")
        self.assertEqual((a1["below_units"], a1["above_units"]), (1, 2))
        self.assertEqual(a1["above_files"], {"route": 2})
        a2 = self.by_test["A2"]
        self.assertEqual((a2["below_units"], a2["above_units"]), (2, 2))

    def test_cases_with_one_remainder_are_grouped_though_they_ran_different_code(self):
        self.assertEqual(self.by_test["A1"]["same_above_as"], ["A2"])
        self.assertEqual(self.by_test["A2"]["same_above_as"], ["A1"])
        self.assertEqual(self.by_test["A1"]["same_above_as_n"], 1)
        self.assertIn("same-above", self.by_test["A1"]["flags"])
        # Their full sets differ (A2 also runs fee:2), so they are not one signature.
        self.assertNotIn("same_as", self.by_test["A1"])

    def test_branch_no_lower_test_runs_stays_in_the_remainder(self):
        a3 = self.by_test["A3"]
        self.assertEqual((a3["below_units"], a3["above_units"]), (1, 3))
        self.assertEqual(a3["above_files"], {"route": 2, "fee": 1})
        self.assertNotIn("same_above_as", a3)
        self.assertNotIn("same-above", a3["flags"])

    def test_case_with_nothing_run_below_says_so(self):
        a8 = self.by_test["A8"]
        self.assertEqual((a8["below_units"], a8["above_units"]), (0, 2))
        self.assertIn("nothing-below", a8["flags"])
        self.assertNotIn("below-unknown", a8["flags"])
        self.assertNotIn("nothing-below", self.by_test["A1"]["flags"])

    def test_empty_remainder_is_flagged_and_never_a_group(self):
        for name, below in (("A5", 2), ("A6", 1)):
            record = self.by_test[name]
            self.assertEqual((record["below_units"], record["above_units"]), (below, 0))
            self.assertIn("nothing-above", record["flags"])
            self.assertNotIn("same_above_as", record)
            self.assertNotIn("above_files", record)
        self.assertNotIn("nothing-above", self.by_test["A1"]["flags"])

    def test_upper_case_that_ran_no_measured_code_gets_neither_flag(self):
        cover = self.write("cover.jsonl", LEVEL_COVER + [{"test": "A7", "units": []}])
        a7 = self.facts("--cover", cover, "--levels", self.levels)["A7"]
        self.assertEqual((a7["below_units"], a7["above_units"]), (0, 0))
        self.assertEqual(a7["flags"], ["no-measured-code"])

    def test_files_of_the_remainder_are_listed_largest_first(self):
        by_test = self.facts("--cover", self.cover, "--levels", self.levels, "--sample", "1")
        self.assertEqual(by_test["A3"]["above_files"], {"route": 2})

    def test_every_lower_level_counts_and_groups_stay_inside_one_level(self):
        e1, e2 = self.by_test["E1"], self.by_test["E2"]
        # route:* is run by the API cases, fee:* by unit tests: only ui:1 is the browser's own.
        self.assertEqual((e1["below_units"], e1["above_units"]), (3, 1))
        self.assertEqual((e2["below_units"], e2["above_units"]), (3, 1))
        self.assertEqual(e1["same_above_as"], ["E2"])
        self.assertEqual(e1["above_files"], {"ui": 1})

    def test_lowest_level_gets_no_fact_about_the_cases_above_it(self):
        u1 = self.by_test["U1"]
        self.assertEqual(u1["level"], "unit")
        self.assertEqual(LEVEL_FIELDS & set(u1), set())
        self.assertEqual({"same-above", "nothing-above", "nothing-below"} & set(u1["flags"]), set())

    def test_case_without_a_level_is_flagged_and_stands_for_no_lower_test(self):
        x1 = self.by_test["X1"]
        self.assertNotIn("level", x1)
        self.assertIn("no-level", x1["flags"])
        self.assertEqual(LEVEL_FIELDS & set(x1), set())
        # X1 runs err:1 too, yet A4 keeps it in its remainder, marked: X1 may sit below.
        a4 = self.by_test["A4"]
        self.assertEqual((a4["below_units"], a4["above_units"]), (0, 2))
        self.assertIn("below-unknown", a4["flags"])
        # Whether a lower test runs any of A4's code is not known, so it is not claimed.
        self.assertNotIn("nothing-below", a4["flags"])

    def test_level_outside_the_order_is_named_and_not_compared(self):
        c1 = self.by_test["C1"]
        self.assertEqual(c1["level"], "smoke")
        self.assertEqual(LEVEL_FIELDS & set(c1), set())
        self.assertNotIn("no-level", c1["flags"])
        # C1 runs route:2 too, yet it is not a lower level for A1: the group stands, marked.
        a1 = self.by_test["A1"]
        self.assertEqual(a1["above_units"], 2)
        self.assertEqual(a1["same_above_as"], ["A2"])
        self.assertIn("below-unknown", a1["flags"])
        self.assertNotIn("below-unknown", self.by_test["E1"]["flags"])

    def test_counts_per_level_are_printed(self):
        result = self.run_script("facts", "--cover", self.cover, "--levels", self.levels)
        self.assertIn("levels: unit: 2, integration: 7, e2e: 2; tests with no level: 1\n", result.stderr)
        self.assertIn("levels outside --level-order, not compared: smoke: 1\n", result.stderr)
        # A level may have any name, "none" too: it is then a level outside the order.
        levels = self.write("none.jsonl", LEVELS[:3] + [{"test": "X1", "level": "none"}])
        result = self.run_script("facts", "--cover", self.cover, "--levels", levels)
        self.assertIn("e2e: 2; tests with no level: 1\n", result.stderr)
        self.assertIn("not compared: none: 1\n", result.stderr)

    def test_record_of_no_test_in_the_run_stands_for_no_lower_test(self):
        # A stale record of a unit test that the runner did not execute.
        records = [{"test": name, "units": ["fee:1"]} for name in ("U1", "A1", "A9")]
        cover = self.write("stale.jsonl", records)
        by_test = self.facts("--cover", cover, "--levels", self.levels, "--tests", self.write("tests.txt", "A1\n"))
        a1 = by_test["A1"]
        self.assertEqual((a1["below_units"], a1["above_units"]), (0, 1))
        self.assertIn("below-unknown", a1["flags"])
        self.assertEqual({"nothing-above", "nothing-below"} & set(a1["flags"]), set())
        # A record of no test has no remainder of its own either.
        self.assertEqual(LEVEL_FIELDS & set(by_test["A9"]), set())
        self.assertNotIn("same_above_as", a1)
        # With U1 in the run, A1 ran nothing of its own.
        a1 = self.facts("--cover", cover, "--levels", self.levels)["A1"]
        self.assertEqual((a1["below_units"], a1["above_units"]), (1, 0))
        self.assertIn("nothing-above", a1["flags"])

    def test_card_never_names_a_case_of_a_higher_level(self):
        # A6 ran exactly what U1 ran, and A1, A5 and E1 ran more. Only the upper cases are told.
        u1 = self.by_test["U1"]
        self.assertNotIn("same_as", u1)
        self.assertEqual(u1["subsumed_by"], ["U2"])
        self.assertEqual({entry["test"] for entry in u1.get("near", ())} - {"U2"}, set())
        self.assertEqual(self.by_test["A6"]["same_as"], ["U1"])
        self.assertEqual(self.by_test["A6"]["subsumed_by"][:2], ["A5", "U2"])
        for name, record in self.by_test.items():
            named = record.get("same_as", []) + record.get("subsumed_by", [])
            named += [entry["test"] for entry in record.get("near", ())]
            if name.startswith("A"):
                self.assertEqual([other for other in named if other.startswith("E")], [], name)
        # Without levels the script cannot tell a level: U1 and A6 are one signature.
        self.assertEqual(self.facts("--cover", self.cover)["U1"]["same_as"], ["A6"])

    def test_case_with_no_rank_and_a_case_with_one_never_name_each_other(self):
        # X2 has no level: it may be a browser test, so the unit test is not told about it.
        records = [("U1", ["fee:1"]), ("X1", ["fee:1"]), ("X2", ["fee:1", "ui:1"]), ("C1", ["fee:1", "ui:1", "ui:2"])]
        cover = self.write("mixed.jsonl", [{"test": name, "units": units} for name, units in records])
        by_test = self.facts("--cover", cover, "--levels", self.levels)
        for field in ("same_as", "subsumed_by", "near"):
            self.assertNotIn(field, by_test["U1"], field)
        # Cases with no rank are still compared with each other, a level outside the order included.
        self.assertNotIn("same_as", by_test["X1"])
        self.assertEqual(by_test["X1"]["subsumed_by"], ["X2", "C1"])
        self.assertEqual(by_test["X2"]["subsumed_by"], ["C1"])

    def test_levels_joined_in_the_order_share_a_rank(self):
        cover = self.write(
            "peers.jsonl",
            [
                {"test": "U1", "units": ["fee:1"]},
                {"test": "A1", "units": ["route:1", "fee:1"]},
                {"test": "C1", "units": ["route:1", "fee:1"]},
                {"test": "E1", "units": ["ui:1", "route:1"]},
            ],
        )
        levels = self.write("peers-levels.jsonl", LEVELS[:3] + [{"test": "C1", "level": "contract"}])
        # By default a contract test is a peer of an integration test: neither is below the other.
        result = self.run_script("facts", "--cover", cover, "--levels", levels)
        by_test = {json.loads(line)["test"]: json.loads(line) for line in result.stdout.splitlines()}
        for name, other in (("A1", "C1"), ("C1", "A1")):
            self.assertEqual((by_test[name]["below_units"], by_test[name]["above_units"]), (1, 1))
            self.assertEqual(by_test[name]["same_above_as"], [other])
        self.assertEqual((by_test["E1"]["below_units"], by_test["E1"]["above_units"]), (1, 1))
        self.assertIn("levels: unit: 1, integration: 1, contract: 1, e2e: 1\n", result.stderr)
        # With contract named below integration, the API case ran nothing of its own.
        by_test = self.facts("--cover", cover, "--levels", levels, "--level-order", "unit,contract,integration,e2e")
        self.assertIn("nothing-above", by_test["A1"]["flags"])
        self.assertEqual((by_test["C1"]["below_units"], by_test["C1"]["above_units"]), (1, 1))

    def test_group_of_many_is_sampled_and_counted(self):
        cover = self.write(
            "three.jsonl",
            [
                {"test": "U1", "units": ["fee:1"]},
                {"test": "U2", "units": ["fee:1", "fee:2"]},
                {"test": "A1", "units": ["route:1", "fee:1"]},
                {"test": "A2", "units": ["route:1", "fee:2"]},
                {"test": "A3", "units": ["route:1", "fee:1", "fee:2"]},
            ],
        )
        cost = self.write("cost.jsonl", [{"test": name, "seconds": n} for name, n in (("A1", 1), ("A2", 2), ("A3", 4))])
        a1 = self.facts("--cover", cover, "--levels", self.levels, "--cost", cost, "--sample", "1")["A1"]
        self.assertEqual(a1["same_above_as"], ["A2"])
        self.assertEqual(a1["same_above_as_n"], 2)
        self.assertEqual(a1["same_above_seconds"], 7.0)

    def test_order_of_levels_is_the_callers(self):
        # With the API below the unit tests, A* are the lowest level and U* sit above them.
        by_test = self.facts("--cover", self.cover, "--levels", self.levels, "--level-order", "integration,unit,e2e")
        self.assertEqual(LEVEL_FIELDS & set(by_test["A1"]), set())
        self.assertEqual((by_test["U1"]["below_units"], by_test["U1"]["above_units"]), (1, 0))

    def test_exact_id_wins_over_a_prefix_and_the_longest_prefix_wins(self):
        levels = self.write(
            "nested.jsonl",
            [
                {"test": "tests/*", "level": "unit"},
                {"test": "tests/api/*", "level": "integration"},
                {"test": "tests/api/test_fee.py::test_helper", "level": "unit"},
            ],
        )
        cover = self.write(
            "nested-cover.jsonl",
            [
                {"test": "tests/test_fee.py::test_tier", "units": ["fee:1"]},
                {"test": "tests/api/test_fee.py::test_post", "units": ["fee:1", "route:1"]},
                {"test": "tests/api/test_fee.py::test_helper", "units": ["fee:1"]},
            ],
        )
        by_test = self.facts("--cover", cover, "--levels", levels)
        self.assertEqual(by_test["tests/test_fee.py::test_tier"]["level"], "unit")
        self.assertEqual(by_test["tests/api/test_fee.py::test_post"]["level"], "integration")
        self.assertEqual(by_test["tests/api/test_fee.py::test_helper"]["level"], "unit")

    def test_group_cost_is_the_sum_when_every_member_has_a_cost(self):
        cost = self.write("cost.jsonl", [{"test": "A1", "seconds": 2.0}, {"test": "A2", "seconds": 3.5},
                                         {"test": "E1", "seconds": 40}])
        by_test = self.facts("--cover", self.cover, "--levels", self.levels, "--cost", cost)
        self.assertEqual(by_test["A1"]["same_above_seconds"], 5.5)
        self.assertEqual(by_test["A2"]["same_above_seconds"], 5.5)
        # E2 has no recorded cost: the group's cost is unknown, not 40.
        self.assertNotIn("same_above_seconds", by_test["E1"])

    def test_upper_case_missing_from_the_matrix_is_not_measured(self):
        by_test = self.facts(
            "--cover", self.cover, "--levels", self.levels, "--tests",
            self.write("tests.txt", "".join(record["test"] + "\n" for record in LEVEL_COVER) + "E9\n"),
        )
        e9 = by_test["E9"]
        self.assertEqual(e9["level"], "e2e")
        self.assertEqual(e9["flags"], ["not-in-cover"])
        self.assertEqual(LEVEL_FIELDS & set(e9), set())

    def test_levels_that_share_no_unit_draw_a_warning(self):
        # What two runners that name one file differently produce.
        cover = self.write(
            "renamed.jsonl",
            [{"test": "U1", "units": ["src/fee.py:1"]}, {"test": "A1", "units": ["/app/src/fee.py:1", "/app/api.py:3"]}],
        )
        result = self.run_script("facts", "--cover", cover, "--levels", self.levels)
        self.assertIn("names files the same way", result.stderr)
        fine = self.run_script("facts", "--cover", self.cover, "--levels", self.levels)
        self.assertNotIn("names files the same way", fine.stderr)

    def test_lower_level_with_no_coverage_is_said_aloud(self):
        # With no measured test below it, a level has nothing to share a unit with.
        alone = self.write("alone.jsonl", [{"test": "A1", "units": ["route:1"]}, {"test": "A2", "units": ["route:2"]}])
        quiet = self.run_script("facts", "--cover", alone, "--levels", self.levels)
        self.assertNotIn("names files the same way", quiet.stderr)
        self.assertIn("integration: no test of a lower level ran measured code", quiet.stderr)
        fine = self.run_script("facts", "--cover", self.cover, "--levels", self.levels)
        self.assertNotIn("no test of a lower level", fine.stderr)
        # Unit tests ran and the recorder has nothing for them: what they run is unknown.
        tests = self.write("tests.txt", "A1\nA2\nU1\nU2\n")
        blind = self.run_script("facts", "--cover", alone, "--levels", self.levels, "--tests", tests)
        self.assertIn("tests with no coverage record sit below measured cases (unit: 2)", blind.stderr)
        self.assertNotIn("no coverage record sit below", quiet.stderr)
        # Cases that ran no measured code have no remainder to be smaller.
        empty = self.write("empty.jsonl", [{"test": "A1", "units": []}, {"test": "A2", "units": []}])
        self.assertNotIn(
            "no coverage record sit below",
            self.run_script("facts", "--cover", empty, "--levels", self.levels, "--tests", tests).stderr,
        )
        # A missing record at the top hides nothing from the cases below it.
        top = self.write("top.txt", "A1\nA2\nE9\n")
        self.assertNotIn(
            "no coverage record sit below",
            self.run_script("facts", "--cover", alone, "--levels", self.levels, "--tests", top).stderr,
        )

    def test_code_that_every_case_of_a_level_runs_is_reported_as_its_floor(self):
        # init:1 runs when any test binary starts: the unit test runs it too.
        cover = self.write(
            "floor.jsonl",
            [
                {"test": "U1", "units": ["init:1", "fee:1"]},
                {"test": "A1", "units": ["init:1", "route:1"]},
                {"test": "A2", "units": ["init:1", "route:1", "fee:1"]},
                {"test": "A3", "units": ["init:1", "route:1", "route:2"]},
            ],
        )
        result = self.run_script("facts", "--cover", cover, "--levels", self.levels)
        self.assertIn("integration: 2 units are run by every case of the level, 1 of them also below", result.stderr)
        records = {json.loads(line)["test"]: json.loads(line) for line in result.stdout.splitlines()}
        # The fact stays raw: A1 shares only the start-up unit with the level below.
        self.assertEqual(records["A1"]["below_units"], 1)
        self.assertNotIn("nothing-below", records["A1"]["flags"])
        # Two cases of one route share the route itself: too few to call anything a floor.
        quiet = self.run_script("facts", "--cover", self.cover, "--levels", self.levels)
        self.assertNotIn("run by every case", quiet.stderr)

    def test_whole_run_of_a_lower_suite_counts_below_and_is_no_test(self):
        # The level below needs only its union: here the unit suite was recorded as one run.
        upper = [record for record in LEVEL_COVER if not record["test"].startswith("U")]
        cover = self.write("upper.jsonl", upper)
        runs = self.write("runs.jsonl", [{"test": "unit-suite", "units": ["fee:1", "fee:2", "fee:9"]}])
        levels = self.write("levels.jsonl", LEVELS + [{"test": "unit-suite", "level": "unit"}])
        tests = self.write("tests.txt", "".join(record["test"] + "\n" for record in upper))
        arguments = ("--cover", cover, "--levels", levels, "--tests", tests)
        result = self.run_script("facts", *arguments, "--suite-cover", runs)
        by_test = {json.loads(line)["test"]: json.loads(line) for line in result.stdout.splitlines()}
        for name in ("A1", "A2", "A3", "A4", "A5", "E1"):
            for field in ("below_units", "above_units"):
                self.assertEqual(by_test[name][field], self.by_test[name][field], (name, field))
        self.assertEqual(by_test["A1"]["same_above_as"], ["A2"])
        self.assertIn("whole runs counted below: unit: 1\n", result.stderr)
        self.assertNotIn("no test of a lower level", result.stderr)
        # The run is no test: it gets no record and changes no fact of another kind.
        self.assertNotIn("unit-suite", by_test)
        for name, record in self.facts(*arguments).items():
            for field in ("units", "unique_units", "same_as", "subsumed_by", "near"):
                self.assertEqual(by_test[name].get(field), record.get(field), (name, field))
            self.assertNotIn("not-in-run", by_test[name]["flags"])

    def test_without_levels_nothing_about_levels_is_reported(self):
        by_test = self.facts("--cover", self.cover)
        for record in by_test.values():
            self.assertEqual((LEVEL_FIELDS | {"level"}) & set(record), set())
            self.assertNotIn("no-level", record["flags"])

    def test_wrong_level_input_is_a_usage_error(self):
        cases = {
            "everything": [{"test": "*", "level": "unit"}],
            "two levels for one id": [{"test": "A1", "level": "unit"}, {"test": "A1", "level": "e2e"}],
            "two levels for one prefix": [{"test": "A*", "level": "unit"}, {"test": "A*", "level": "e2e"}],
            "no level": [{"test": "A1"}],
            "level not text": [{"test": "A1", "level": 2}],
        }
        for name, records in cases.items():
            with self.subTest(name):
                result = self.run_script("facts", "--cover", self.cover, "--levels", self.write("bad.jsonl", records))
                self.assertEqual(result.returncode, 2, result.stdout)
        orders = {
            "repeated": "unit,unit,e2e",
            "one level": "unit",
            "empty name": "unit,,e2e",
            "empty": "",
            "repeated in a rank": "unit,integration=unit",
            "empty peer": "unit,integration=,e2e",
            "one rank": "unit=integration",
        }
        for name, order in orders.items():
            with self.subTest(name):
                result = self.run_script("facts", "--cover", self.cover, "--levels", self.levels, "--level-order", order)
                self.assertEqual(result.returncode, 2, result.stdout)
        alone = self.run_script("facts", "--cover", self.cover, "--level-order", "unit,e2e")
        self.assertEqual(alone.returncode, 2)
        self.assertIn("--levels", alone.stderr)
        # A remainder is a set of coverage units: kills alone cannot give one.
        no_cover = self.run_script("facts", "--kills", self.write("kills.jsonl", KILLS), "--levels", self.levels)
        self.assertEqual(no_cover.returncode, 2, no_cover.stdout)
        self.assertIn("--cover", no_cover.stderr)
        # An option given empty is a mistake of the caller's shell, not a run without levels.
        self.assertEqual(self.run_script("facts", "--cover", self.cover, "--levels", "").returncode, 2)
        # A whole run is placed by the levels file, or it is refused.
        runs = self.write("runs.jsonl", [{"test": "unit-suite", "units": ["fee:1"]}])
        outside = self.write("outside.jsonl", LEVELS + [{"test": "unit-suite", "level": "smoke"}])
        for name, levels in {"no level": self.levels, "outside": outside}.items():
            with self.subTest(name):
                result = self.run_script("facts", "--cover", self.cover, "--levels", levels, "--suite-cover", runs)
                self.assertEqual(result.returncode, 2, result.stdout)
                self.assertIn("unit-suite", result.stderr)
        both = self.write("both.jsonl", [{"test": "U1", "units": ["fee:1"]}])
        result = self.run_script("facts", "--cover", self.cover, "--levels", self.levels, "--suite-cover", both)
        self.assertEqual(result.returncode, 2, result.stdout)
        self.assertIn("is also a test", result.stderr)
        orphan = self.run_script("facts", "--cover", self.cover, "--suite-cover", runs)
        self.assertEqual(orphan.returncode, 2)
        self.assertIn("--levels", orphan.stderr)


class FactsFromKills(Workspace):
    def test_complete_matrix_names_sole_killers_and_tests_that_kill_nothing(self):
        by_test = self.facts(
            "--cover", self.write("cover.jsonl", COVER),
            "--kills", self.write("kills.jsonl", KILLS),
            "--all-killers",
        )
        self.assertEqual(by_test["B"]["sole_kills"], 1)
        self.assertEqual(by_test["B"]["sole_kill_sample"], ["m2"])
        self.assertIn("sole-killer", by_test["B"]["flags"])
        self.assertEqual(by_test["A"]["sole_kills"], 0)
        # C covers m2 and m5 and is listed as a killer of neither. m5 timed out, and the
        # timeout may be C's doing: "kills nothing" is not established.
        self.assertEqual((by_test["C"]["mutants_covered"], by_test["C"]["mutants_killed"]), (2, 0))
        self.assertNotIn("kills-nothing", by_test["C"]["flags"])
        self.assertNotIn("kills-nothing", by_test["A"]["flags"])

    def test_kills_nothing_needs_conclusive_outcomes_for_every_covered_mutant(self):
        kills = [
            {"mutant": "k1", "status": "Killed", "covered_by": ["P", "Q"], "killed_by": ["P"]},
            {"mutant": "k2", "status": "Survived", "covered_by": ["Q"], "killed_by": []},
            {"mutant": "k3", "status": "Killed", "covered_by": ["P", "R"], "killed_by": ["P"]},
            {"mutant": "k4", "status": "RuntimeError", "covered_by": ["R"], "killed_by": []},
        ]
        by_test = self.facts("--kills", self.write("kills.jsonl", kills), "--all-killers")
        self.assertIn("kills-nothing", by_test["Q"]["flags"])
        self.assertNotIn("kills-nothing", by_test["R"]["flags"])
        self.assertNotIn("kills-nothing", by_test["P"]["flags"])

    def test_mutant_with_no_status_and_no_killer_is_unknown_not_survived(self):
        unsaid = [{"mutant": "s1", "covered_by": ["A"], "killed_by": []}]
        by_test = self.facts("--kills", self.write("k.jsonl", unsaid), "--all-killers")
        self.assertNotIn("kills-nothing", by_test["A"]["flags"])
        said = [{"mutant": "s1", "status": "Survived", "covered_by": ["A"], "killed_by": []}]
        by_test = self.facts("--kills", self.write("k2.jsonl", said), "--all-killers")
        self.assertIn("kills-nothing", by_test["A"]["flags"])

    def test_killer_listed_for_a_mutant_that_was_not_detected_does_not_count(self):
        kills = [{"mutant": "r1", "status": "RuntimeError", "covered_by": ["A"], "killed_by": ["A"]}]
        by_test = self.facts("--kills", self.write("k.jsonl", kills), "--all-killers")
        self.assertEqual(by_test["A"]["mutants_killed"], 0)
        self.assertNotIn("kills", by_test["A"]["flags"])
        self.assertNotIn("kills-nothing", by_test["A"]["flags"])

    def test_first_killer_matrix_claims_neither(self):
        by_test = self.facts("--kills", self.write("kills.jsonl", KILLS))
        self.assertNotIn("sole_kills", by_test["B"])
        self.assertEqual(by_test["C"]["flags"], [])
        self.assertEqual(by_test["B"]["flags"], ["kills"])


class Delta(Workspace):
    def setUp(self):
        super().setUp()
        self.cover = self.write("cover.jsonl", COVER)
        self.kills = self.write("kills.jsonl", KILLS)

    def test_cut_of_shared_tests_loses_no_unit(self):
        code, report = self.delta("--cover", self.cover, "--cut", self.write("cut.txt", "B\nC\n"))
        self.assertEqual((code, report["lost_units"], report["cut_clean"]), (0, 0, 2))

    def test_cut_of_the_only_runner_loses_the_unit_and_names_the_holder(self):
        code, report = self.delta("--cover", self.cover, "--cut", self.write("cut.txt", "D\nF\nZ\n"))
        self.assertEqual(code, 1)
        self.assertEqual(report["lost_units"], 2)
        self.assertEqual(report["lost_units_by_file"], {"g": 1, "h": 1})
        self.assertEqual(report["cut_unknown"], ["Z"])
        holders = {entry["test"]: entry["units"] for entry in report["holders"]}
        self.assertEqual(holders, {"D": ["g:9"], "F": ["h:1"]})

    def test_units_lose_cover_only_when_every_runner_is_cut(self):
        # f:3 is run by A and D: cutting one keeps it, cutting both loses it.
        _, one = self.delta("--cover", self.cover, "--cut", self.write("one.txt", "A\n"))
        _, both = self.delta("--cover", self.cover, "--cut", self.write("both.txt", "A\nD\n"))
        self.assertEqual(one["lost_units"], 0)
        self.assertEqual(both["lost_units_by_file"], {"f": 1, "g": 1})

    def test_accepted_units_do_not_count_as_lost(self):
        accept = self.write("accept.txt", "g:*\nh:1\n")
        code, report = self.delta(
            "--cover", self.cover, "--cut", self.write("cut.txt", "D\nF\n"), "--accept", accept
        )
        self.assertEqual((code, report["lost_units"]), (0, 0))

    def test_lost_function_units_are_grouped_by_their_file(self):
        cover = self.write("fn.jsonl", [
            {"test": "A", "units": ["pkg/fee.py::calculate", "pkg/fee.py::label"]},
            {"test": "B", "units": ["pkg/fee.py::label"]},
        ])
        code, report = self.delta("--cover", cover, "--cut", self.write("cut.txt", "A\n"))
        self.assertEqual((code, report["lost_units_by_file"]), (1, {"pkg/fee.py": 1}))

    def test_complete_matrix_reports_a_lost_kill(self):
        code, report = self.delta(
            "--kills", self.kills, "--cut", self.write("cut.txt", "B\n"), "--all-killers"
        )
        self.assertEqual(code, 1)
        self.assertEqual(report["lost_kills"], ["m2"])
        self.assertEqual(report["holders"][0]["mutants"], ["m2"])

    def test_first_killer_matrix_asks_for_a_rerun_while_a_covering_test_remains(self):
        # B is the listed killer of m2, C still covers it and may kill it too.
        code, report = self.delta("--kills", self.kills, "--cut", self.write("cut.txt", "B\n"))
        self.assertEqual(code, 1)
        self.assertEqual((report["lost_kills"], report["recheck_kills"]), ([], ["m2"]))
        # B is not clean while the re-run is owed.
        self.assertEqual(report["cut_clean"], 0)

    def test_kill_is_lost_for_certain_when_no_covering_test_remains(self):
        # m2 is covered by B and C only. m5 timed out under C and D: D remains, so recheck.
        _, report = self.delta("--kills", self.kills, "--cut", self.write("cut.txt", "B\nC\n"))
        self.assertEqual(report["lost_kills"], ["m2"])
        self.assertEqual(report["recheck_kills"], ["m5"])

    def test_surviving_killer_and_undetected_mutants_are_not_losses(self):
        # m1 keeps killer D. m3 survived before the cut, so nothing is lost with A.
        code, report = self.delta("--kills", self.kills, "--cut", self.write("cut.txt", "A\n"))
        self.assertEqual((code, report["lost_kills"], report["recheck_kills"]), (0, [], []))


class DeltaUnknowns(Workspace):
    def setUp(self):
        super().setUp()
        self.cover = self.write("cover.jsonl", COVER)
        self.kills = self.write("kills.jsonl", KILLS)

    def test_cut_test_missing_from_the_matrix_is_not_a_clean_cut(self):
        code, report = self.delta("--cover", self.cover, "--cut", self.write("cut.txt", "B\nZ\n"))
        self.assertEqual((code, report["cut_unknown"], report["lost_units"], report["cut_clean"]), (1, ["Z"], 0, 1))

    def test_test_known_not_to_run_is_accepted_by_name(self):
        accept = self.write("accept.txt", "Z\n")
        code, report = self.delta(
            "--cover", self.cover, "--cut", self.write("cut.txt", "B\nZ\n"), "--accept", accept
        )
        self.assertEqual((code, report["cut_unknown"]), (0, []))

    def test_cover_matrix_decides_what_was_measured_when_both_are_given(self):
        # K kills a mutant and has no entry in the cover matrix: its executed code is unknown.
        kills = self.write("k.jsonl", [{"mutant": "k1", "status": "Killed", "covered_by": ["K", "A"], "killed_by": ["K", "A"]}])
        code, report = self.delta(
            "--cover", self.cover, "--kills", kills, "--all-killers", "--cut", self.write("cut.txt", "K\n")
        )
        self.assertEqual((code, report["cut_unknown"], report["lost_kills"]), (1, ["K"], []))

    def test_detected_mutant_with_no_attribution_is_an_unknown(self):
        kills = self.write("k.jsonl", [{"mutant": "u1", "status": "Killed", "covered_by": None, "killed_by": []}])
        code, report = self.delta("--kills", kills, "--cover", self.cover, "--cut", self.write("cut.txt", "B\n"))
        self.assertEqual((code, report["kills_unattributed"], report["kills_unattributed_sample"]), (1, 1, ["u1"]))
        accept = self.write("accept.txt", "u1\n")
        code, report = self.delta(
            "--kills", kills, "--cover", self.cover, "--cut", self.write("cut.txt", "B\n"), "--accept", accept
        )
        self.assertEqual((code, report["kills_unattributed"]), (0, 0))

    def test_status_left_out_follows_from_the_killers(self):
        kills = self.write("k.jsonl", [
            {"mutant": "s1", "covered_by": ["A"], "killed_by": []},
            {"mutant": "s2", "covered_by": ["A", "B"], "killed_by": ["A"]},
        ])
        code, report = self.delta("--kills", kills, "--all-killers", "--cut", self.write("cut.txt", "A\n"))
        # s1 has neither a killer nor a status: unknown, so nothing is claimed lost with A.
        # s2 has a killer and no status: killed, and it loses its only killer.
        self.assertEqual((code, report["lost_kills"]), (1, ["s2"]))

    def test_record_the_runner_has_no_test_for_cannot_stand_for_a_survivor(self):
        # With the whole-suite record in the matrix, cutting D, the only runner of g:9, looks free.
        phantom = self.write("phantom.jsonl", COVER + [{"test": "coverage", "units": ["f:1", "f:2", "f:3", "g:9", "h:1"]}])
        cut = self.write("cut.txt", "D\n")
        code, report = self.delta("--cover", phantom, "--cut", cut)
        self.assertEqual((code, report["lost_units"]), (0, 0))
        tests = self.write("tests.txt", "A\nB\nC\nD\nE\nF\n")
        code, report = self.delta("--cover", phantom, "--cut", cut, "--tests", tests)
        self.assertEqual(
            (code, report["lost_units"], report["cover_not_in_run"], report["cover_not_in_run_n"]),
            (1, 1, ["coverage"], 1),
        )
        # The record alone fails the check, whatever is cut.
        code, report = self.delta("--cover", phantom, "--cut", self.write("cut2.txt", "B\n"), "--tests", tests)
        self.assertEqual((code, report["lost_units"], report["cover_not_in_run_n"]), (1, 0, 1))
        code, report = self.delta("--cover", self.cover, "--cut", self.write("cut2.txt", "B\n"), "--tests", tests)
        self.assertEqual((code, report["cover_not_in_run_n"]), (0, 0))

    def test_report_says_which_matrix_was_checked(self):
        _, report = self.delta("--cover", self.cover, "--cut", self.write("cut.txt", "B\n"))
        self.assertEqual(report["checked"], {"cover": True, "kills": False})
        _, report = self.delta("--kills", self.kills, "--cut", self.write("cut.txt", "B\n"))
        self.assertEqual(report["checked"], {"cover": False, "kills": True})

    def test_accepting_everything_is_refused(self):
        result = self.run_script(
            "delta", "--cover", self.cover, "--cut", self.write("cut.txt", "D\n"),
            "--accept", self.write("accept.txt", "*\n"),
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn("name a prefix", result.stderr)


class Witness(Workspace):
    def setUp(self):
        super().setUp()
        self.cover = self.write("cover.jsonl", COVER)
        self.kills = self.write("kills.jsonl", KILLS)

    def witness(self, pairs, *arguments):
        result = self.run_script("witness", "--pairs", self.write("pairs.jsonl", pairs), *arguments)
        self.assertIn(result.returncode, (0, 1), result.stderr)
        return result.returncode, json.loads(result.stdout)

    def test_witness_that_runs_all_of_the_cut_code_is_clean(self):
        code, report = self.witness([{"test": "B", "witness": ["A"]}], "--cover", self.cover)
        self.assertEqual((code, report["pairs"], report["clean"], report["failing"]), (0, 1, 1, []))

    def test_code_the_witness_does_not_run_is_named(self):
        # A runs f:3 and B does not. D runs g:9, and neither A nor F does.
        pairs = [{"test": "A", "witness": ["B"]}, {"test": "D", "witness": ["A", "F"]}]
        code, report = self.witness(pairs, "--cover", self.cover)
        self.assertEqual((code, report["clean"]), (1, 0))
        self.assertEqual([(f["test"], f["units_n"], f["units"]) for f in report["failing"]],
                         [("A", 1, ["f:3"]), ("D", 1, ["g:9"])])

    def test_several_witnesses_count_together(self):
        cover = self.write("split.jsonl", [
            {"test": "X", "units": ["p:1", "p:2"]},
            {"test": "Y", "units": ["p:1"]},
            {"test": "Z", "units": ["p:2"]},
        ])
        code, report = self.witness([{"test": "X", "witness": ["Y", "Z"]}], "--cover", cover)
        self.assertEqual((code, report["clean"]), (0, 1))
        code, report = self.witness([{"test": "X", "witness": ["Y"]}], "--cover", cover)
        self.assertEqual((code, report["failing"][0]["units"]), (1, ["p:2"]))

    def test_witness_missing_from_the_matrix_is_unknown_not_clean(self):
        code, report = self.witness([{"test": "B", "witness": ["ghost"]}], "--cover", self.cover)
        self.assertEqual((code, report["clean"], report["failing"]), (1, 0, []))
        self.assertEqual(report["unknown"], [
            {"test": "B", "witness": ["ghost"], "not_in_cover": ["ghost"], "reason": "not in the cover matrix"},
        ])

    def test_case_that_is_its_own_witness_is_not_clean(self):
        code, report = self.witness([{"test": "B", "witness": ["B", "A"]}], "--cover", self.cover)
        self.assertEqual((code, report["clean"], report["failing"]), (1, 0, []))
        self.assertEqual(report["unknown"][0]["reason"], "the case is its own witness")

    def test_case_with_nothing_measured_is_not_clean(self):
        # E ran no measured code and no seeded fault names it: no measurement speaks for the pair.
        both = ("--cover", self.cover, "--kills", self.kills, "--all-killers")
        code, report = self.witness([{"test": "E", "witness": ["A"]}], *both)
        self.assertEqual((code, report["clean"], report["failing"]), (1, 0, []))
        self.assertEqual(report["unknown"][0]["reason"], "nothing measured for the case")
        code, report = self.witness([{"test": "E", "witness": ["A"]}], "--kills", self.kills, "--all-killers")
        self.assertEqual((code, report["clean"]), (1, 0))
        # C runs code that B runs too and covers m2 without killing it: measured, and clean.
        code, report = self.witness([{"test": "C", "witness": ["B"]}], *both)
        self.assertEqual((code, report["clean"]), (0, 1))
        code, report = self.witness([{"test": "C", "witness": ["B"]}], "--kills", self.kills, "--all-killers")
        self.assertEqual((code, report["clean"]), (0, 1))

    def test_only_deletions_and_merges_of_worker_records_are_checked(self):
        records = [
            {"t": "verdict", "v": "move", "class": "rule-table", "cases": ["D"], "witness": ["B"]},
            {"t": "verdict", "v": "unsure", "cases": ["A"], "witness": ["B"]},
            {"t": "verdict", "v": "keep", "cases": ["F"], "witness": ["A"]},
            {"t": "verdict", "v": "merge", "cases": ["B"], "witness": ["A"]},
        ]
        code, report = self.witness(records, "--cover", self.cover)
        self.assertEqual((code, report["pairs"], report["clean"], report["skipped_verdicts"]), (0, 1, 1, 3))
        # A move is checked on request, against what its record says stays. B does not run f:3 and g:9.
        code, report = self.witness(records, "--cover", self.cover, "--verdicts", "delete,merge,move")
        self.assertEqual((code, report["pairs"], report["skipped_verdicts"]), (1, 2, 2))
        self.assertEqual([f["test"] for f in report["failing"]], ["D"])

    def test_report_says_which_matrix_was_checked(self):
        _, report = self.witness([{"test": "B", "witness": ["A"]}], "--cover", self.cover)
        self.assertEqual(report["checked"], {"cover": True, "kills": False})

    def test_record_the_runner_has_no_test_for_fails_the_check(self):
        phantom = self.write("phantom.jsonl", COVER + [{"test": "coverage", "units": ["f:1"]}])
        tests = self.write("tests.txt", "A\nB\nC\nD\nE\nF\n")
        code, report = self.witness([{"test": "B", "witness": ["A"]}], "--cover", phantom, "--tests", tests)
        self.assertEqual((code, report["clean"], report["cover_not_in_run"]), (1, 1, ["coverage"]))
        code, report = self.witness([{"test": "B", "witness": ["coverage"]}], "--cover", phantom, "--tests", tests)
        self.assertEqual(report["unknown"][0]["not_in_cover"], ["coverage"])

    def test_complete_matrix_names_the_fault_the_witness_does_not_detect(self):
        # m1 is killed by A and D, not by B.
        code, report = self.witness([{"test": "A", "witness": ["B"]}], "--kills", self.kills, "--all-killers")
        self.assertEqual((code, report["failing"][0]["missed_kills"]), (1, ["m1"]))
        code, report = self.witness([{"test": "A", "witness": ["D"]}], "--kills", self.kills, "--all-killers")
        self.assertEqual((code, report["clean"]), (0, 1))

    def test_first_killer_matrix_asks_for_a_rerun_when_the_witness_covers_the_mutant(self):
        # m2: killed by B, covered by B and C. C may kill it too; A does not even cover it.
        code, report = self.witness([{"test": "B", "witness": ["C"]}], "--kills", self.kills)
        self.assertEqual(code, 1)
        self.assertEqual((report["failing"][0]["missed_kills"], report["failing"][0]["recheck_kills"]), ([], ["m2"]))
        code, report = self.witness([{"test": "B", "witness": ["A"]}], "--kills", self.kills)
        self.assertEqual((report["failing"][0]["missed_kills"], report["failing"][0]["recheck_kills"]), (["m2"], []))

    def test_mutant_without_coverage_data_is_a_rerun_unless_the_matrix_is_complete(self):
        # m4: killed by F, covering tests not recorded.
        code, report = self.witness([{"test": "F", "witness": ["A"]}], "--kills", self.kills)
        self.assertEqual(report["failing"][0]["recheck_kills"], ["m4"])
        code, report = self.witness([{"test": "F", "witness": ["A"]}], "--kills", self.kills, "--all-killers")
        self.assertEqual(report["failing"][0]["missed_kills"], ["m4"])

    def test_worker_records_are_read_as_they_are(self):
        records = [
            {"t": "file", "file": "t.py", "cases": 3},
            {"t": "verdict", "v": "delete", "class": "twin", "cases": ["B", "C"], "witness": ["A"]},
            {"t": "verdict", "v": "delete", "class": "trivial", "cases": ["E"]},
            {"t": "verdict", "v": "delete", "class": "trivial", "cases": ["F"], "witness": []},
            {"t": "end", "task": "s01"},
        ]
        code, report = self.witness(records, "--cover", self.cover)
        self.assertEqual((code, report["pairs"], report["clean"]), (0, 2, 2))

    def test_several_record_files_are_read_together(self):
        first = self.write("s01.jsonl", [{"test": "B", "witness": ["A"]}])
        second = self.write("s02.jsonl", [{"test": "A", "witness": ["B"]}])
        result = self.run_script("witness", "--pairs", first, second, "--cover", self.cover)
        report = json.loads(result.stdout)
        self.assertEqual((result.returncode, report["pairs"], report["clean"]), (1, 2, 1))
        self.assertEqual([f["test"] for f in report["failing"]], ["A"])

    def test_report_says_whether_the_kill_matrix_is_complete(self):
        _, report = self.witness([{"test": "A", "witness": ["D"]}], "--kills", self.kills)
        self.assertIs(report["kills_complete"], False)
        _, report = self.witness([{"test": "A", "witness": ["D"]}], "--kills", self.kills, "--all-killers")
        self.assertIs(report["kills_complete"], True)
        _, report = self.witness([{"test": "B", "witness": ["A"]}], "--cover", self.cover)
        self.assertNotIn("kills_complete", report)

    def test_needs_a_matrix(self):
        pairs = self.write("pairs.jsonl", [{"test": "B", "witness": ["A"]}])
        self.assertEqual(self.run_script("witness", "--pairs", pairs).returncode, 2)


class Importers(Workspace):
    def import_cover(self, *arguments):
        result = self.run_script("import", *arguments)
        self.assertEqual(result.returncode, 0, result.stderr)
        records = [json.loads(line) for line in result.stdout.splitlines()]
        return {record["test"]: record["units"] for record in records}

    def test_lcov_directory_one_tracefile_per_test(self):
        self.write(
            "lcov/tests/test_a.info",
            "TN:\nSF:src/a.py\nDA:1,1\nDA:2,0\nDA:3,4\n"
            "BRDA:3,0,0,1\nBRDA:3,0,1,-\nend_of_record\n",
        )
        self.write("lcov/tests/test_empty.info", "")
        self.write("lcov/named.lcov", "TN:suite one\nSF:src/b.py\nDA:7,2\nend_of_record\n")
        lines = self.import_cover("lcov-dir", "lcov")
        self.assertEqual(
            lines,
            {"tests/test_a": ["src/a.py:1", "src/a.py:3"], "tests/test_empty": [], "suite one": ["src/b.py:7"]},
        )
        branches = self.import_cover("lcov-dir", "lcov", "--branches")
        self.assertEqual(branches["tests/test_a"], ["src/a.py:1", "src/a.py:3", "src/a.py:3:b0.0"])

    def test_go_cover_profiles_one_per_test(self):
        # Lines as written by go test -coverprofile (go 1.26): block, statements, count.
        self.write(
            "prof/TestFree.out",
            "mode: set\n"
            "example.com/fee/fee.go:3.44,5.18 2 1\n"
            "example.com/fee/fee.go:5.18,7.3 1 1\n"
            "example.com/fee/fee.go:8.13,10.3 1 0\n",
        )
        self.write("prof/TestLabel.out", "mode: set\nexample.com/fee/fee.go:3.44,5.18 2 0\n")
        units = self.import_cover("go-cover-dir", "prof")
        self.assertEqual(
            units,
            {
                "TestFree": ["example.com/fee/fee.go:3.44,5.18", "example.com/fee/fee.go:5.18,7.3"],
                "TestLabel": [],
            },
        )

    def test_go_file_that_is_not_a_profile_is_refused(self):
        self.write("prof/notes.out", "foo bar 1\n")
        result = self.run_script("import", "go-cover-dir", "prof")
        self.assertEqual(result.returncode, 2)
        self.assertIn("not a Go cover profile", result.stderr)

    def test_coverage_py_contexts_become_tests(self):
        # Schema of coverage.py data files; numbits is a bitmap, bit n set for line n.
        # The same decoding was checked once against a real file written by coverage.py.
        database = self.root / ".coverage"
        connection = sqlite3.connect(database)
        connection.executescript(
            "create table file (id integer primary key, path text);"
            "create table context (id integer primary key, context text);"
            "create table line_bits (file_id integer, context_id integer, numbits blob);"
            "create table arc (file_id integer, context_id integer, fromno integer, tono integer);"
        )
        connection.execute("insert into file values (1, 'pkg/fee.py')")
        connection.executemany(
            "insert into context values (?, ?)",
            [(1, ""), (2, "tests/test_fee.py::test_free|run"), (3, "tests/test_fee.py::test_free|setup")],
        )
        # Lines 1 and 2 (byte 0, bits 1 and 2) outside any test; line 9 (byte 1, bit 1) in the test.
        connection.executemany(
            "insert into line_bits values (1, ?, ?)",
            [(1, bytes([0b110])), (2, bytes([0, 0b10])), (3, bytes([0b1000]))],
        )
        connection.commit()
        connection.close()
        units = self.import_cover("coverage-py", ".coverage")
        self.assertEqual(units, {"tests/test_fee.py::test_free": ["pkg/fee.py:3", "pkg/fee.py:9"]})

    def test_mutation_report_keeps_status_and_resolves_test_names(self):
        report = {
            "schemaVersion": "2",
            "thresholds": {"high": 80, "low": 60},
            "testFiles": {"src/fee.test.ts": {"tests": [{"id": "7", "name": "fee free above 100"}]}},
            "files": {
                "src/fee.ts": {
                    "language": "typescript",
                    "source": "",
                    "mutants": [
                        {
                            "id": "3", "mutatorName": "EqualityOperator", "status": "Killed",
                            "location": {"start": {"line": 4, "column": 7}, "end": {"line": 4, "column": 9}},
                            "coveredBy": ["7"], "killedBy": ["7"],
                        },
                        {
                            "id": "4", "mutatorName": "StringLiteral", "status": "Survived",
                            "location": {"start": {"line": 9, "column": 1}, "end": {"line": 9, "column": 5}},
                        },
                    ],
                }
            },
        }
        self.write("mutation.json", json.dumps(report))
        result = self.run_script("import", "mutation-report", "mutation.json")
        self.assertEqual(result.returncode, 0, result.stderr)
        records = [json.loads(line) for line in result.stdout.splitlines()]
        name = "src/fee.test.ts::fee free above 100"
        self.assertEqual(
            records,
            [
                {"mutant": "src/fee.ts:4:EqualityOperator:3", "status": "Killed",
                 "covered_by": [name], "killed_by": [name]},
                {"mutant": "src/fee.ts:9:StringLiteral:4", "status": "Survived",
                 "covered_by": None, "killed_by": []},
            ],
        )


    def test_mutation_report_keeps_same_named_tests_of_one_file_apart(self):
        report = {
            "schemaVersion": "2",
            "thresholds": {"high": 80, "low": 60},
            "testFiles": {"src/fmt.test.ts": {"tests": [
                {"id": "1", "name": "formats a date"},
                {"id": "2", "name": "formats a date"},
            ]}},
            "files": {"src/fmt.ts": {"language": "typescript", "source": "", "mutants": [
                {"id": "9", "mutatorName": "StringLiteral", "status": "Killed",
                 "location": {"start": {"line": 2, "column": 1}, "end": {"line": 2, "column": 4}},
                 "coveredBy": ["1", "2"], "killedBy": ["2"]},
            ]}},
        }
        self.write("mutation.json", json.dumps(report))
        result = self.run_script("import", "mutation-report", "mutation.json")
        self.assertEqual(result.returncode, 0, result.stderr)
        record = json.loads(result.stdout)
        first = "src/fmt.test.ts::formats a date"
        self.assertEqual(record["covered_by"], [first, first + "#2"])
        self.assertEqual(record["killed_by"], [first + "#2"])
        self.assertIn("1 test names repeat", result.stderr)


class Usage(Workspace):
    def test_malformed_input_is_a_usage_error_not_a_clean_result(self):
        cut = self.write("cut.txt", "A\n")
        result = self.run_script("delta", "--cover", self.write("bad.jsonl", "{not json\n"), "--cut", cut)
        self.assertEqual(result.returncode, 2)
        self.assertIn("not JSON", result.stderr)
        self.assertEqual(self.run_script("delta", "--cut", cut).returncode, 2)

    def test_a_string_where_a_list_belongs_is_a_usage_error(self):
        cover = self.write("cover.jsonl", COVER)
        cut = self.write("cut.txt", "A\n")
        cases = {
            "cut ids": ("delta", "--cover", cover, "--cut", self.write("c.txt", '{"tests": "BCD"}\n')),
            "cut null": ("delta", "--cover", cover, "--cut", self.write("n.txt", '{"tests": null}\n')),
            "killers": ("delta", "--kills", self.write("k.jsonl", [{"mutant": "m", "killed_by": "AB"}]), "--cut", cut),
            "covering": ("delta", "--cut", cut, "--kills",
                         self.write("k2.jsonl", [{"mutant": "m", "covered_by": "AB", "killed_by": []}])),
            "units": ("delta", "--cover", self.write("u.jsonl", [{"test": "A", "units": [{"f": 1}]}]), "--cut", cut),
            "unit string": ("delta", "--cover", self.write("u2.jsonl", [{"test": "A", "units": "f:1"}]), "--cut", cut),
            "witness": ("witness", "--cover", cover, "--pairs", self.write("p.jsonl", [{"test": "B", "witness": "A"}])),
            "cases": ("witness", "--cover", cover, "--pairs", self.write("p2.jsonl", [{"cases": "B", "witness": ["A"]}])),
            "seconds": ("facts", "--cover", cover, "--cost", self.write("s.jsonl", [{"test": "A", "seconds": "fast"}])),
            "test id": ("facts", "--cover", self.write("t.jsonl", [{"test": 7, "units": []}])),
        }
        for name, arguments in cases.items():
            with self.subTest(name):
                result = self.run_script(*arguments)
                self.assertEqual(result.returncode, 2, result.stdout)
                self.assertIn("must be", result.stderr)

    def test_coverage_file_without_test_contexts_is_refused(self):
        database = self.root / ".coverage"
        connection = sqlite3.connect(database)
        connection.executescript(
            "create table file (id integer primary key, path text);"
            "create table context (id integer primary key, context text);"
            "create table line_bits (file_id integer, context_id integer, numbits blob);"
            "create table arc (file_id integer, context_id integer, fromno integer, tono integer);"
            "insert into context values (1, '');"
        )
        connection.close()
        result = self.run_script("import", "coverage-py", ".coverage")
        self.assertEqual(result.returncode, 2)
        self.assertIn("no test contexts", result.stderr)


if __name__ == "__main__":
    unittest.main()
