# Validation results

## Current status

As of 2026-12-05, the library contains **17 skill packages**. Skills are independently selectable; project policy and explicit owner decisions override defaults. Current checks cover structure, portable references, recorded evidence, and executable fixtures, not universal behavioral effectiveness.

**Latest executed checks:** `python3 scripts/check_library.py` and `python3 scripts/replay_evaluations.py` pass. Replay scores saved decisions, checks recorded fingerprints/artifacts, and executes the earlier booking-test, contrast, and review-defect fixtures. Expected assertion failures demonstrate known fixture defects; they are not application passes. These replay commands do not generate agent responses or fresh routing decisions. The old history command forwards to the same full replay; it has no separate verification logic.

**Current-description routing regression:** one fresh evaluator scored **103/105 target decisions** against seventeen frozen descriptions, with **4/4** new pipeline-speedup cases authored separately after freeze. All previous 101 cases and labels are unchanged. Current missed positives: bare issue handoff (beads-workflow target; session-start-and-close selected) and legacy-ID lookup (beads-workflow target; none selected), both accepted potential misses. The feature-verification case (regression-testing target) missed at 94/97 and passed in the two later runs. Previous canonical **99/101**, **94/97**, **91/93** and **89/93** trees remain preserved. Historical fresh scores **12/12**, **16/16**, **28/28** and older **32/35**, revised **35/35**, unchanged **35/35** remain separate. See [canonical evidence](evaluations/routing-regression/README.md).

**Retained paired evidence, reviewed statically:** triage and prose were actual text-generation runs on fictional inputs. Both conditions reached the same triage dispositions and preserved the prose facts; no quality gain was demonstrated. Assisted triage made identity/state accounting more explicit; prose was 51 baseline words versus 53 assisted words. No live review, dismissal, dashboard, network, or device workflow ran in those pairs.

**Open limits:** The three follow-up skills have selection/structural evidence and static scope review, but no behavioral comparison. No repeated statistical trial or blinded numerical quality grading establishes a general advantage. Native host discovery, real tracker/Git recovery, live stakeholder/UI sessions, and owner-device testing remain unverified. The later owner-approved triage override clarification has not received a new paired run. Privacy scans and static checks do not prove absence of every possible secret or name. Historical source, privacy, and execution qualifications remain below.

## History (newest first)

The sections below retain the original results and pass-specific statements. “Current” inside an unchanged historical paragraph refers to that pass, not today's checkout.

### Pipeline speedup (2026-12-05)

Added an owner-requested extraction of a worked procedure from the same day's CI and test-suite speedup in a public source project (two decision records and their implementation, pinned in provenance). No source file is copied; the procedure generalizes the method, and two new read-only scripts are bundled under `scripts/`.

**Executed:** `check_library.py` passes (17 packages); the host skill validator passes. `pytest_phases.py` ran on a real 1,885-test `--durations` report from the source project and reproduced the hand analysis (setup 48.9%, body 47.7%, teardown 3.5%; median setup 50 ms); it exits with a clear message on an empty report. `ci_step_times.py` ran against the source repository's real Actions history in both modes (medians over recent successful runs, with and without a branch filter containing slashes; and a single run attempt with skipped steps shown). Both scripts were compiled; the CI script was made compatible with Python versions before 3.10.

**Security review (manual, full package):** the scripts only read: `pytest_phases.py` parses a local file; `ci_step_times.py` calls `gh api` GET endpoints through an argv list (no shell), URL-encodes the workflow and branch, and writes nothing. No network access other than through the user's authenticated `gh`, no dependency installation, no execution of repository code. The procedure requires owner decisions before skipping, deleting or selecting tests, keeps test-only changes out of production code, and documents cache-trust limits for secret-bearing CI jobs. Limits: static inspection plus the functional runs above; GitHub Actions only for the timing script; no run on another project.

**Follow-up (same day):** the source found that its CI caches, saved only under pull-request refs, never reached a new PR's first run, and that its own speedup numbers had come from re-runs. The procedure now covers cache scope, base-branch warm-up and first-run measurement; provenance is re-pinned to the corrected revision. Only `references/procedure.md` and `PROVENANCE.md` changed; the entry point is byte-identical, so the routing result below still applies.

**Routing selection:** after the seventeen descriptions were frozen, a separate author wrote two positive and two negative cases and a different fresh evaluator scored the complete 105-case set with labels and prior results hidden: **103/105** overall, **4/4** new, and pipeline-speedup selected for none of the 101 earlier cases. The prior 99/101 tree is preserved as a snapshot. See [pipeline-speedup evidence](evaluations/pipeline-speedup/README.md).

### Roadmap board (2026-12-05)

Added an owner-requested extraction of working code: a Beads roadmap page and its sync/serve script, pinned in provenance to the merged source revision. Unlike earlier packages it bundles executable assets (one Python script, one HTML page) under `assets/`.

**Executed:** `check_library.py` passes (16 packages). The host skill validator passes. A standalone copy of the package resolved all of its local links. In a throwaway Git repository with a freshly initialized bd database (prefix `demo`), the copied assets ran with a non-default `--page`: `sync` wrote the snapshot; a `--page` outside the repository was refused; the served page redirected to its own path; move, add-child and close round-tripped through bd; the board and detail APIs returned the expected columns, progress and children. The same code, before generalization, was exercised against the source project's live tracker and in a headless browser (copy, panel, edit, close/reopen, layouts) as recorded in the source pull request; that browser run is not repeated here for the generalized copy.

**Security review (manual, full package):** requested authority is writing two files and optionally a hook step into a target repository, running a localhost-only server, and invoking the bd CLI for the listed write actions when the owner uses the page. The script calls bd with argv lists only (no shell), binds 127.0.0.1, rejects a foreign Host and any POST without a same-origin Origin, requires JSON with a size cap, validates ids against a pattern and existing issues, serves only the page file, and confines `--page` to the repository. The page renders all bead text through `textContent` and attributes; a scan found no `innerHTML`, `insertAdjacentHTML`, `eval`, `new Function` or `document.write`. There is no network access beyond the loopback server, no dependency installation and no delete action. Limits: static inspection plus the functional run above; no fuzzing, no adversarial browser test, no review on hosts other than macOS.

**Follow-up (same day):** the source added the project name to the board header and tab title; the change was ported to both assets and provenance re-pinned. Re-checked in the throwaway repository (snapshot carries `project`, second sync unchanged); `check_library.py` and replay still pass. The entry point and description are unchanged, so the routing result below still applies.

**Routing selection:** after the sixteen descriptions were frozen, a separate author wrote two positive and two negative cases and a different fresh evaluator scored the complete 101-case set with labels and prior results hidden: **99/101** overall, **4/4** new, and roadmap-board selected for none of the 97 earlier cases. The prior 94/97 tree is preserved as a snapshot. See [roadmap-board evidence](evaluations/roadmap-board/README.md).

### Skill security review (2026-10-18)

Added an original owner-requested package review workflow with public primary-reference context, not a session-history extraction. A separate author wrote two positive and two negative cases after the fifteen-description freeze; a different evaluator scored the complete 97-case set, with labels and prior results hidden: 94/97 overall and 4/4 new targets. The three misses remain recorded above. No case, label, or response was edited after scoring.

An independent agent performed static review of fictional packages: a local-only sorter received no blocking findings, an update with a changed script and hidden review manipulation was blocked, and missing remote/helper content remained incomplete. The report inspected all files and update differences without executing candidate code or contacting services. These finite visible fixtures support the specific workflow checks, not a detection-rate claim, a paired comparison, or general security assurance. Manual review of the new library package found no executable scripts/hooks/dependencies; its requested authority is reading scoped candidate content and returning evidence. No installation, global policy, or sandbox enforcement was added. Entry/metadata, standalone references, recorded integrity, and scope checks were performed.

### Spec-review description broadening (2026-10-18)

Owner decision BROADEN changed only spec-review's description line to permit patch review against documented project rules without a supplied spec, preserving exclusions. Before re-freezing, replay failed on current-description drift as intended. The complete 89/93 snapshot was preserved in place; updated descriptions and entry hashes were frozen before a separate fresh evaluator saw only opaque requests and descriptions. The run scored 91/93, including both formerly missed broad spec-review positives. Remaining misses are the bare Beads handoff and feature-verification regression-testing positives stated in Current status. No prompts or labels changed. No repeated trial, new paired task, or quality-gain claim was made. After recording the new output/manifest, replay passes. Historical result sections below remain unchanged.

### Follow-up candidate skills (2026-10-17)

The new-project starter prompt also gained an owner-authorized bootstrap stage pointing to existing Git, Beads, regression, review, triage, and local-test workflows. This was a static prompt edit; no tracker, CI service, runtime, or repository was initialized.

Added `diagnose-first`, `docs-audit`, and `agent-handoff-prompt`; static review checked their approved scope and authority boundaries. These packages use supplied reviewer paraphrases and owner decisions, with no public source extraction or transcript access. Entry/package validators and static scope review ran. Separate-author cases were written after all three descriptions were frozen. The fresh opaque-ID evaluator scored **12/12**, with two positives and two negatives per skill, including handoff negatives for session close and direct patch-versus-spec review. The first evaluator saw descriptive IDs; it was interrupted before any scoring, but had saved a complete **12/12** output. That descriptive-ID result is excluded as invalid blind evidence and retained separately to preserve the evaluation history. The primary opaque-ID output came from a second fresh evaluator, not a conversion of the first output; all twelve rationales differ after ID matching. Only evaluator IDs changed; authored requests, labels, descriptions, and responses were not revised to improve a score. [Retained follow-up evidence](evaluations/follow-up-skills/README.md) records the process and both results. No new behavioral run is claimed.

All three new skills passed the skill validator. Standalone copies resolved 12 package-local references; scratch copies with each new Pattern evidence heading removed failed as expected. All three scripts and privacy scans passed after every local Part C commit. Replay adds integrity and score checks for the retained follow-up evidence; it does not regenerate model responses or repeat the scratch experiments.

### Checker configuration follow-up

**Checker follow-up:** per-skill rules now live in `scripts/skill_checks.json`. Scratch-copy comparisons matched the previous checker on intact inputs and three broken rules. A subsequent scratch test confirmed a misspelled skill key is rejected rather than silently disabling its rules. Those were executable checker tests, not behavioral skill evaluations.

### History-derived skills pass

Base selection: `codex/history-skills` starts at the former PR #1 head `930407d209ab17f19ea2639baed70992b5d3d213`. PR #1 has since merged as merge commit `4d76fc9`, whose second parent is `930407d`. Before the review fix, `origin/main..HEAD` contains exactly the six history-skills commits; no rebase is needed. The review fix adds one documentation commit to that range. This pass adds four packages from the supplied reviewer paraphrases and author-stated prose rules. No session transcript directory or transcript export was searched, read, quoted, or copied. No personal/global settings were changed.

#### Fresh selection, separate from all historical scores

The new pass scored **16/16**, comprising two positive and two negative cases for each of the four new skills. The four entry points/descriptions were finalized and hashed before a separate author received descriptions and wrote the cases. A fresh evaluator received only all eleven descriptions and the shuffled request IDs/text. Expected labels and skill bodies were hidden. No prompts, labels, descriptions, or outcomes were edited after scoring. Target negatives exercise raw patch review/concept explanation, feature implementation/non-repository planning, staging deployment/test-code-only requests, and original writing/code changes.

The earlier 32/35, prompt-edited 35/35, unchanged rerun 35/35, and previous fresh 28/28 remain separate historical results. No new score replaces them. [New evidence](evaluations/history-skills/README.md) contains all authored cases, frozen descriptions, actual decisions, fixtures, and paired outputs.

#### Paired baseline versus skill

| New skill | Baseline | Assisted | Supported conclusion |
| --- | --- | --- | --- |
| review-findings-triage | Complete four-finding table, valid defect identified, same proposed dismissals, upstream draft, reviewer-quality assessment, gate unverified | Same decisions and unresolved state; more explicit run-local/fingerprint, approval, and application columns; two narrower upstream drafts | No improved finding classification or completed resolution demonstrated. The clearest difference is identity/state accounting and report detail. |
| prose-edit | Preserved the supplied facts and removed the unwanted wording in 51 words | Preserved the same facts and removed unwanted wording in 53 words | Both matched the requested editing direction. The skill did not produce a shorter result or demonstrate a quality gain. |

These were two actual agent sessions, each doing two fictional tasks with inherited settings and no overrides. Triage was static reasoning and command planning only. No review run, dismissal mutation, dashboard generation, upstream filing, Git action, external service, account seed, LAN server, or owner-device test was executed. Prose editing generated text; it did not commit or change a real site. The replay checks artifact integrity, all four finding labels, explicit unverified gate wording, preserved prose facts, word counts, and no em dashes. These checks do not grade every reasoning claim or prove native host routing.

One assisted triage report introduced two fictional personal labels. Only those labels were replaced with role placeholders in the retained copy; raw and retained digests and the redaction reason are preserved. No behavioral result was changed. There is no randomized repetition, independent quality score, or causal proof that the skill alone caused the report differences.

#### Source, privacy, and execution checks

Eligible public source metadata and MIT declarations were verified before file retrieval/use. The public review-tool docs supplied fingerprint/dismissal and dashboard semantics. Public project session/run instructions supplied orientation, handoff, readiness, and branch-preservation procedures. Two other public source candidates had no verified license declaration and were not extracted in this pass. The prose skill uses no public source; its rules are author-stated and its three examples were written for the package.

The literal request for no hostnames or people's names anywhere in tracked files conflicts with required pinned public URLs, MIT attribution, and pre-existing fictional fixture labels. This pass retains required public references and notices, checks introduced text for operational endpoints/addresses, credentials and session-like identifiers, and manually reviews personal/source identifiers. New fictional personal labels in one response were removed as described above. It does not claim that a regex proves the absence of every possible personal name or that pre-existing evidence was scrubbed.

All four packages passed the skill validator. All eleven packages pass the library checker, including explicit new-skill exclusions, Pattern evidence sections, synced contracts, and an enforced no-em-dash check over the complete prose package. Complete standalone package copies were checked for internal reference resolution. The scripted replay verifies the preserved earlier evidence and new frozen descriptions/artifacts; only the earlier executable booking/contrast/review fixtures execute code.

Both required scripts are run from an isolated archive of each exact local commit, so later uncommitted files cannot make an earlier commit appear valid. Feature commits replay the existing evidence; new history-derived evidence and its replay checks arrive in the fifth, test-focused commit. Full per-commit outputs are retained outside the checkout for the reviewer handoff. No push, PR creation, remote-history mutation, or source-repository edit is part of this pass.
### Editorial follow-up to the seven-skill pass

Stale display titles were corrected, change-history/rationale text moved from runtime instructions into provenance, and the cosmetic-findings rule was named directly. Descriptions, selection requests, expected answers, and behavioral rules were not changed or re-evaluated. The evaluation-time entry hashes remain in final-descriptions.json; [editorial update fingerprints](evaluations/editorial-updates.json) document the two current entry-point changes. Replay verifies both the unchanged descriptions and the explicit old/current fingerprints rather than replacing the original freeze. The heading checker was observed failing on the four stale headings before they were corrected, then passing afterward.

### Seven-skill finalized rerun (before the editorial follow-up)

Executed 2026-10-17. Seven skills have structural checks, selection evaluations, and retained paired-task evidence. This report separates historical scores, current reruns, and fresh cases; no result was improved by changing a request after seeing its outcome.

#### Seven-skill selection history and finalized rerun scores

| Dataset/run | Result | What changed before this run |
| --- | --- | --- |
| Historical v1 | 32/35 target decisions | Original descriptions and requests |
| Historical v2 | 35/35 | PRD description broadened to support immediate drafting; two issue positives revised to explicitly establish Beads context |
| Current existing set | 35/35 | Approved identifier renames and finalized descriptions; the exact 35 v2 request strings and IDs were reused unchanged |
| Fresh set | 28/28 (14 positive, 14 negative) | A separate author received only finalized descriptions, then wrote two positive and two negative cases for each of all seven skills |

The historical v1→v2 improvement was partly due to two fixture edits, not solely a better description. Both old and revised versions remain in [results](evaluations/results/). The raw pre-rename JSON digests are in [history.json](evaluations/history.json). Names/paths in historical artifacts were normalized as explained in the rename notes; historical request arrays were checked against the raw outside-checkout copies and remain identical.

Before fresh cases were written, final entry hashes/descriptions were saved in [final-descriptions.json](evaluations/final-descriptions.json). The fresh author did not see previous cases/results or skill bodies. Another evaluator received only descriptions and request IDs/text, with labels hidden, and evaluated the existing and fresh sets. [Fresh authored cases](evaluations/fresh-cases.json) and all actual routing outputs/answers are retained. No fresh prompt, expected label, description, or response was edited after scoring. Replay verifies the preserved evaluation fingerprints, documented editorial changes, and unchanged existing requests.

Scoring checks selection/omission of the intended target; another skill may legitimately match a target-negative request. These are model selection exercises, not native host discovery tests. Evaluator settings were inherited without model/reasoning overrides.

#### Seven-skill paired rerun: outcome versus presentation

Two fresh, isolated evaluator sessions repeated the exact previous raw tasks for spec-review and regression-testing. Baseline had only the raw fixtures; assisted had the corresponding final skill package. They could not read each other's outputs or previous runs. No network, installs, Git/tracker mutations, or edits to application fixtures were permitted.

| Skill | Baseline | Skill-assisted | Did the result change? |
| --- | --- | --- | --- |
| [spec-review](evaluations/results/current-pair/with-skill/spec-review/output.md) | Static diagnosis of unauthorized cancellation; suggested restoring ordering and adding a regression | Same defect; diagnosis-only handoff without unsolicited fixes; added `verify_review.py`, whose assertion reproduced the state mutation (exit 1) | **Defect conclusion unchanged.** Response scope changed, not merely headings: unsolicited repair directions were withheld. Runnable evidence also differed, but one run cannot attribute that choice causally to the new default. |
| [regression-testing](evaluations/results/current-pair/with-skill/regression-testing/output.md) | 2 methods/30 subcases, 6 adjacency failures | 3 methods, 2 adjacency subtest failures, explicit boundary triplet and justified N/A entries for HTTP/state/external-oracle checks | **Defect conclusion unchanged.** Coverage organization and reporting changed; no stronger defect detection or quality gain demonstrated. |

Both versions left implementation unchanged and caught the known half-open-range bug. Test-method/subcase counts are not quality rankings. The added endpoint-contract and missing-external-oracle defaults are not exercised on a real API or scientific oracle by this pure-function task; their provenance and plausibility do not substitute for a behavioral proof of those paths.

[Current baseline outputs](evaluations/results/current-pair/baseline/) and [current assisted outputs](evaluations/results/current-pair/with-skill/) include exact reports, generated tests, and logs. Intentional exit-1 assertion failures prove these fixture defects were exposed; they do not mean an application passed verification.

#### Historical checks actually executed (seven-skill pass, merged)

- `python3 scripts/check_library.py`: seven packages, local links, metadata, contract copies, entry length for the new portable format, obsolete identifiers, and personal-path hygiene. Run before **each** of the five local commits.
- `python3 scripts/replay_evaluations.py`: scored all four retained routing sets, checked frozen entries and unchanged requests, reran historical/current saved test suites, replayed contrast calculations and the current review reproduction. Recorded assertion failures are intentional; collection/environment errors are rejected.
- Skill creator `quick_validate.py`: all seven final entry points passed frontmatter/name/scaffold validation.
- Historical independent package-copy check: seven complete standalone folders and their 28 package-local links resolved without the rest of the library. Current packages still use internal references and are checked again after this revision.
- Contract synchronization exercised on an isolated copy: clean check, intentional drift failure, synchronization, and repaired check passed.
- Privacy scan against excluded identifiers kept outside the checkout, plus tracked-text path checks: no excluded source identifiers or absolute personal paths introduced. No private inventory was restored.
- `git diff --check`: passed.

#### Seven-skill documentation verification and source-backed defaults

The [official Codex skill URL](https://learn.chatgpt.com/docs/build-skills) was opened successfully and returned **Build skills** content on 2026-10-17; it is retained because it was verified. Claude Code install/invoke documentation was checked in the prior pass. No native host install/discovery session was executed.

New opinionated rules are mapped to immutable source files/sections in [spec-review provenance](skills/spec-review/PROVENANCE.md) and [regression-testing provenance](skills/regression-testing/PROVENANCE.md). A source does not prescribe a report-wide numerical style quota or mandatory verbatim quotations, so neither is claimed as sourced. The spec review rule is **no unsupported cosmetic findings**, explicitly identified as a scope adaptation. Beads command/wrapper rules are mapped in [its provenance](skills/beads-workflow/PROVENANCE.md).

#### Historical limits and replay (seven-skill pass, merged)

No native Claude Code/Codex discovery, real Beads mutation, real Git recovery, live stakeholder interview, UI integration/accessibility session, or repeated statistical trial ran. Source repositories and remote history were untouched. That five-commit pass has since merged in PR #1. These limits describe that historical pass.

Run the two scripts above to replay deterministic evidence without calling a model. See [evaluation instructions](evaluations/README.md) for regenerating agent runs and keeping author/evaluator roles separate.

### Earlier seven-task paired run

The historical paired run remains under [baseline](evaluations/results/baseline/) and [with-skill](evaluations/results/with-skill/). Each evaluator handled seven tasks in one session. Requirements/design produced usable drafts in both conditions; technical design followed FastAPI/Postgres author defaults with the skill versus Django without. Git and Beads plans respected policy in both conditions. Review found the same authorization defect in both. Historical regression tests ran 6 methods/42 assertion-subtest failures without and 12 tests/3 failures with the skill. Main demonstrated value was default alignment and repeatable structure, not better defect detection.
