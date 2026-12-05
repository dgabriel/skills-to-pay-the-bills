# Pipeline speedup: routing evidence and limits

The skill was finalized and all seventeen descriptions and entry hashes were frozen in `final-descriptions.json` before a separate author saw only that file and wrote two positive and two negative selection requests (`fresh-cases.json`). A separate fresh evaluator then saw only the seventeen descriptions and the 105 opaque canonical requests, with labels, skill bodies, work orders and prior outputs hidden. New cases scored **4/4**; the full canonical set scored **103/105**. pipeline-speedup was not selected for any of the 101 earlier cases; its two near-miss negatives went to diagnose-first (flaky CI tests) and to no skill (a slow application endpoint). Settings were inherited without overrides. No request, label or response was changed after scoring.

`routing-input.json` and `routing-answers.json` are this source set in the canonical shape; the canonical suite retains byte-for-byte copies under its `sources/`.

Functional checks of the package's scripts are recorded in [validation.md](../../validation.md). This is selection evidence only: not a behavioral comparison, a quality grade, or native host discovery.
