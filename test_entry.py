import os
import subprocess
import sys

import main


def test_winner_within_gate():
    line = main.winner()
    assert 1 <= len(line.encode("utf-8")) <= 180
    assert "\n" not in line


def test_winner_hits_brief():
    low = main.winner().lower()
    assert "2 am" in low
    assert "fourth" in low
    assert "group chat" in low  # brief premise the old line missed


def test_winner_avoids_saturated_tropes():
    low = main.winner().lower()
    for trope in ("raccoon", "lasagna", "didn't count", "respawn",
                  "diet", "salad", "calorie", "gym"):
        assert trope not in low


def test_all_candidates_valid():
    for line in main.CANDIDATES:
        assert 1 <= len(line.encode("utf-8")) <= 180, line
        assert line == line.strip()


def test_scoring_is_deterministic():
    scores = [main.score(c) for c in main.CANDIDATES]
    assert scores == [main.score(c) for c in main.CANDIDATES]
    assert main.winner() == max(main.CANDIDATES, key=main.score)


def test_main_writes_output(tmp_path=None):
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        out = os.path.join(d, "entry.txt")
        env = dict(os.environ, ENTRY_OUTPUT=out)
        subprocess.run([sys.executable, "main.py"], check=True,
                       env=env, cwd=os.path.dirname(os.path.abspath(__file__)))
        text = open(out, encoding="utf-8").read()
        assert text == main.winner() + "\n"
