# Pipeline speedup procedure

The goal is a faster feedback loop with the same tests and the same coverage.
Speed bought by running less is out of scope unless the owner explicitly
decides it, in writing, per suite.

## 1. Find what sets the wall time

Jobs in one workflow usually run in parallel, so the pipeline's wall time is
the slowest job. Shortening any other job changes nothing until it becomes the
slowest.

- GitHub Actions: `python3 scripts/ci_step_times.py OWNER/REPO --workflow ci.yml --runs 10`
  prints the median wall time, each job's median and range, and each step's
  median. Read-only; needs an authenticated `gh`. Other CI systems: use their
  API or run logs for the same table (job, step, median, range).
- Also time the local gate developers wait on (pre-commit/pre-push hooks,
  `make check`). It is often the more frequent cost.
- Read owner rules first: jobs that must always run, required checks, runner
  size or cost limits. Path-based job skipping is a policy change, not a
  speedup, and can leave required checks unreported.

## 2. Profile the slow step by phase

Do one **serial** run with per-test timings before deciding anything.

- pytest: `pytest -p no:cacheprovider --durations=0 --durations-min=0 > durations.txt`,
  then `python3 scripts/pytest_phases.py durations.txt`. It reports setup /
  body / teardown shares, setup per test, the slow tail and the slowest
  files and tests. Other runners: use their JSON reporter (`vitest --reporter=json`,
  `jest --json`, JUnit XML) for the same split.
- Read the shares:
  - **Setup is a large share** (it can be half) → per-test fixtures rebuild
    something expensive. Time each piece in isolation in a small script: app
    or container construction, database engine and connection, settings,
    event loop. Measure; do not assume which one dominates.
  - **Body spread evenly** → parallelism.
  - **A few tests dominate** → look at those tests (real sleeps, network,
    large fixtures) before touching infrastructure.
- If tests share one database or other global resource, never run two suites at
  once while measuring: they can deadlock or skew each other.

## 3. Fix in order of risk

Measure after each change; keep each one only if it moves the number.

1. **Reuse expensive per-test objects.** Example: a web app built per test
   (route and dependency analysis can cost tens of milliseconds) can be pooled
   when tests only vary it through dependency overrides: hand each test an app
   nothing else holds, clear overrides on checkout and at teardown, return it
   to the pool. Verify first that no test adds routes, middleware or app state;
   keep an environment switch that restores a fresh object per call. Leave
   production construction untouched.
2. **Parallelize with isolated resources.** Use the runner's parallel mode
   (pytest-xdist `-n auto`, Jest/Vitest workers). Give each worker its own copy
   of anything shared and mutable: a database per worker (`<name>_gw0`, ...,
   created on first use from a maintenance database), temp dirs, ports. Point
   import-time globals (a module-level engine read from an environment
   variable) at the worker's resource *before* the application is imported.
   Keep a plain serial run working exactly as before.
3. **Cache dependencies in CI by exact inputs.** `node_modules` (or the package
   manager's store) keyed by the lockfile hash and runtime major version, with
   install skipped on a hit; a Python virtualenv keyed by exact interpreter
   version and the dependency file. If dependencies are ranges without a
   lockfile, add a time component (ISO week) so the cache cannot pin stale
   resolutions indefinitely. Share one key across jobs that install the same
   tree.
   **Check where caches are saved.** CI caches are scoped to the ref that saved
   them. On GitHub Actions a run restores only from its own ref, its base
   branch or the default branch, never from another pull request. If CI runs
   only on pull requests, every cache lives under `refs/pull/N/merge` and each
   new PR's first run misses. Save the same keys on the branches PRs read from:
   a small warm-up workflow on push to the integration and default branches
   (installing nothing on a hit), plus a scheduled run on the default branch if
   a key rolls over time.
4. **Trim fixed waits.** Service health checks polling every 10 s can add up to
   one interval after the service is ready; poll every 1-2 s with a matching
   retry ceiling.
5. **Only with an owner decision:** impact-based test selection, larger
   runners, or splitting jobs. Each changes cost or guarantees.

Things that commonly do not help, measured before assuming: sharing a database
engine object across event loops (the cost is usually the connection
handshake, not the engine), and more parallel workers than CPUs on I/O-heavy
suites (often within noise).

## 4. Prove quality held

- Same pass count before and after; no tests added, removed, skipped or marked
  to make it faster.
- Coverage identical between a serial and a parallel run on the same machine
  (combine worker data, e.g. pytest-cov does this under xdist). Compare like
  with like: local and CI coverage can differ for environment reasons both
  before and after.
- Several parallel runs (three or more) to surface order-dependent tests; fix
  such a test rather than going back to serial.
- CI timing varies run to run, sometimes by a third. Take at least three
  samples per configuration, report ranges, and keep the simpler configuration
  when ranges overlap.
- **Measure what a developer actually gets.** Re-running the same commit
  restores that run's own caches and can overstate a caching change. Confirm
  the caches exist on the base branch (list them with their refs), then record
  the **first** run of a brand-new PR, with its restore logs, before claiming a
  gain. Report cache-miss cost separately.

## 5. Safety

- **Cache trust:** a job that holds secrets and restores a cache runs code that
  an earlier run wrote. On GitHub Actions, cache writes are scoped to the ref
  that made them and restores read the PR's scope then its base branch, so
  content-hash keys prevent one branch planting a tree for another. Note this
  reasoning in the decision record; for untrusted contributors, avoid restoring
  caches in secret-bearing jobs.
- Pin any new CI action to a full commit SHA if the repository does.
- Test-only changes stay in test code (fixtures, conftest); production
  construction is not modified to make tests faster.

## 6. Record and hand off

Write the decision in the target's format (ADR or equivalent) at decision
time: the profile, each option weighed with its measurement, what was rejected
and why, before/after tables with sample counts, and when to revisit. Update
any documented rule the change affects (for example "one test run at a time"
still applying across worker databases).

Handoff: before/after per job and step, local gate before/after, pass count and
coverage comparison, sample counts and ranges, remaining time and next
candidates, and any pending commit, merge or owner decision.
