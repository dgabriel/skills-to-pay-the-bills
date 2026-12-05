# Pipeline-speedup: canonical rerun process

On 2026-12-05 the coordinator preserved the entire prior 99/101 canonical tree in snapshots/2026-12-05-before-pipeline-speedup, including all three earlier snapshots. One deliberate difference: that snapshot's README de-links its single cross-folder link (same words, path shown as text), because the relative link cannot resolve one directory deeper; the snapshot's own manifest hash for its README therefore reflects the earlier text. Every other snapshot file is byte-for-byte. The new skill was finalized and all seventeen descriptions/entry hashes frozen before a separate author read only that freeze and wrote two positive and two negative cases. All prior 101 cases and labels remain unchanged. Four new source occurrences bring the canonical suite to 105 target cases and 173 retained occurrences.

The coordinator consolidated the new cases into the canonical input. A separate fresh evaluator with no inherited conversation was instructed to read only routing-input.json and overwrite routing-output.json, without reading existing output, labels, cases, skill bodies, snapshots, work orders, repository context, or prior results. It reported reading only that input and writing all 105 answers through a throwaway script outside the repository holding its hand-written decisions, with no network, other agents, or scoring. This is tool-call sequence and evaluator self-report, not an access-control audit.

After completion the coordinator scored **103/105 target decisions**. The four new skill-selection cases scored **4/4**. No cases, labels, descriptions, or evaluator responses were edited after scoring, and no repeated trial was run.

Current missed positives:
- “Prepare an issue handoff for another session.” Target beads-workflow; selected session-start-and-close.
- “Resolve legacy issue OLD-42 to its native tracker ID.” Target beads-workflow; selected none.

Both are the Beads originals the owner accepted earlier as potential misses. The feature-verification case (regression-testing target) passed, as in the previous run. This is selection evidence, not quality improvement or native host discovery. Historical outputs, invalid evidence, and prior snapshots remain unchanged.
