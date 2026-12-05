#!/usr/bin/env python3
"""Split a pytest run's time into setup, test body and teardown.

Read-only: it parses a saved report. Produce one with a single serial run:

  pytest -p no:cacheprovider --durations=0 --durations-min=0 > durations.txt
  python3 pytest_phases.py durations.txt [--top 8]

A large setup share points at per-test fixtures (app construction, database
connections, file or network setup) that can often be reused; a large body
share spread evenly across tests points at parallelism instead; a few slow
tests dominating points at those tests.
"""

import argparse
import re
import statistics
from collections import Counter

LINE = re.compile(r"^\s*([\d.]+)s\s+(setup|call|teardown)\s+(\S+)")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("report", help="saved output of pytest --durations=0 --durations-min=0")
    ap.add_argument("--top", type=int, default=8)
    a = ap.parse_args()

    phase, per_file, per_test = Counter(), Counter(), Counter()
    setups = []
    with open(a.report, encoding="utf-8") as fh:
        for line in fh:
            m = LINE.match(line)
            if not m:
                continue
            t, ph, nodeid = float(m[1]), m[2], m[3]
            phase[ph] += t
            per_file[nodeid.split("::")[0]] += t
            per_test[nodeid] += t
            if ph == "setup":
                setups.append(t)
    total = sum(phase.values())
    if not total:
        raise SystemExit("no duration lines found; run pytest with --durations=0 --durations-min=0")

    print(f"{len(per_test)} tests, {total:.1f}s summed")
    for name in ("setup", "call", "teardown"):
        label = "body" if name == "call" else name
        print(f"  {label:8} {phase[name]:7.1f}s  {100 * phase[name] / total:5.1f}%")
    setups.sort()
    print(f"setup per test: median {statistics.median(setups) * 1000:.0f}ms,"
          f" p90 {setups[int(len(setups) * 0.9)] * 1000:.0f}ms,"
          f" largest {setups[-1]:.2f}s (often the one-off session setup)")
    times = sorted(per_test.values(), reverse=True)
    top_decile = sum(times[: max(1, len(times) // 10)])
    print(f"slowest 10% of tests: {100 * top_decile / total:.0f}% of time;"
          f" tests >= 0.5s: {sum(t >= 0.5 for t in times)} ({sum(t for t in times if t >= 0.5):.0f}s)")
    print("slowest files:")
    for name, t in per_file.most_common(a.top):
        print(f"  {t:6.1f}s  {name}")
    print("slowest tests:")
    for name, t in per_test.most_common(a.top):
        print(f"  {t:6.2f}s  {name}")


if __name__ == "__main__":
    main()
