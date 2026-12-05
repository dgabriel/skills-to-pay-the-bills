# Provenance: Pipeline Speedup

## Sources

- [docs/adr/0041-reuse-test-apps-and-run-backend-tests-in-parallel.md](https://github.com/dgabriel/MysteryMixClub/blob/cf1110bee485a478f78b33aff3d30b8207bc6c16/docs/adr/0041-reuse-test-apps-and-run-backend-tests-in-parallel.md) — `cf1110bee485a478f78b33aff3d30b8207bc6c16` (profile, app pool, per-worker databases, rejected options).
- [docs/adr/0042-cache-ci-dependencies-and-poll-postgres-health-faster.md](https://github.com/dgabriel/MysteryMixClub/blob/cf1110bee485a478f78b33aff3d30b8207bc6c16/docs/adr/0042-cache-ci-dependencies-and-poll-postgres-health-faster.md) — same revision (dependency caches, health polling, inconclusive worker tuning, cache trust).
- [backend/tests/conftest.py](https://github.com/dgabriel/MysteryMixClub/blob/cf1110bee485a478f78b33aff3d30b8207bc6c16/backend/tests/conftest.py), [backend/tests/_test_db.py](https://github.com/dgabriel/MysteryMixClub/blob/cf1110bee485a478f78b33aff3d30b8207bc6c16/backend/tests/_test_db.py) and [.github/workflows/ci.yml](https://github.com/dgabriel/MysteryMixClub/blob/cf1110bee485a478f78b33aff3d30b8207bc6c16/.github/workflows/ci.yml) — same revision (the implemented patterns).

Retrieved 2026-12-05 from a public, MIT-licensed repository owned by the library author. The work was done in that project the same day at the owner's request, explicitly so it could become a reusable skill, and merged before extraction. This is an owner-requested extraction of a worked procedure, not a session-history pattern.

## Adaptation

No source file is copied. The procedure generalizes the two decision records into a method (find the critical path, profile by phase, fix in order of risk, prove quality, record), with the project's specific patterns kept as examples rather than instructions. The two scripts are new, written for this package from the ad-hoc measurement commands used in that work: `ci_step_times.py` (GitHub Actions per-step medians or a single run attempt, read-only through `gh api`) and `pytest_phases.py` (setup / body / teardown split of a saved `--durations` report). Project names, issue ids, database names and machine paths are excluded; numbers appear only as illustrations of typical shares.

The bundled [MIT notice](LICENSE) retains copyright (c) 2026 Dawn Gabriel.

## Concrete rule mapping

"Measure before choosing", the setup-share diagnosis, timing setup pieces in isolation, the app-pool conditions, per-worker databases with import-time environment pointing, and "no gain from a shared engine" come from ADR 0041. Lockfile-keyed caches, the weekly roll for range-pinned dependencies, health-poll trimming, overlapping-range worker results kept at the simpler setting, and the cache-trust reasoning come from ADR 0042. "Jobs the owner requires keep running" and "no test selection without an owner decision" come from that project's standing rule against path-based CI job skipping, recorded in both records. The non-pytest runner notes are library adaptations.
