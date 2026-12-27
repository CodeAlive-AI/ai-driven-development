"""Offline regression checks for the installed library. Run with python3 scripts/test_navigation.py."""

import io
import unittest
from contextlib import redirect_stderr, redirect_stdout
from unittest.mock import patch

import check_skill as checker
import find_pattern as finder
import split_spec as splitter


def run(*args):
    output = io.StringIO()
    with redirect_stdout(output), redirect_stderr(output):
        code = finder.main(list(args))
    return code, output.getvalue()


class Navigation(unittest.TestCase):
    def test_indented_headings_in_source_and_lookup(self):
        lines = ["## E.3 - Example", " #### E.3:4.2 - First", "   #### E.3:4.3 - Second",
                 "    #### E.3:4.4 - Code", "~~~", "  #### E.3:4.5 - Fenced", "~~~"]
        doc = splitter.Doc("FPF-Spec.md", "core", "sections", lines)
        splitter.scan(doc)
        expected = [(1, 2), (2, 4), (3, 4)]
        self.assertEqual([(h.line + 1, h.level) for h in doc.headings], expected)
        with patch.object(finder, "file_lines", return_value=lines):
            self.assertEqual([(n, d) for n, d, _ in finder.headings("example")], expected)

    def test_installed_precedence_section(self):
        code, text = run("--read", "E.3:4.2")
        self.assertEqual(code, 0)
        self.assertIn("#### E.3:4.2 ", text)
        self.assertIn("Precedence Stack", text)
        self.assertNotIn("#### E.3:4.3 ", text)

    def test_summary_does_not_copy_the_chapters_fragment_to_the_index(self):
        self.assertEqual(splitter.first_sentence(["Start with [the disputed case](#case) and test it."]),
                         "Start with the disputed case and test it.")

    def test_search_by_symptom(self):
        for query, expected in (("test passed users", "E.13"), ("shared failure", "E.13"),
                                ("missing cases", "C.16.MR"), ("repeated alerts", "C.16.MR"),
                                ("progress indicator", "A.3.3.TR"), ("urgent fix", "C.43"),
                                ("same settings", "C.28.CM"), ("slow component", "C.39.WI")):
            with self.subTest(query=query):
                code, text = run("--search", query)
                self.assertEqual(code, 0)
                first = next(line for line in text.splitlines() if line.startswith("["))
                self.assertIn(f"→ {expected} ", first)

    def test_nested_headings_in_both_layouts(self):
        for ref, parent in (("C.40:4.8.1", "C.40"), ("SYSE.Reference:5.2", "SYSE.Reference:5"),
                            ("FPF.Reference:16.7.2", "FPF.Reference:16"), ("HCD.12:4.1", "HCD.12")):
            with self.subTest(ref=ref):
                rel = finder.Library().pats[parent][1]
                start = next(n for n, line in enumerate(finder.file_lines(rel), 1)
                             if line.startswith("#") and f" {ref} " in line)
                code, text = run(ref.lower(), "F.19")
                self.assertEqual(code, 0)
                self.assertIn(f"line {start}\n", text)
                code, text = run("--read", ref)
                self.assertEqual(code, 0)
                self.assertIn(f"L{start} #", text)
                self.assertIn(rel, text)

    def test_does_not_invent_a_missing_section(self):
        for args in [("A.15.7:999",), ("C.40:4.8.10", "F.19"), ("--read", "SYSE.Reference:5.999"),
                     ("--read", "GOALS"), ("--read", "GOALS.7", "F.19")]:
            with self.subTest(args=args):
                self.assertNotEqual(run(*args)[0], 0)

    def test_annex_requires_its_letter(self):
        code, text = run("--read", "C.3.A:Annex")
        self.assertNotEqual(code, 0)
        self.assertIn("C.3.A:Annex B", text)
        code, text = run("--read", "C.3.A:Annex B")
        self.assertEqual(code, 0)
        self.assertIn("#### C.3.A:Annex B", text)
        self.assertNotIn("#### C.3.A:Annex C", text)

    def test_fenced_examples_and_section_end(self):
        lines = ["## F.19 - Example", "### F.19:4 - Solution", "````md", "```",
                 "##### F.19:4.1 - Imaginary", "````", "###### F.19:4.2 - Real", "wanted",
                 "###### F.19:4.3 - Next", "outside"]
        with patch.object(finder, "file_lines", return_value=lines):
            self.assertNotEqual(run("F.19:4.1")[0], 0)
            code, text = run("--read", "F.19:4.2")
            self.assertEqual(code, 0)
            self.assertIn("wanted", text)
            self.assertNotIn("outside", text)

    def test_application_excerpts_and_continuation(self):
        code, text = run("--read", "C.28.CM")
        self.assertEqual(code, 0)
        for part in ("C.28.CM:1 (lines", "C.28.CM:4 (lines", "C.28.CM:7 (lines", "Continue at L"):
            self.assertIn(part, text)
        self.assertNotIn("### C.28.CM:2 ", text)
        self.assertIn("not when:", run("C.11.DUA")[1])

    def test_checker_rejects_unknown_routes_and_dead_sections(self):
        fixture = """### Map C — Common troubles
| Situation | Start |
|---|---|
| A genuine case | C.38 — see GOAL.7 |
| Missing route | Unknown |
"""
        with patch.object(checker, "problems", []) as errors:
            lib = finder.Library()
            checker.check_routes(lib, fixture)
            checker.check_ids("map", ["C.40:4.8.999 and SYSE.Reference:5.999"], lib)
            checker.check_ids("map", fixture.splitlines(), lib)
            self.assertEqual(len(errors), 4, errors)
            self.assertIn("GOAL.7", errors[-1])
            self.assertIn("SKILL.md:5", errors[0])

    def test_bad_domain_start_is_reported_before_search_drops_it(self):
        lib = finder.Library()
        rel = lib.pubs["GOALS"][1]
        lines = ["- **Start with:** GOALS.7:999. See GOALS.Reference:End."]
        with patch.object(checker, "problems", []) as errors, patch.object(lib, "entry_files", return_value=[rel]), \
                patch.object(checker, "file_lines", return_value=lines):
            self.assertEqual(checker.check_entry_sections(lib), 1)
            self.assertEqual(len(errors), 1)
            self.assertIn(f"{rel}:1", errors[0])
            self.assertIn("GOALS.7:999", errors[0])

    def test_search_and_existing_entries(self):
        for query, expected in (("agent handoff", "A.15.10"), ("subagent", "SYSE.44"),
                                ("shorten text", "A.6.3.CSC"), ("shared specialists okr", "GOALS.3")):
            with self.subTest(query=query):
                code, text = run("--search", query)
                self.assertEqual(code, 0)
                first = [line for line in text.splitlines() if line.startswith("[")][:3]
                self.assertTrue(any(expected in line for line in first), first)
        self.assertIn("weak evidence", run("--search", "agent", "zzzzunrelated")[1])
        self.assertIn("JOINT-OKR", run("GOALS")[1])


if __name__ == "__main__":
    unittest.main()
