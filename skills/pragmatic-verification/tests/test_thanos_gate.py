"""Tests of scripts/thanos_gate.py through its command line. Expectations are worked out by hand."""
import json
import os
import subprocess
import sys
import tempfile
import unittest

SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts", "thanos_gate.py")

A = "tests/test_a.py"
B = "tests/api/test_b.py"
ONE, TWO, THREE, FOUR = (f"{A}::test_{n}" for n in ("one", "two", "three", "four"))
R1, R2 = f"{B}::test_route[1]", f"{B}::test_route[2]"

TEST_A = """def test_one():
    assert total([]) == 0

def test_two():
    assert total([]) == 0  # again

def test_three():
    assert callable(total)

def test_four():
    assert total([1, 2]) == 3
"""
TEST_B = """def test_route(n):
    resp = client.post("/total", json=[n])
"""


def file_a(**over):
    rec = {"t": "file", "file": A, "level": "unit", "subject": "cart.total", "deps": "real: none",
           "cases": 4, "keep": 2, "delete": 2, "merge": 0, "move": 0, "gap": 0, "unsure": 0, "read": "full"}
    rec.update(over)
    return rec


def file_b(**over):
    rec = {"t": "file", "file": B, "level": "integration", "subject": "POST /total", "deps": "real: http",
           "cases": 2, "keep": 1, "delete": 0, "merge": 0, "move": 1, "gap": 0, "unsure": 0, "read": "full"}
    rec.update(over)
    return rec


def twin(**over):
    rec = {"t": "verdict", "v": "delete", "class": "twin", "file": A, "cases": [TWO],
           "quote": "assert total([]) == 0  # again", "why": "same outcome and mechanism as test_one",
           "witness": [ONE]}
    rec.update(over)
    return rec


def trivial(**over):
    rec = {"t": "verdict", "v": "delete", "class": "trivial", "file": A, "cases": [THREE],
           "quote": "assert callable(total)", "why": "the existence of a function"}
    rec.update(over)
    return rec


def move(**over):
    rec = {"t": "verdict", "v": "move", "class": "rule-table", "file": B, "cases": [R2],
           "quote": 'resp = client.post("/total", json=[n])', "why": "rows differ only in data",
           "to": "unit: cart.total", "stays": "row 1 through the API", "witness": [R1]}
    rec.update(over)
    return rec


def end(**over):
    rec = {"t": "end", "task": "s01", "files": 2, "cases": 6, "not_read": [], "ran": [], "note": ""}
    rec.update(over)
    return rec


def clean():
    return [file_a(), file_b(), twin(), trivial(), move(), end()]


class GateCase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = self.tmp.name
        self.root = os.path.join(self.dir, "repo")
        os.makedirs(os.path.join(self.root, "tests", "api"))
        self.write(os.path.join("repo", A), TEST_A)
        self.write(os.path.join("repo", B), TEST_B)
        self.manifest = self.write("cases.txt", "\n".join([ONE, TWO, THREE, FOUR, R1, R2]) + "\n")

    def write(self, name, text):
        path = os.path.join(self.dir, name)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
        return path

    def records(self, recs, name="s01.jsonl"):
        lines = [r if isinstance(r, str) else json.dumps(r) for r in recs]
        return self.write(os.path.join("out", name), "\n".join(lines) + "\n")

    def gate(self, recs, *extra, root=True):
        path = recs if isinstance(recs, str) else self.records(recs)
        cmd = [sys.executable, SCRIPT, "--manifest", self.manifest, "--json", path]
        if root:
            cmd += ["--root", self.root]
        proc = subprocess.run(cmd + list(extra), capture_output=True, text=True)
        result = json.loads(proc.stdout) if proc.stdout.strip().startswith("{") else None
        return proc, result

    def codes(self, recs, *extra, root=True):
        proc, result = self.gate(recs, *extra, root=root)
        self.assertEqual(proc.returncode, 1, proc.stdout + proc.stderr)
        return [p["code"] for p in result["problems"]], result

    def guarded(self, *entries):
        return self.write("guarded.txt", "\n".join(entries) + "\n")


class Clean(GateCase):
    def test_clean_records_pass(self):
        proc, result = self.gate(clean())
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertTrue(result["clean"])
        self.assertEqual(result["cases"], 6)
        self.assertEqual(result["files"], 2)
        self.assertEqual(result["verdicts"],
                         {"keep": 3, "delete": 2, "merge": 0, "move": 1, "gap": 0, "unsure": 0})
        self.assertEqual(result["classes"], {"rule-table": 1, "trivial": 1, "twin": 1})
        self.assertEqual(result["guarded_cuts"], [])

    def test_cut_and_move_lists_are_written_in_manifest_order(self):
        cut, moves = os.path.join(self.dir, "cut.txt"), os.path.join(self.dir, "moves.txt")
        recs = [file_a(), file_b(), trivial(), twin(), move(), end()]
        proc, _ = self.gate(recs, "--cut-out", cut, "--moves-out", moves)
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        with open(cut) as handle:
            self.assertEqual(handle.read().split("\n"), [TWO, THREE, ""])
        with open(moves) as handle:
            self.assertEqual(handle.read().split("\n"), [R2, ""])

    def test_list_from_a_failed_gate_says_so(self):
        cut = os.path.join(self.dir, "cut.txt")
        proc, _ = self.gate([file_a(), file_b(), twin(witness=[]), trivial(), move(), end()], "--cut-out", cut)
        self.assertEqual(proc.returncode, 1)
        with open(cut) as handle:
            lines = handle.read().split("\n")
        self.assertTrue(lines[0].startswith("# thanos_gate: 1 problems"))
        self.assertEqual(lines[1:], [TWO, THREE, ""])

    def test_merged_cases_are_in_the_cut_list(self):
        cut = os.path.join(self.dir, "cut.txt")
        recs = [file_a(delete=1, merge=1), file_b(), twin(v="merge"), trivial(), move(), end()]
        proc, result = self.gate(recs, "--cut-out", cut)
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertEqual(result["verdicts"]["merge"], 1)
        with open(cut) as handle:
            self.assertEqual(handle.read().split("\n"), [TWO, THREE, ""])

    def test_text_report_names_counts_and_problems(self):
        path = self.records([file_a(), file_b(), twin(witness=[]), trivial(), move(), end()])
        proc = subprocess.run([sys.executable, SCRIPT, "--manifest", self.manifest, path],
                              capture_output=True, text=True)
        self.assertEqual(proc.returncode, 1)
        self.assertIn("6 cases in 2 files", proc.stdout)
        self.assertIn("keep 3, delete 2, merge 0, move 1, gap 0, unsure 0", proc.stdout)
        self.assertIn("problems: 1", proc.stdout)
        self.assertIn("[no-witness]", proc.stdout)
        self.assertNotIn("warnings:", proc.stdout)

    def test_a_directory_of_record_files_is_merged(self):
        self.records([file_a(), twin(), trivial(), end(files=1, cases=4)], "s01.jsonl")
        self.records([file_b(), move(), end(task="s02", files=1, cases=2)], "s02.jsonl")
        proc, result = self.gate(os.path.join(self.dir, "out"))
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertEqual(result["verdicts"]["delete"], 2)
        self.assertEqual(result["verdicts"]["move"], 1)

    def test_a_keep_record_with_a_note_is_allowed(self):
        keep = {"t": "verdict", "v": "keep", "file": A, "cases": [FOUR],
                "quote": "assert total([1, 2]) == 3", "why": "the only sum of two items"}
        proc, result = self.gate([file_a(), file_b(), twin(), trivial(), keep, move(), end()])
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertEqual(result["verdicts"]["keep"], 3)


class Receipts(GateCase):
    def test_file_without_a_record_has_no_verdict(self):
        codes, result = self.codes([file_a(), twin(), trivial(), end(files=1, cases=4)])
        self.assertEqual(codes, ["no-verdict"])
        self.assertEqual(result["problems"][0]["where"], B)
        self.assertEqual(result["verdicts"]["none"], 2)
        self.assertEqual(result["verdicts"]["keep"], 2)

    def test_counts_that_do_not_add_up(self):
        codes, _ = self.codes([file_a(keep=3), file_b(), twin(), trivial(), move(), end()])
        self.assertEqual(codes, ["counts"])

    def test_counts_that_disagree_with_the_verdict_records(self):
        codes, result = self.codes([file_a(keep=3, delete=1), file_b(), twin(), trivial(), move(), end()])
        self.assertEqual(codes, ["counts"])
        self.assertIn("says 1 delete", result["problems"][0]["detail"])
        self.assertIn("name 2", result["problems"][0]["detail"])

    def test_cases_that_disagree_with_the_manifest(self):
        codes, _ = self.codes([file_a(cases=5, keep=3), file_b(), twin(), trivial(), move(), end(cases=7)])
        self.assertEqual(codes, ["cases-mismatch"])

    def test_unknown_case(self):
        ghost = trivial(cases=[f"{A}::test_ghost"])
        codes, _ = self.codes([file_a(delete=1, keep=3), file_b(), twin(), ghost, move(), end()])
        self.assertEqual(codes, ["unknown-case"])

    def test_second_verdict_for_a_case(self):
        again = trivial(cases=[TWO], quote="assert total([]) == 0")
        codes, _ = self.codes([file_a(delete=1, keep=3), file_b(), twin(), again, move(), end()])
        self.assertEqual(codes, ["duplicate-verdict"])

    def test_case_listed_under_another_file(self):
        codes, _ = self.codes([file_a(), file_b(), twin(), trivial(file=B), move(), end()])
        self.assertEqual(codes, ["file-mismatch", "quote"])

    def test_missing_end_record(self):
        codes, _ = self.codes([file_a(), file_b(), twin(), trivial(), move()])
        self.assertEqual(codes, ["no-end"])

    def test_end_record_that_disagrees(self):
        codes, _ = self.codes([file_a(), file_b(), twin(), trivial(), move(), end(cases=5)])
        self.assertEqual(codes, ["end-count"])

    def test_file_not_read_in_full(self):
        codes, _ = self.codes([file_a(read="partial"), file_b(), twin(), trivial(), move(), end()])
        self.assertEqual(codes, ["not-read"])

    def test_source_files_left_unread_are_a_warning(self):
        proc, result = self.gate(clean()[:-1] + [end(not_read=["src/cart.py: no verdict depends on it"])])
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertEqual([w["code"] for w in result["warnings"]], ["not-read"])

    def test_helper_file_without_cases_may_have_a_record(self):
        helper = file_a(file="tests/helpers.py", cases=0, keep=0, delete=0)
        proc, result = self.gate([file_a(), file_b(), helper, twin(), trivial(), move(), end(files=3)])
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertEqual(result["files"], 2)
        codes, _ = self.codes([file_a(), file_b(), file_a(file="tests/ghost.py", cases=1, keep=1, delete=0),
                               twin(), trivial(), move(), end(files=3, cases=7)])
        self.assertEqual(codes, ["unknown-file"])

    def test_second_file_record(self):
        self.records([file_a(), twin(), trivial(), end(files=1, cases=4)], "s01.jsonl")
        self.records([file_a(), file_b(), move(), end(task="s02")], "s02.jsonl")
        codes, _ = self.codes(os.path.join(self.dir, "out"))
        self.assertEqual(codes, ["duplicate-file"])

    def test_text_around_the_records_is_reported(self):
        codes, _ = self.codes(["```json"] + clean() + ["```"])
        self.assertEqual(codes, ["parse", "parse"])

    def test_records_out_of_order(self):
        codes, _ = self.codes([file_a(), twin(), file_b(), trivial(), move(), end()])
        self.assertEqual(codes, ["order"])


class Fields(GateCase):
    def test_quote_must_occur_in_its_file(self):
        codes, result = self.codes([file_a(), file_b(), twin(quote="assert total([]) == 1"), trivial(), move(), end()])
        self.assertEqual(codes, ["quote"])
        self.assertIn(A, result["problems"][0]["detail"])

    def test_quote_must_sit_inside_the_case_when_the_manifest_has_lines(self):
        lines = {ONE: 1, TWO: 4, THREE: 7, FOUR: 10, R1: 1, R2: 1}
        self.manifest = self.write("cases.jsonl", "".join(
            json.dumps({"test": c, "file": A if "test_a" in c else B, "line": n}) + "\n" for c, n in lines.items()))
        proc, _ = self.gate(clean())
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        # "assert total([]) == 0" is in the file at lines 2 and 5; test_three is lines 7 to 9.
        codes, result = self.codes([file_a(), file_b(), twin(), trivial(quote="assert total([]) == 0"), move(), end()])
        self.assertEqual(codes, ["quote-elsewhere"])
        self.assertIn("lines 7-9", result["problems"][0]["detail"])
        # A keep that quotes another case's line loses nothing: a warning.
        note = {"t": "verdict", "v": "keep", "file": A, "cases": [FOUR], "quote": "assert callable(total)", "why": "note"}
        proc, result = self.gate([file_a(), file_b(), twin(), trivial(), note, move(), end()])
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertEqual([w["code"] for w in result["warnings"]], ["quote-elsewhere"])
        # One record for two cases that are not neighbours: the case between them is not theirs.
        both = {"t": "verdict", "v": "keep", "file": A, "cases": [ONE, FOUR],
                "quote": "assert total([]) == 0  # again", "why": "note"}
        proc, result = self.gate([file_a(), file_b(), twin(), trivial(), both, move(), end()])
        self.assertEqual([w["code"] for w in result["warnings"]], ["quote-elsewhere"])
        self.assertIn("lines 1-3, 10-11", result["warnings"][0]["detail"])
        # The last case of a file runs to its end.
        keep = {"t": "verdict", "v": "keep", "file": A, "cases": [FOUR], "quote": "assert total([1, 2]) == 3", "why": "note"}
        proc, _ = self.gate([file_a(), file_b(), twin(), trivial(), keep, move(), end()])
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)

    def test_record_cannot_point_outside_the_root(self):
        outside = self.write("outside.py", "assert callable(total)\n")
        for name in ("../outside.py", outside):
            with self.subTest(name):
                codes, _ = self.codes([file_a(), file_b(), twin(), trivial(file=name), move(), end()])
                self.assertEqual(codes, ["file-mismatch", "no-file"])

    def test_field_of_the_wrong_type_is_a_problem_not_a_crash(self):
        for over in ({"why": 5}, {"class": ["trivial"]}, {"quote": {"line": 8}}, {"file": [A]}):
            with self.subTest(over):
                codes, _ = self.codes([file_a(), file_b(), twin(), trivial(**over), move(), end()])
                self.assertEqual(codes, ["bad-field", "counts"])
        codes, result = self.codes([file_a(), file_b(), twin(witness=[{"id": 1}]), trivial(), move(), end()])
        self.assertEqual(codes, ["bad-field", "counts"])
        self.assertIn("witness", result["problems"][0]["detail"])
        codes, _ = self.codes([file_a(), file_b(level=["integration"]), twin(), trivial(), move(), end()])
        self.assertEqual(codes[0], "bad-field")
        self.assertIn("no-verdict", codes)
        codes, result = self.codes([file_a(), file_b(file=None), twin(), trivial(), move(), end()])
        self.assertEqual(codes[0], "bad-field")
        self.assertIn("file", result["problems"][0]["detail"])

    def test_quote_is_not_looked_up_without_a_root(self):
        recs = [file_a(), file_b(), twin(quote="assert total([]) == 1"), trivial(), move(), end()]
        proc, result = self.gate(recs, root=False)
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)

    def test_quote_is_required(self):
        codes, _ = self.codes([file_a(), file_b(), twin(quote=""), trivial(), move(), end()], root=False)
        self.assertEqual(codes, ["no-quote"])

    def test_quote_over_the_limit_is_a_warning(self):
        proc, result = self.gate([file_a(), file_b(), twin(quote="x" * 201), trivial(), move(), end()], root=False)
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertEqual([w["code"] for w in result["warnings"]], ["quote-long"])
        proc, result = self.gate([file_a(), file_b(), twin(quote="x" * 200), trivial(), move(), end()], root=False)
        self.assertEqual(result["warnings"], [])

    def test_unknown_verdict_and_class(self):
        codes, _ = self.codes([file_a(), file_b(), twin(), trivial(**{"class": "boring"}), move(), end()])
        self.assertEqual(codes, ["bad-class"])
        codes, _ = self.codes([file_a(), file_b(), twin(), trivial(v="drop"), move(), end()])
        self.assertEqual(codes, ["bad-verdict", "counts"])

    def test_delete_needs_a_class(self):
        rec = trivial()
        del rec["class"]
        codes, _ = self.codes([file_a(), file_b(), twin(), rec, move(), end()])
        self.assertEqual(codes, ["no-class"])
        codes, _ = self.codes([file_a(), file_b(), twin(), trivial(**{"class": " "}), move(), end()])
        self.assertEqual(codes, ["no-class"])

    def test_empty_class_on_a_keep_is_no_class(self):
        keep = {"t": "verdict", "v": "keep", "class": "", "file": A, "cases": [FOUR],
                "quote": "assert total([1, 2]) == 3", "why": "note"}
        proc, result = self.gate([file_a(), file_b(), twin(), trivial(), keep, move(), end()])
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertEqual(result["classes"], {"rule-table": 1, "trivial": 1, "twin": 1})

    def test_move_class_with_a_delete(self):
        rec = move(v="delete")
        codes, _ = self.codes([file_a(), file_b(move=0, delete=1), twin(), trivial(), rec, end()])
        self.assertEqual(codes, ["class-verdict"])

    def test_move_needs_a_target_and_what_stays(self):
        codes, _ = self.codes([file_a(), file_b(), twin(), trivial(), move(stays=""), end()])
        self.assertEqual(codes, ["no-target"])

    def test_reason_is_required_and_short(self):
        codes, _ = self.codes([file_a(), file_b(), twin(), trivial(why=" "), move(), end()])
        self.assertEqual(codes, ["no-why"])
        proc, result = self.gate([file_a(), file_b(), twin(), trivial(why="w " * 31), move(), end()])
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertEqual([w["code"] for w in result["warnings"]], ["why-long"])
        self.assertEqual(result["problems"], [])
        proc, result = self.gate([file_a(), file_b(), twin(), trivial(why="w " * 30), move(), end()])
        self.assertEqual(result["warnings"], [])


class Moves(GateCase):
    def test_move_with_nothing_to_check_is_a_warning(self):
        proc, result = self.gate([file_a(), file_b(), twin(), trivial(), move(witness=[]), end()])
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertEqual([w["code"] for w in result["warnings"]], ["move-no-witness"])

    def test_move_needs_a_class_of_move(self):
        rec = move()
        del rec["class"]
        codes, _ = self.codes([file_a(), file_b(), twin(), trivial(), rec, end()])
        self.assertEqual(codes, ["no-class"])
        codes, _ = self.codes([file_a(), file_b(), twin(), trivial(), move(**{"class": "twin"}), end()])
        self.assertEqual(codes, ["class-verdict"])

    def test_case_that_stays_must_stay(self):
        # The move leans on row 1, and another record deletes row 1.
        gone = {"t": "verdict", "v": "delete", "class": "cosmetic", "file": B, "cases": [R1],
                "quote": 'resp = client.post("/total", json=[n])', "why": "wording only"}
        codes, result = self.codes([file_a(), file_b(keep=0, delete=1), twin(), trivial(), move(), gone, end()])
        self.assertEqual(codes, ["witness-cut"])
        self.assertIn("nothing that stays", result["problems"][0]["detail"])

    def test_move_may_name_lower_tests_that_exist(self):
        proc, result = self.gate([file_a(), file_b(), twin(), trivial(), move(witness=[FOUR, R1]), end()])
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertEqual(result["warnings"], [])


class Witnesses(GateCase):
    def test_twin_without_a_witness(self):
        codes, _ = self.codes([file_a(), file_b(), twin(witness=[]), trivial(), move(), end()])
        self.assertEqual(codes, ["no-witness"])

    def test_merge_without_a_witness(self):
        rec = twin(v="merge")
        del rec["witness"], rec["class"]
        codes, _ = self.codes([file_a(delete=1, merge=1), file_b(), rec, trivial(), move(), end()])
        self.assertEqual(codes, ["no-witness"])

    def test_witness_that_is_cut_with_nothing_behind_it(self):
        codes, result = self.codes([file_a(), file_b(), twin(witness=[THREE]), trivial(), move(), end()])
        self.assertEqual(codes, ["witness-cut"])
        self.assertIn("nothing that stays", result["problems"][0]["detail"])

    def test_witness_chain_is_followed_to_the_case_that_stays(self):
        second = trivial(**{"class": "twin"}, witness=[ONE])
        codes, result = self.codes([file_a(), file_b(), twin(witness=[THREE]), second, move(), end()])
        self.assertEqual(codes, ["witness-cut"])
        self.assertIn(f"ends in: {ONE}", result["problems"][0]["detail"])

    def test_two_cases_cut_as_each_other(self):
        first = twin(cases=[ONE], quote="assert total([]) == 0", witness=[TWO])
        second = twin(cases=[TWO], witness=[ONE])
        codes, _ = self.codes([file_a(), file_b(), first, second, move(), end()])
        self.assertEqual(codes, ["witness-cycle", "witness-cycle"])

    def test_cycle_of_three(self):
        first = twin(cases=[ONE], quote="assert total([]) == 0", witness=[TWO])
        second = twin(cases=[TWO], witness=[THREE])
        third = trivial(**{"class": "twin"}, witness=[ONE])
        codes, _ = self.codes([file_a(keep=1, delete=3), file_b(), first, second, third, move(), end()])
        self.assertEqual(codes, ["witness-cycle"] * 3)

    def test_case_as_its_own_witness(self):
        codes, _ = self.codes([file_a(), file_b(), twin(witness=[TWO]), trivial(), move(), end()])
        self.assertEqual(codes, ["witness-self"])

    def test_witness_outside_the_manifest(self):
        codes, _ = self.codes([file_a(), file_b(), twin(witness=[f"{A}::test_ghost"]), trivial(), move(), end()])
        self.assertEqual(codes, ["witness-unknown"])

    def test_witness_in_a_file_no_record_covers(self):
        recs = [file_a(), twin(witness=[R1]), trivial(), end(files=1, cases=4)]
        codes, _ = self.codes(recs)
        self.assertEqual(codes, ["no-verdict", "witness-unread"])

    def test_witness_that_is_a_gap_does_not_stand(self):
        gap = {"t": "verdict", "v": "gap", "file": A, "cases": [ONE],
               "quote": "assert total([]) == 0", "why": "the empty cart has no working check"}
        codes, result = self.codes([file_a(keep=1, gap=1), file_b(), gap, twin(), trivial(), move(), end()])
        self.assertEqual(codes, ["witness-cut"])
        self.assertIn("itself gap", result["problems"][0]["detail"])

    def test_lower_level_survivor_is_not_a_twin(self):
        rec = move(v="delete", witness=[FOUR], **{"class": "twin"})
        codes, _ = self.codes([file_a(), file_b(move=0, delete=1), twin(), trivial(), rec, end()])
        self.assertEqual(codes, ["witness-below"])

    def test_lower_level_survivor_stands_for_no_upper_delete(self):
        rec = {"t": "verdict", "v": "delete", "class": "no-oracle", "file": B, "cases": [R2],
               "quote": 'resp = client.post("/total", json=[n])', "why": "no assertion", "witness": [FOUR]}
        codes, result = self.codes([file_a(), file_b(move=0, delete=1), twin(), trivial(), rec, end()])
        self.assertEqual(codes, ["witness-below"])

    def test_level_that_is_not_given_is_said(self):
        rec = twin(witness=[ONE, R1])
        records = [file_a(), file_b(level="other"), rec, trivial(), move(), end()]
        proc, result = self.gate(records)
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertEqual([w["code"] for w in result["warnings"]], ["level-unknown"])

    def test_same_level_twin_is_fine_and_an_outer_witness_too(self):
        rec = twin(witness=[ONE, R1])
        proc, _ = self.gate([file_a(), file_b(), rec, trivial(), move(), end()])
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)


class Guarded(GateCase):
    def test_guarded_cut_without_a_witness(self):
        codes, result = self.codes(clean(), "--guarded", self.guarded(THREE))
        self.assertEqual(codes, ["guarded-no-witness"])
        self.assertEqual(result["guarded_cuts"], [THREE])

    def test_guarded_cut_with_a_witness_is_listed_for_review(self):
        proc, result = self.gate(clean(), "--guarded", self.guarded(TWO))
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertEqual(result["guarded_cuts"], [TWO])

    def test_guarded_prefix(self):
        codes, result = self.codes(clean(), "--guarded", self.guarded(f"{A}::*"))
        self.assertEqual(codes, ["guarded-no-witness"])
        self.assertEqual(result["guarded_cuts"], [TWO, THREE])

    def test_guard_found_by_the_worker_counts(self):
        codes, result = self.codes([file_a(), file_b(), twin(), trivial(guard="reads a legacy format"), move(), end()])
        self.assertEqual(codes, ["guarded-no-witness"])
        self.assertEqual(result["guarded_cuts"], [THREE])
        proc, result = self.gate([file_a(), file_b(), twin(guard=["limit pair"]), trivial(), move(), end()])
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertEqual(result["guarded_cuts"], [TWO])

    def test_guarded_keep_is_not_listed(self):
        proc, result = self.gate(clean(), "--guarded", self.guarded(ONE, R1))
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertEqual(result["guarded_cuts"], [])


class Usage(GateCase):
    def run_raw(self, *args):
        return subprocess.run([sys.executable, SCRIPT] + list(args), capture_output=True, text=True)

    def test_missing_manifest_file(self):
        proc = self.run_raw("--manifest", os.path.join(self.dir, "nope.txt"), self.records(clean()))
        self.assertEqual(proc.returncode, 2)
        self.assertIn("cannot read", proc.stderr)

    def test_missing_records(self):
        proc = self.run_raw("--manifest", self.manifest, os.path.join(self.dir, "nope.jsonl"))
        self.assertEqual(proc.returncode, 2)

    def test_case_listed_twice_in_the_manifest(self):
        manifest = self.write("twice.txt", f"{ONE}\n{ONE}\n")
        proc = self.run_raw("--manifest", manifest, self.records(clean()))
        self.assertEqual(proc.returncode, 2)
        self.assertIn("listed twice", proc.stderr)

    def test_manifest_as_json_with_an_explicit_file(self):
        lines = [json.dumps({"test": c, "file": A if "test_a" in c else B})
                 for c in (ONE, TWO, THREE, FOUR, R1, R2)]
        manifest = self.write("cases.jsonl", "\n".join(lines) + "\n")
        proc = self.run_raw("--manifest", manifest, "--root", self.root, self.records(clean()))
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)


if __name__ == "__main__":
    unittest.main()
