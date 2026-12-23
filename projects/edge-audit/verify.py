"""Edge Audit release checks: tests, reproducible CLI, independent tied-null oracle."""
import itertools
import math
import os
import subprocess
import sys
from collections import Counter
from fractions import Fraction
from pathlib import Path

from audit import evaluate

HERE = Path(__file__).resolve().parent


def main():
    subprocess.run([sys.executable, "-B", "-m", "unittest", "-v"],
                   cwd=HERE, check=True)
    expected = (HERE / "expected.json").read_bytes()
    for seed in ("0", "1"):
        actual = subprocess.check_output([sys.executable, "-B", "audit.py"],
                                         cwd=HERE, env={**os.environ, "PYTHONHASHSEED": seed})
        if actual != expected:
            raise SystemExit(f"HOLD: CLI output differs from expected.json (hash seed {seed})")
    print("PASS: exact reference output under two hash seeds", flush=True)

    # Independent null: assign two positives uniformly among 20 candidates,
    # with the four highest scores tied. For k positives in the high-score
    # group the tied-group AP is (k/2)(k/4) + ((2-k)/2)(2/20).
    universe = set(range(20))
    scores = {edge: int(edge < 4) for edge in universe}
    observed_counts = Counter()
    for pair in itertools.combinations(sorted(universe), 2):
        k = sum(edge < 4 for edge in pair)
        oracle = Fraction(k*k, 8) + Fraction(2-k, 20)
        observed = evaluate(universe, set(pair), scores)["retrieved_ap"]
        if not math.isclose(observed, float(oracle), rel_tol=0, abs_tol=1e-12):
            raise SystemExit(f"HOLD: tied-null AP mismatch on {pair}")
        observed_counts[oracle] += 1
    expected_counts = {Fraction(1, 10): 120, Fraction(7, 40): 64, Fraction(1, 2): 6}
    if observed_counts != expected_counts:
        raise SystemExit("HOLD: tied-null distribution mismatch")
    mean = sum(ap * n for ap, n in observed_counts.items()) / sum(observed_counts.values())
    print(f"PASS: 190 tied-null assignments; mean AP={float(mean):.10f}")


if __name__ == "__main__":
    main()
