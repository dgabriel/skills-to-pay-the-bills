---
name: pipeline-speedup
description: Measure and shorten a project's CI and local test pipeline without testing less, by finding the job and steps that set the wall time, profiling the suite by phase, and applying the lowest-risk fix first (reuse expensive per-test setup, parallelize with isolated resources, cache dependencies), with pass counts and coverage proven unchanged. Not for fixing failing or flaky tests, skipping or deleting tests to save time, or application performance work.
---

# Pipeline Speedup

**Inputs:** The repository, its CI configuration and recent run history, the local test command and hooks, and any owner rules about what must always run.
**Output:** Before/after timings per job and step, changes to test fixtures and CI, unchanged pass count and coverage, and a recorded decision with the numbers.
**Try:** “Use pipeline-speedup to find out why CI takes four minutes and cut it without dropping tests.” (use the skill name in your host's invocation syntax).

Honor the task scope and target-project policy; preserve unrelated work. Use the [procedure](references/procedure.md) for the measurement method, fix patterns and evidence rules, its read-only [scripts](scripts/), and the [shared contract](references/execution-contract.md) for authorization.

1. Find what sets the wall time: per-step timings across recent successful runs. Parallel jobs finish at the slowest one; only its steps matter until it stops being slowest.
2. Profile before choosing: one serial run split into setup, body and teardown, then time each setup piece in isolation. Run one suite at a time when tests share a database.
3. Fix in order of risk: reuse expensive per-test objects, then parallelize with one isolated resource per worker, then cache dependencies by exact lockfile, then trim fixed waits. Keep owner-mandated jobs running; never skip, delete or select away tests without an explicit owner decision.
4. Prove quality held: same pass count, identical coverage serial versus parallel, several parallel runs. Treat differences within run-to-run spread as noise and keep the simpler setting.
5. Record the decision with measured numbers and rejected options in the target's decision format.

Report before/after per job and step, checks actually run, sample counts, and what remains. Commit, push or merge only when authorized. See [provenance](PROVENANCE.md).
