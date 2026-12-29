# DEPL-dShippedRelease-75 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-75
**Caused-by:** DEPL-dShippedRelease-75

The builder pass of 2026-12-29, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Each case ran alone, from
`codex_targets.py`, `kit_walk.py` and `offer.py`, over a scratch gov and scratch targets under the host temp dir. No harness setting of
this machine was read or written, and the program behind `codex` was a stand-in.

**Evidences:** DEPL-dShippedRelease-75
- AC1 — `python codex_targets.py --fixture --case trust-changed` — the row holds `kind`, `id`, `path`, `argv` and `state`, with `hooks` beside
  them. `python tools/run-gates/check-receipt.py <target>` was run over that target too: it printed `order open:` with the row's file, no
  `MALFORMED`, and `ok`. The case calls the same grader in its own process.
- AC2 — `python tools/govkit/govkit.py check --target <target>` — it exits 0 there. With the order's file deleted it exits 1 and names it:
  `the receipt records order` with that path, `and it is not on disk`.
- AC3 — `python kit_walk.py --fixture --plant attend-retrust` — the canary behind the row's `argv` fires once and the row reads `applied`. A
  second move of the hook opens it again. A row with another `argv` is named, whole message read, and nothing is run.

An offer, which is the fourth item of the scope: `--case trust-offer` now runs `update --write --offer` in the isolation an offer has. It
writes the same row and the same file, the grader reads it open, and the target's own merge, planted to leave a file, did not run.

A row of an older release holds `command` and neither `argv` nor `state`. The grader counts it open, `check` reads its `path` alone, `attend`
runs `codex` for it and records it, and a second move of its hooks puts the new row in its place. Each is as it was before this unit.

Each check was seen to miss on a break of its own: a row with no `path`, one with no `argv`, an order nobody wrote, any `argv` taken as
gov's own, and an owner's run that finds no row. The row with no `path` is the failing case the spec names, and it reds five checks.

The repair of DEPL-dShippedRelease-17: `docs_leg.py#read_docs_state`, called as a function, answered two `UNROWED` findings, both for
`tools/memory-tree/migrate_backlog.py` on `help/upgrade-steps.md`. With its usage row and the page's anchor it answers none. The program's
own `migrate_backlog.py#read_args` takes both commands of the page as they are spelled.

Owed at the close: `govkit selftest` with the case `trust-changed` seen red there, `kit walk selftest` with `attend-retrust`, `offer selftest`,
`docs`, the other legs the spec lists, and `python tools/roles/check_roles.py`.
