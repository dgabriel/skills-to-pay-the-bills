# Roadmap-board: canonical rerun process

On 2026-12-05 the coordinator preserved the entire prior 94/97 canonical tree in snapshots/2026-12-05-before-roadmap-board, including both earlier snapshots. The new skill was finalized and all sixteen descriptions/entry hashes frozen before a separate author read only that freeze and wrote two positive and two negative cases. All prior 97 cases and labels remain unchanged. Four new source occurrences bring the canonical suite to 101 target cases and 169 retained occurrences.

The coordinator consolidated the new cases into the canonical input. A separate fresh evaluator with no inherited conversation was instructed to read only routing-input.json and overwrite routing-output.json, without reading existing output, labels, cases, skill bodies, snapshots, work orders, repository context, or prior results. It reported reading only that input and writing all 101 answers through a throwaway script holding its hand-written decisions, with no network, other agents, or scoring. This is tool-call sequence and evaluator self-report, not an access-control audit.

After completion the coordinator scored **99/101 target decisions**. The four new skill-selection cases scored **4/4**. No cases, labels, descriptions, or evaluator responses were edited after scoring, and no repeated trial was run.

Current missed positives:
- “Prepare an issue handoff for another session.” Target beads-workflow; selected session-start-and-close.
- “Resolve legacy issue OLD-42 to its native tracker ID.” Target beads-workflow; selected none.

Both are the Beads originals the owner accepted earlier as potential misses. The previously unaccepted regression-testing miss (“Verify this feature and report exact failures without fixing app code.”) passed in this run; one run does not establish that the boundary is fixed. This is selection evidence, not quality improvement or native host discovery. Historical outputs, invalid evidence, and prior snapshots remain unchanged.
