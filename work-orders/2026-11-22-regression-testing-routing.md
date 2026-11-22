Status: open

# Regression-testing routing fix: claim feature verification

The owner approved this on 2026-11-22 after a skills freshness review. All source repositories are still at their pinned revisions, and both checker scripts pass. The one unaccepted signal left in the canonical routing suite is a regression-testing positive that routes to spec-review:

> “Verify this feature and report exact failures without fixing app code.” (target regression-testing; selected spec-review)

Cause: spec-review's description advertises “read-only acceptance reviews” and “reporting … deviations without fixes by default”. The request's “without fixing app code” matches that wording. The regression-testing description never says *verify* or *feature*, and it never says failures are reported without fixing the application. Its own `SKILL.md` output line (“application fixes only if separately requested”) and its `agents/openai.yaml` default prompt already cover this case, so the gap is only in the description.

This is one part. Branch `codex/regression-testing-routing` from the branch that carries this order. Hand back for review before any PR.

Shared rules: follow AGENTS.md. Don't push, open a PR, or touch remote history unless the owner says so. Push back in writing on anything you disagree with.

## The change

Edit only the `description:` line of [skills/regression-testing/SKILL.md](../skills/regression-testing/SKILL.md). Suggested text, which you may adjust for a genuine reason (state it):

```
description: Write and execute regression tests to verify a changed feature, behavior, bug, endpoint, or threshold, using specification-derived expectations and reporting exact failures without fixing app code by default. Not prose edits, general testing theory, or a read-only review without test execution.
```

Keep the existing exclusion “a read-only review without test execution” verbatim. It is what keeps the retained negative “Review the checkout patch … Do not edit anything or execute tests.” routed to spec-review. Do not edit spec-review's description in this order. If you think the fix cannot work without changing it, stop and say so instead.

Update the regression-testing rows in [catalog.md](../catalog.md) and the root [README.md](../README.md) table only if they now contradict the description. If they still agree, leave them alone.

## Canonical re-run (required; a description change makes replay fail until this is done)

Follow the re-run policy in [evaluations/routing-regression/README.md](../evaluations/routing-regression/README.md), as Part A of [2026-10-17-content-audit-follow-ups.md](2026-10-17-content-audit-follow-ups.md) did:

1. Preserve the current 94/97 tree in place as `evaluations/routing-regression/snapshots/2026-11-22-before-regression-testing-description/`, with its README, manifest, descriptions, inputs, answers, output, process note, sources, and earlier nested snapshots intact.
2. Freeze all fifteen descriptions and entry hashes in `descriptions.json`, and regenerate `routing-input.json` from that freeze.
3. A fresh evaluator with no inherited conversation reads only `routing-input.json` and writes all 97 answers. Labels, cases, skill bodies, prior outputs, snapshots, and work orders stay hidden. No new cases are needed. If you add any, a separate author writes them after the freeze.
4. Score the run, then record the output, the process note (role separation, allowed inputs, self-report limits), and the manifest. Update the canonical README and the current-status text in [validation.md](../validation.md) with the new score and every remaining miss.

Report the score as it comes out. Watch these in particular: the target positive above, the other four regression-testing positives, both regression-testing negatives that point to spec-review behavior (“Review code read-only without running tests.” and the checkout-patch review), and all spec-review positives. If the fix moves a different case into a miss, report it. Do not adjust any case, label, or description after scoring to recover it.

## Do not do

- No edits to case prompts, expected labels, historical routing sets, prior snapshots, or the retained invalid descriptive-ID run.
- No changes to any other skill's `SKILL.md`. No regression-testing procedure, provenance, or `openai.yaml` changes.
- No repeated-trial or quality-grading program. One fresh evaluator is the accepted evidence level.
- Leave the two accepted Beads tripwires alone.

## Acceptance criteria

- [ ] `python3 scripts/check_library.py` and `python3 scripts/replay_evaluations.py` pass after recording the run. Paste the output.
- [ ] The prior 94/97 snapshot is preserved byte-for-byte. Show how you checked it.
- [ ] The new score and full miss list appear in the canonical README, the process note, and validation.md current status, and all three agree.
- [ ] Privacy grep over tracked files is clean: no private or local-only repository names, absolute personal paths, session identifiers, or credentials. Paste the command and output.
- [ ] `git status -sb` is clean and nothing is pushed.

Commit subject: `feat: route feature verification to regression-testing and rerun canonical routing`. If that subject already exists, use `feat: rerun canonical routing after regression-testing description fix`.

## Hand back

The final description text and why if it differs from the suggestion, the new score with every miss and its selected skills, the checklist with evidence, `git log --oneline main..HEAD`, and anything you disagree with. Mark this order `done (commit "<subject>")` in its own status line as part of your commit.
