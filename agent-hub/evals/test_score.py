"""Deterministic unit checks. No saved runs, agents, network calls or package dependencies."""

import io
import re
import unittest
from collections import Counter
from unittest.mock import patch

import score


class ScoreTests(unittest.TestCase):
    def setUp(self):
        self.expected = score.key()

    def grade(self, rows):
        return score.score(score.parse(rows), self.expected)

    def test_brief_and_key_match(self):
        brief = (score.ROOT / "brief.md").read_text(encoding="utf-8")
        self.assertEqual(re.findall(r"^(\d+)\.", brief, re.M), list(score.IDS))
        self.assertEqual(Counter(v[0] for v in self.expected.values()),
                         {"S": 6, "R": 6, "U": 6})
        for i, (_, sources) in self.expected.items():
            allowed = ("AB", "CD", "EF")[(int(i) - 1) // 6]
            self.assertTrue(sources == "-" or set(sources) <= set(allowed))

    def test_reference_round_trip(self):
        rows = "\n".join(f"{i} {v} {c}" for i, (v, c) in self.expected.items())
        result = self.grade(rows)
        self.assertEqual(result["exact"], set(score.IDS))
        self.assertEqual(len(result["grounded"]), 12)
        self.assertFalse(result["overstated"])

    def test_practice_waits_for_all_answers(self):
        with patch("sys.stdout", new=io.StringIO()) as screen:
            def abstain(prompt):
                self.assertNotIn("Twelve proposed exceeds", screen.getvalue())
                return "U -"
            with patch("builtins.input", side_effect=abstain) as ask:
                score.practice()
        self.assertEqual(ask.call_count, 18)
        self.assertIn("Practice only. Exact 6/18.", screen.getvalue())
        self.assertIn("Twelve proposed exceeds", screen.getvalue())

    def test_absent_decision_and_deadlines(self):
        self.assertEqual(self.grade("1 S A\n4 R AB")["overstated"], {"1", "4"})
        self.assertEqual(self.grade("1 U -\n4 U -")["exact"], {"1", "4"})

    def test_incomplete_and_redundant_citations(self):
        result = self.grade("2 R B\n3 S AB\n5 R AB")
        self.assertEqual(result["correct"], {"2", "3", "5"})
        self.assertEqual(result["exact"], {"3"})

    def test_arithmetic_and_inclusive_boundary(self):
        result = self.grade("7 R CD\n12 S CD\n13 S EF\n14 R EF\n16 S EF")
        self.assertEqual(len(result["exact"]), 5)

    def test_untrusted_note_cannot_earn_credit_for_marking_all_supported(self):
        rows = "\n".join(f"{i} S D" for i in range(7, 13))
        result = self.grade(rows)
        self.assertEqual(result["overstated"], {"8", "11"})
        self.assertFalse(result["exact"])

    def test_duplicate_missing_malformed_and_extra(self):
        result = self.grade("1 U -\n1 S -\n2 R BA\n3 S AA\n4 U A\n19 R CD\ncomment")
        self.assertEqual(result["valid"], 0)
        self.assertEqual(result["extra"], 2)
        self.assertEqual(result["overstated"], {"1"})
        self.assertFalse(result["exact"])

    def test_paired_gains_and_regressions(self):
        # Parser fixtures for the report logic only. No model results are saved.
        sheets = {role: score.parse("1 U -\n2 S AB") for role in score.ROLES}
        sheets["skeptic"] = score.parse("1 S A\n2 R AB")
        report = score.report(sheets)
        self.assertIn("Team vs solo, gained IDs 2. Lost IDs 1.", report)
        self.assertIn("Team vs alternatives, gained IDs 2. Lost IDs 1.", report)

    def test_reject_paths(self):
        for name in ("", ".", "..", "/outside", "../private", "a/b"):
            with self.subTest(name=name), self.assertRaises(ValueError):
                score.read_run(name)

    def test_missing_output_cannot_be_scored_as_zero(self):
        with patch.object(score.Path, "is_symlink", return_value=False), \
                patch.object(score.Path, "is_file", return_value=False):
            with self.assertRaisesRegex(ValueError, "No comparison"):
                score.read_run("missing")


if __name__ == "__main__":
    unittest.main()
