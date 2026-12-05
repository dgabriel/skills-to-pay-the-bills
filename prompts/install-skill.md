# Install one skill at a time

Each block below is a complete copy-paste prompt for installing a single skill
into the project where your agent is running. No editing is required; each
block names the skill and states its dependencies. To install for yourself
instead of one project, replace "this project" with "my personal skills
directory" in the first sentence.

Each prompt keeps the library's install rule: the agent reads the complete
skill folder and states the authority it will exercise **before** copying
anything, and stops on unexpected requests for network, credentials, or
deletion.

## Dependencies at a glance

| Skill | Needs beyond the Markdown folder |
| --- | --- |
| agent-handoff-prompt | None |
| beads-workflow | `bd` (Beads) already in use by the project |
| design-system-workshop | None |
| diagnose-first | None — runs the reported behavior with the project's existing setup |
| docs-audit | None — uses the project's existing commands |
| git-workflow | `git` |
| local-test-handoff | Project's existing local runtime/dev server; a device on the same network for verification |
| product-requirements-interview | None |
| prose-edit | None |
| regression-testing | Project's existing test runner |
| review-findings-triage | An existing review findings report |
| roadmap-board | `bd` with a working Beads database, Python 3 (serve script), a browser |
| session-start-and-close | `git`; `bd` only if the project already uses Beads |
| skill-security-review | None |
| spec-review | None — read-only |
| technical-design-interview | None |

## agent-handoff-prompt

```text
Install the agent-handoff-prompt skill from
https://github.com/dgabriel/skills-to-pay-the-bills into this project.
Detect my agent host (Codex, Claude Code, or Pi) and use the project
install location from the library README. Read the complete skill folder,
including references/ and PROVENANCE.md, and in one or two sentences tell
me what authority it will exercise; stop and tell me instead of copying if
it requests network access, credentials, deletion, or history-rewriting
beyond its shared execution contract. Check for an existing copy and ask
before replacing it. Copy the complete folder (SKILL.md, references/,
PROVENANCE.md, LICENSE, and any assets/) and nothing else. Do not commit,
push, or change application code as part of this install.
Dependencies: none — Markdown-only workflow.
```

## beads-workflow

```text
Install the beads-workflow skill from
https://github.com/dgabriel/skills-to-pay-the-bills into this project.
Detect my agent host (Codex, Claude Code, or Pi) and use the project
install location from the library README. Read the complete skill folder,
including references/ and PROVENANCE.md, and in one or two sentences tell
me what authority it will exercise; stop and tell me instead of copying if
it requests network access, credentials, deletion, or history-rewriting
beyond its shared execution contract. Check for an existing copy and ask
before replacing it. Copy the complete folder (SKILL.md, references/,
PROVENANCE.md, LICENSE, and any assets/) and nothing else. Do not commit,
push, or change application code as part of this install.
Dependencies: the `bd` CLI and a project already using Beads. If this
project does not use Beads, tell me instead of initializing a tracker.
```

## design-system-workshop

```text
Install the design-system-workshop skill from
https://github.com/dgabriel/skills-to-pay-the-bills into this project.
Detect my agent host (Codex, Claude Code, or Pi) and use the project
install location from the library README. Read the complete skill folder,
including references/ and PROVENANCE.md, and in one or two sentences tell
me what authority it will exercise; stop and tell me instead of copying if
it requests network access, credentials, deletion, or history-rewriting
beyond its shared execution contract. Check for an existing copy and ask
before replacing it. Copy the complete folder (SKILL.md, references/,
PROVENANCE.md, LICENSE, and any assets/) and nothing else. Do not commit,
push, or change application code as part of this install.
Dependencies: none — Markdown-only workflow.
```

## diagnose-first

```text
Install the diagnose-first skill from
https://github.com/dgabriel/skills-to-pay-the-bills into this project.
Detect my agent host (Codex, Claude Code, or Pi) and use the project
install location from the library README. Read the complete skill folder,
including references/ and PROVENANCE.md, and in one or two sentences tell
me what authority it will exercise; stop and tell me instead of copying if
it requests network access, credentials, deletion, or history-rewriting
beyond its shared execution contract. Check for an existing copy and ask
before replacing it. Copy the complete folder (SKILL.md, references/,
PROVENANCE.md, LICENSE, and any assets/) and nothing else. Do not commit,
push, or change application code as part of this install.
Dependencies: none — it reproduces reported behavior with this project's
existing setup.
```

## docs-audit

```text
Install the docs-audit skill from
https://github.com/dgabriel/skills-to-pay-the-bills into this project.
Detect my agent host (Codex, Claude Code, or Pi) and use the project
install location from the library README. Read the complete skill folder,
including references/ and PROVENANCE.md, and in one or two sentences tell
me what authority it will exercise; stop and tell me instead of copying if
it requests network access, credentials, deletion, or history-rewriting
beyond its shared execution contract. Check for an existing copy and ask
before replacing it. Copy the complete folder (SKILL.md, references/,
PROVENANCE.md, LICENSE, and any assets/) and nothing else. Do not commit,
push, or change application code as part of this install.
Dependencies: none — it verifies documentation against behavior using this
project's existing commands.
```

## git-workflow

```text
Install the git-workflow skill from
https://github.com/dgabriel/skills-to-pay-the-bills into this project.
Detect my agent host (Codex, Claude Code, or Pi) and use the project
install location from the library README. Read the complete skill folder,
including references/ and PROVENANCE.md, and in one or two sentences tell
me what authority it will exercise; stop and tell me instead of copying if
it requests network access, credentials, deletion, or history-rewriting
beyond its shared execution contract. Check for an existing copy and ask
before replacing it. Copy the complete folder (SKILL.md, references/,
PROVENANCE.md, LICENSE, and any assets/) and nothing else. Do not commit,
push, or change application code as part of this install.
Dependencies: `git`.
```

## local-test-handoff

```text
Install the local-test-handoff skill from
https://github.com/dgabriel/skills-to-pay-the-bills into this project.
Detect my agent host (Codex, Claude Code, or Pi) and use the project
install location from the library README. Read the complete skill folder,
including references/ and PROVENANCE.md, and in one or two sentences tell
me what authority it will exercise; stop and tell me instead of copying if
it requests network access, credentials, deletion, or history-rewriting
beyond its shared execution contract. Check for an existing copy and ask
before replacing it. Copy the complete folder (SKILL.md, references/,
PROVENANCE.md, LICENSE, and any assets/) and nothing else. Do not commit,
push, or change application code as part of this install.
Dependencies: this project's existing local runtime and dev-server
commands (Docker only if the project already uses it), plus a device on
the same network when verification runs.
```

## product-requirements-interview

```text
Install the product-requirements-interview skill from
https://github.com/dgabriel/skills-to-pay-the-bills into this project.
Detect my agent host (Codex, Claude Code, or Pi) and use the project
install location from the library README. Read the complete skill folder,
including references/ and PROVENANCE.md, and in one or two sentences tell
me what authority it will exercise; stop and tell me instead of copying if
it requests network access, credentials, deletion, or history-rewriting
beyond its shared execution contract. Check for an existing copy and ask
before replacing it. Copy the complete folder (SKILL.md, references/,
PROVENANCE.md, LICENSE, and any assets/) and nothing else. Do not commit,
push, or change application code as part of this install.
Dependencies: none — Markdown-only workflow.
```

## prose-edit

```text
Install the prose-edit skill from
https://github.com/dgabriel/skills-to-pay-the-bills into this project.
Detect my agent host (Codex, Claude Code, or Pi) and use the project
install location from the library README. Read the complete skill folder,
including references/ and PROVENANCE.md, and in one or two sentences tell
me what authority it will exercise; stop and tell me instead of copying if
it requests network access, credentials, deletion, or history-rewriting
beyond its shared execution contract. Check for an existing copy and ask
before replacing it. Copy the complete folder (SKILL.md, references/,
PROVENANCE.md, LICENSE, and any assets/) and nothing else. Do not commit,
push, or change application code as part of this install.
Dependencies: none — Markdown-only workflow.
```

## regression-testing

```text
Install the regression-testing skill from
https://github.com/dgabriel/skills-to-pay-the-bills into this project.
Detect my agent host (Codex, Claude Code, or Pi) and use the project
install location from the library README. Read the complete skill folder,
including references/ and PROVENANCE.md, and in one or two sentences tell
me what authority it will exercise; stop and tell me instead of copying if
it requests network access, credentials, deletion, or history-rewriting
beyond its shared execution contract. Check for an existing copy and ask
before replacing it. Copy the complete folder (SKILL.md, references/,
PROVENANCE.md, LICENSE, and any assets/) and nothing else. Do not commit,
push, or change application code as part of this install.
Dependencies: this project's existing test runner and test commands.
```

## review-findings-triage

```text
Install the review-findings-triage skill from
https://github.com/dgabriel/skills-to-pay-the-bills into this project.
Detect my agent host (Codex, Claude Code, or Pi) and use the project
install location from the library README. Read the complete skill folder,
including references/ and PROVENANCE.md, and in one or two sentences tell
me what authority it will exercise; stop and tell me instead of copying if
it requests network access, credentials, deletion, or history-rewriting
beyond its shared execution contract. Check for an existing copy and ask
before replacing it. Copy the complete folder (SKILL.md, references/,
PROVENANCE.md, LICENSE, and any assets/) and nothing else. Do not commit,
push, or change application code as part of this install.
Dependencies: an existing review findings report to triage when the skill
is used; nothing to install the skill itself.
```

## roadmap-board

```text
Install the roadmap-board skill from
https://github.com/dgabriel/skills-to-pay-the-bills into this project.
Detect my agent host (Codex, Claude Code, or Pi) and use the project
install location from the library README. Read the complete skill folder,
including references/ and PROVENANCE.md, and in one or two sentences tell
me what authority it will exercise; stop and tell me instead of copying if
it requests network access, credentials, deletion, or history-rewriting
beyond its shared execution contract. Check for an existing copy and ask
before replacing it. Copy the complete folder (SKILL.md, references/,
PROVENANCE.md, LICENSE, and any assets/) and nothing else. Do not commit,
push, or change application code as part of this install.
Dependencies: `bd` with a working Beads database in the target repository,
Python 3 for the sync/serve script, and a browser for the board. If this
project does not use Beads, tell me instead of initializing a tracker.
```

## session-start-and-close

```text
Install the session-start-and-close skill from
https://github.com/dgabriel/skills-to-pay-the-bills into this project.
Detect my agent host (Codex, Claude Code, or Pi) and use the project
install location from the library README. Read the complete skill folder,
including references/ and PROVENANCE.md, and in one or two sentences tell
me what authority it will exercise; stop and tell me instead of copying if
it requests network access, credentials, deletion, or history-rewriting
beyond its shared execution contract. Check for an existing copy and ask
before replacing it. Copy the complete folder (SKILL.md, references/,
PROVENANCE.md, LICENSE, and any assets/) and nothing else. Do not commit,
push, or change application code as part of this install.
Dependencies: `git`; it reads `bd` state only if this project already uses
Beads.
```

## skill-security-review

```text
Install the skill-security-review skill from
https://github.com/dgabriel/skills-to-pay-the-bills into this project.
Detect my agent host (Codex, Claude Code, or Pi) and use the project
install location from the library README. Read the complete skill folder,
including references/ and PROVENANCE.md, and in one or two sentences tell
me what authority it will exercise; stop and tell me instead of copying if
it requests network access, credentials, deletion, or history-rewriting
beyond its shared execution contract. Check for an existing copy and ask
before replacing it. Copy the complete folder (SKILL.md, references/,
PROVENANCE.md, LICENSE, and any assets/) and nothing else. Do not commit,
push, or change application code as part of this install.
Dependencies: none — Markdown-only workflow.
```

## spec-review

```text
Install the spec-review skill from
https://github.com/dgabriel/skills-to-pay-the-bills into this project.
Detect my agent host (Codex, Claude Code, or Pi) and use the project
install location from the library README. Read the complete skill folder,
including references/ and PROVENANCE.md, and in one or two sentences tell
me what authority it will exercise; stop and tell me instead of copying if
it requests network access, credentials, deletion, or history-rewriting
beyond its shared execution contract. Check for an existing copy and ask
before replacing it. Copy the complete folder (SKILL.md, references/,
PROVENANCE.md, LICENSE, and any assets/) and nothing else. Do not commit,
push, or change application code as part of this install.
Dependencies: none — read-only review against the change and any spec.
```

## technical-design-interview

```text
Install the technical-design-interview skill from
https://github.com/dgabriel/skills-to-pay-the-bills into this project.
Detect my agent host (Codex, Claude Code, or Pi) and use the project
install location from the library README. Read the complete skill folder,
including references/ and PROVENANCE.md, and in one or two sentences tell
me what authority it will exercise; stop and tell me instead of copying if
it requests network access, credentials, deletion, or history-rewriting
beyond its shared execution contract. Check for an existing copy and ask
before replacing it. Copy the complete folder (SKILL.md, references/,
PROVENANCE.md, LICENSE, and any assets/) and nothing else. Do not commit,
push, or change application code as part of this install.
Dependencies: none — Markdown-only workflow.
```
