"""Tests for the smart-fridge entry. Run: python3 -m unittest -v"""

import os
import subprocess
import sys
import tempfile
import unittest

import main

EXPECTED_WINNER = (
    "Update: 2 AM, fourth opening — he unplugged me to hide the last "
    "tiramisu, fork in hand; group chat, the power-outage alert "
    "reached everyone's phones."
)


class WinnerTest(unittest.TestCase):
    def test_winner_is_the_locked_line(self):
        self.assertEqual(main.winner(), EXPECTED_WINNER)

    def test_winner_within_gate(self):
        line = main.winner()
        self.assertTrue(1 <= len(line.encode("utf-8")) <= 180)
        self.assertNotIn("\n", line)
        self.assertEqual(line, line.strip())

    def test_winner_hits_brief(self):
        low = main.winner().lower()
        self.assertIn("2 am", low)
        self.assertIn("fourth", low)
        self.assertIn("group chat", low)  # premise the old line missed
        # Laugh word literally last, not the brief-required tail.
        self.assertTrue(low.rstrip(".").endswith("everyone's phones"))

    def test_winner_avoids_saturated_tropes(self):
        low = main.winner().lower()
        for trope in ("raccoon", "lasagna", "didn't count", "respawn",
                      "diet", "salad", "calorie", "gym"):
            self.assertNotIn(trope, low)

    def test_winner_wins_by_a_margin(self):
        ranked = main.ranked()
        self.assertEqual(ranked[0][1], EXPECTED_WINNER)
        self.assertGreater(ranked[0][0], ranked[1][0])


class PoolAndScoringTest(unittest.TestCase):
    def test_all_candidates_valid_and_unique(self):
        main.validate_candidates()  # raises on any violation
        self.assertEqual(len(main.CANDIDATES), len(set(main.CANDIDATES)))
        for line in main.CANDIDATES:
            self.assertTrue(1 <= len(line.encode("utf-8")) <= 180, line)

    def test_validate_rejects_bad_pools(self):
        with self.assertRaises(ValueError):
            main.validate_candidates([])
        with self.assertRaises(ValueError):
            main.validate_candidates(["same line", "same line"])
        with self.assertRaises(ValueError):
            main.validate_candidates(["x" * 181])
        with self.assertRaises(ValueError):
            main.validate_candidates(["two\nlines"])

    def test_scoring_is_deterministic(self):
        scores = [main.score(c) for c in main.CANDIDATES]
        self.assertEqual(scores, [main.score(c) for c in main.CANDIDATES])
        self.assertEqual(main.winner(), max(main.CANDIDATES, key=main.score))

    def test_breakdown_sums_to_score(self):
        for line in main.CANDIDATES:
            self.assertAlmostEqual(
                sum(main.score_breakdown(line).values()), main.score(line))

    def test_diluted_variants_lose_to_winner(self):
        # Passive and tail-diluted forms of the winning mechanism
        # must not beat the active laugh-last form.
        winner_score = main.score(EXPECTED_WINNER)
        for line in main.CANDIDATES:
            if line != EXPECTED_WINNER:
                self.assertLess(main.score(line), winner_score, line)


class OutputTest(unittest.TestCase):
    def test_main_writes_output(self):
        here = os.path.dirname(os.path.abspath(__file__))
        with tempfile.TemporaryDirectory() as d:
            out = os.path.join(d, "nested", "entry.txt")
            env = dict(os.environ, ENTRY_OUTPUT=out)
            subprocess.run([sys.executable, "main.py"], check=True,
                           env=env, cwd=here)
            with open(out, encoding="utf-8") as fh:
                self.assertEqual(fh.read(), main.winner() + "\n")


if __name__ == "__main__":
    unittest.main()
