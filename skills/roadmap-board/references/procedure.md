# Roadmap board procedure

## What it is

A planning view over Beads, not a second tracker. A bd issue is on the board
when it carries a `roadmap:now`, `roadmap:next` or `roadmap:later` label; the
label is its column. A card's progress is its child issues (bd `parent`).
Themes and bets belong on the board; tickets hang under them as children.

Two files, both in [assets](../assets/):

| Asset | Installed as (default) | Role |
| --- | --- | --- |
| `roadmap.html` | `roadmap/roadmap.html` | Self-contained page. Holds a JSON snapshot between `ROADMAP-DATA` markers, so it opens read-only from disk and its diff shows which cards moved. Plain system styling, OS light/dark, no dependencies. |
| `roadmap.py` | `scripts/roadmap.py` | Python 3 standard library only. `sync` rewrites the snapshot from bd. `serve` serves the page on 127.0.0.1 and applies page actions to bd through the bd CLI. |

## Preconditions

- bd already initialized and working in the target. Check `bd where` and
  `bd list --all -n 1 --json`; the JSON must carry `labels` and `parent`
  (verified with bd 1.1.0). If bd is missing or uninitialized, stop and report;
  do not run `bd init`.
- Python 3 on the machine that edits the roadmap. The page itself needs nothing.
- Read the target's commit, hook and decision-record policy before changing
  them. Installing the files does not authorize a commit.

## Install

1. Copy `roadmap.py` to a directory **one level below the repo root**
   (`scripts/`, `tools/`); it locates the root as its parent's parent and runs
   bd there.
2. Copy `roadmap.html` to `roadmap/roadmap.html`, or anywhere in the repo and
   pass `--page <repo-relative path>` to every command (it must stay inside the
   repo).
3. `python3 scripts/roadmap.py sync`, then again: the second run must print
   `(unchanged)`. The snapshot's `as_of` is the newest change among board
   cards and their children, never wall-clock time, so unrelated bd activity
   does not dirty the file.
4. Seed with the owner, not by guesswork: either they drag open epics/features
   in from the page's "Not on the roadmap" list, or you add labels they
   approved (`bd label add <id> roadmap:next`).

## Pre-commit sync (optional)

Goal: whenever the page is staged, refresh its snapshot from bd and re-stage
it. `--if-bd` exits 0 where bd is absent (CI, other clones), so the hook never
blocks a commit there. Use the target's existing hook manager:

- **lint-staged:** `"roadmap/roadmap.html": () => "python3 scripts/roadmap.py sync --if-bd"`.
  Use the function form so the staged filename is not appended as an argument;
  lint-staged re-stages the rewritten file itself.
- **pre-commit framework or plain hook:** run
  `git diff --cached --name-only | grep -qx roadmap/roadmap.html && python3 scripts/roadmap.py sync --if-bd && git add roadmap/roadmap.html`.

If bd installed its own hook wrappers, add the step inside the managed file's
user section or chain it; never overwrite or reorder existing hook content.

## Using the board

`python3 scripts/roadmap.py serve --open` (default port 4455, `--port` to
change). Every action is a bd CLI call:

| On the page | bd effect |
| --- | --- |
| Drag between columns, or the column menu | swap the `roadmap:*` label |
| Drag from "Not on the roadmap" | add a `roadmap:*` label |
| remove | drop the label; the issue stays |
| Priority menu | `bd update --priority` |
| + new | `bd create --type=epic` already labeled |
| edit | `bd update --title/--description`, only changed fields, from the full text |
| close (reason required) | `bd close --reason`; open children stay open; card moves to Shipped |
| reopen (in Shipped) | `bd reopen` |
| Add child | `bd update --parent`, only if the issue has no parent yet |
| Click an id | copy the full id |
| info, or a title in a list | read-only detail panel: description, design, acceptance, notes, parent, children |

There is deliberately no delete: `bd delete` cannot be undone. The "Not on the
roadmap" list (open epics and features) is served live and never written to
the file.

## Adapting

- Port, page path: flags above. Label prefix and columns: `LABEL_PREFIX` and
  `COLUMNS` in `roadmap.py`, plus `COLUMNS`/`NAMES` in the page script; change
  both together.
- Ordering within a column is priority, then title. bd has no rank field;
  do not invent one in labels.
- Keep the styling plain. It is a developer tool, and the target's product
  design system usually adds weight without helping.
- If the target records architecture decisions, note the decision (roadmap as
  a view over bd labels, snapshot in git) in its own format.

## Safety and privacy

- The server binds 127.0.0.1, rejects a foreign `Host` (DNS rebinding) and any
  POST without a same-origin `Origin`, requires JSON, caps body size, validates
  ids against a pattern and existing issues, and calls bd with argv lists (no
  shell). It only serves the page itself; no other files.
- Writes are limited to the table above. Nothing touches bd's storage directly.
- The committed snapshot contains card ids, titles, status, child titles and
  the first ~280 characters of each card's description. In a public repository
  that is publication: say so, and keep security-sensitive work off the board.

## Verification checklist

Report which of these actually ran:

1. `sync` twice; second prints `(unchanged)`.
2. `serve`; `curl` the page (200), the board API with `Host: evil.example:<port>`
   (403), and a POST without `Origin` (403).
3. Round-trip a move on an issue the agent created or owns, confirm the label
   in `bd label list`, then revert it. Do not mutate the owner's real issues to
   test; a throwaway issue is acceptable only if the owner allows it, and you
   remove it afterwards.
4. Open the page in a browser (live and from disk); check for console errors
   and that the read-only banner appears from disk.

## Handoff

Installed paths, page location flag if non-default, hook status (wired, where,
or not wired), the local URL, checks run, privacy note for public repos, and
any pending commit for the owner to authorize.
