---
name: roadmap-board
description: Install or adapt a Now/Next/Later roadmap board in a repository that already uses Beads (bd), as one checked-in HTML page plus a localhost server that writes drags, edits and closes back to bd labels. Not for adopting a tracker, a status kanban of tickets, or a hosted or shared team roadmap.
---

# Roadmap Board

**Inputs:** A repository with a working bd database, Python 3, the target's hook and commit policy, and where the board should live.
**Output:** `roadmap.html` and `roadmap.py` installed from this skill's [assets](assets/), a snapshot synced from bd, an optional pre-commit sync, and a verified local URL.
**Try:** “Use roadmap-board to add a visual roadmap over our Beads issues.” (use the skill name in your host's invocation syntax).

Honor the task scope and target-project policy; preserve unrelated work. Use the [procedure](references/procedure.md) for install, hook and adaptation details and the [shared contract](references/execution-contract.md) for authorization boundaries.

1. Confirm bd already works in the target (`bd where`, `bd list --json`). Never initialize, migrate or replace a tracker to make the board fit.
2. Copy the two assets into the target, one directory below the repo root for the script. Change only documented settings (page path, port, columns). Keep bd as the only store: a card's column is its `roadmap:<column>` label.
3. Run `sync` twice and confirm the second run reports no change. Wire the pre-commit sync through the target's existing hook manager, never by overwriting a hook.
4. Start `serve`, check the page and that a foreign Host is refused, then round-trip one move on an issue you own and revert it. Do not create, close or relabel real issues to test.
5. Warn that a committed snapshot publishes card titles and description openings; keep sensitive work off the board in a public repository.

Report the installed paths, hook status, local URL, checks actually run, and anything left for the owner. Commit or push only when authorized. See [provenance](PROVENANCE.md) for the source revision and adaptations.
