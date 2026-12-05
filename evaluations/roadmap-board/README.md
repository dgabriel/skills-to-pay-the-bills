# Roadmap board: routing evidence and limits

The skill was finalized and all sixteen descriptions and entry hashes were frozen in `final-descriptions.json` before a separate author saw only that file and wrote two positive and two negative selection requests (`fresh-cases.json`). The freeze file was later re-serialized with literal curly apostrophes to match earlier freezes; the parsed descriptions the author saw are identical. A separate fresh evaluator then saw only the sixteen descriptions and the 101 opaque canonical requests, with labels, skill bodies, work orders and prior outputs hidden. New cases scored **4/4**; the full canonical set scored **99/101**. roadmap-board was not selected for any of the 97 earlier cases. Settings were inherited without overrides. No request, label or response was changed after scoring.

`routing-input.json` and `routing-answers.json` are this source set in the canonical shape; the canonical suite retains byte-for-byte copies under its `sources/`.

Functional and security checks of the package are recorded in [validation.md](../../validation.md), not here. This is selection evidence only: not a behavioral comparison, a quality grade, or native host discovery.
