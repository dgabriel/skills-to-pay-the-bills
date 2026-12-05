# Provenance: Roadmap Board

## Sources

- [scripts/roadmap.py](https://github.com/dgabriel/MysteryMixClub/blob/fbae3307f5a2cf42dd5e2748e1ab9a225edf4165/scripts/roadmap.py) — `fbae3307f5a2cf42dd5e2748e1ab9a225edf4165`.
- [roadmap/roadmap.html](https://github.com/dgabriel/MysteryMixClub/blob/fbae3307f5a2cf42dd5e2748e1ab9a225edf4165/roadmap/roadmap.html) — `fbae3307f5a2cf42dd5e2748e1ab9a225edf4165`.
- [roadmap/README.md](https://github.com/dgabriel/MysteryMixClub/blob/fbae3307f5a2cf42dd5e2748e1ab9a225edf4165/roadmap/README.md) and [docs/adr/0040-roadmap-board-is-a-view-over-bd-labels.md](https://github.com/dgabriel/MysteryMixClub/blob/fbae3307f5a2cf42dd5e2748e1ab9a225edf4165/docs/adr/0040-roadmap-board-is-a-view-over-bd-labels.md) — same revision (usage table, decision and tradeoffs).

Retrieved 2026-12-05 from a public, MIT-licensed repository owned by the library author. The first extraction pinned `28fcaa0`; the pin moved to the later revision when the source added the project name to the board header, a change ported here as-is. The tool was built for that project on the same day at the owner's request and merged before extraction; this is an owner-requested extraction of working code, not a session-history pattern.

## Adaptation

Both assets are copied from the pinned revision with these changes only:

- The page's embedded snapshot is reset to an empty `{}` template; the source's real board data (issue ids, titles, description openings) is not carried into the library.
- Project issue and decision-record references are removed from file comments; the script's hook note points to this skill's procedure instead of a specific hook manager.
- `roadmap.py` gains a `--page` option (repo-relative, must stay inside the repo) and serves the page at its own path instead of a fixed `/roadmap/roadmap.html`, so targets can place the board elsewhere.

The procedure generalizes the source README and decision record: hook wiring for lint-staged, the pre-commit framework or a plain hook instead of one fixed manager; seeding only with owner approval; testing only on issues the agent owns. Project names, issue data, paths outside the target repo and personal details are excluded.

The bundled [MIT notice](LICENSE) retains copyright (c) 2026 Dawn Gabriel.

## Concrete rule mapping

Label-as-column, children as progress, snapshot determinism (`as_of` from board items, not wall-clock), localhost binding with Host/Origin checks, argv-only bd calls and the omitted delete action come from the pinned script and decision record. Plain dev-tool styling follows the owner's explicit redesign request recorded in the decision record's consequences. Hook-manager neutrality, the no-`bd init` precondition and the owner-approved seeding rule are library adaptations following this repository's maintenance rules.
