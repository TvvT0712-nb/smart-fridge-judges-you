"""Gate + premise anchor tests."""
import os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))

def run_entry():
    with tempfile.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, "entry.txt")
        env = dict(os.environ, ENTRY_OUTPUT=out)
        subprocess.run([sys.executable, "-P", "-s", os.path.join(HERE, "main.py")],
                       check=True, env=env, timeout=30)
        return open(out, encoding="utf-8").read().strip()

def test_gate():
    line = run_entry()
    assert 1 <= len(line) <= 180 and line.strip()

def test_premise_anchors():
    low = run_entry().lower()
    assert "2 am" in low
    assert "fourth" in low or "four times" in low
    assert "lasagna" in low

def test_deterministic():
    assert run_entry() == run_entry()
