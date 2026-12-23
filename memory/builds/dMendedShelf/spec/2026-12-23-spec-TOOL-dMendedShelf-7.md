# TOOL-dMendedShelf-7 — the playbook pins fixture spells its kit paths through the derived prefix

**Status:** SPECCED · rev-1 · 2026-12-23 · node d · Tier-2 · base e0f261ed · streams tooling · order 1 · closes TOOL-aCarriedStop-6

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-prompt-TOOL-dMendedShelf-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-1-brief.md) | research | TOOL-dMendedShelf-1 TOOL-dMendedShelf-2 TOOL-dMendedShelf-3 TOOL-dMendedShelf-4 TOOL-dMendedShelf-5 TOOL-dMendedShelf-6 TOOL-dMendedShelf-8 TOOL-dMendedShelf-9 TOOL-dMendedShelf-10 TOOL-dMendedShelf-11 |

<!-- /gen:spec-records -->

## 1. Goal

The playbook render self-test reds two ways on held run 51049694464. Under the `scripts` prefix its
`pins` fixture finds no gov unit row, because the fixture writes `tools/alpha/instructions.toml` while
the reader looks under the derived prefix. At the default prefix the suite is killed at its held
bound of 180 s, PINNED to that run's log. This unit fixes the first, and §8 F1 holds the second for the owner.

## 2. Scope (IN)

- **S1** — `tools/playbook/pins.py` spells each fixture kit path through
  `tools/playbook/instruction_units.py#derive_kit_prefix`, never as a literal `tools/`. `FX_MANIFEST`
  and the two `kit.toml` writes are the three literals at BASE. Observed by AC1.
- **S2** — The held bound is resolved as §8 F1's answer says, and this unit closes its ask only once
  that answer is built. Observed by AC2.

## 3. Non-goals (OUT)

- `tools/playbook/instruction_units.py`'s own fixture rows, which spell `tools/alpha/` the same way
  and red the separate `instruction units selftest` under the `scripts` prefix. That suite is not one
  of this build's.
- `tools/playbook/core.py`'s `corekit` fixture, which reds the `core selftest` under the same prefix.
- Editing `tools/run-gates/selftest-budgets.txt`, unless F1's answer widens this build to it.

### Edges

none

## 4. Design

### The prefix

`read_unit_rows` lists `*instructions.toml` and keeps a path only where `derive_manifest_kind` reads
`<prefix>/<dir>/instructions.toml` (`tools/playbook/instruction_units.py#derive_manifest_kind`). At
the `scripts` prefix, `derive_kit_prefix` returns `scripts`, so the fixture's `tools/alpha/` row is no
kit manifest, `read_units` returns nothing, and `write_unit_plant` raises `the unit plant found no gov
unit row` (`tools/playbook/pins.py@cc2055a1:371`). The literals stand at
`tools/playbook/pins.py@cc2055a1:385`, `:411` and `:565`. S1 builds `FX_MANIFEST` and both `kit.toml`
paths from one module constant derived once.

### The bound

The held job's bound is a row's budget plus `max(floor, fraction × budget)`
(`.github/workflows/remote-ci.yml`, the held-plan step). The row is
`tools/run-gates/selftest-budgets.txt@974dbcd3:110`, a budget PINNED at 60 s calibrated from a worst
reading of 10 s, both PINNED to that row. The suite now runs `render_playbook.py --selftest` with 217 arms,
then the layer plants and the code record's arms, and the held run was killed after the layer plants
passed. Under the `scripts` prefix the same suite ran to its end in 127 s, PINNED to the held log.
Its cost now is not known on this node, since measuring it runs the slow suite.

### Files touched (estimate)

- `tools/playbook/pins.py`
- `tools/playbook/render_playbook.py` — `KIT_PLAYBOOK_RENDER_VERSION`, where the kit epoch leg asks a
  bump

## 5. Production-readiness checklist

- security — N/A: a fixture's paths; no write path or surface.
- perf / scale — S1 moves no cost; the suite's cost is F1's.
- error / empty / loading states — a prefix the reader cannot derive raises in `derive_kit_prefix`,
  as today.
- observability — the arm labels are unchanged.
- risks — F1 left open leaves the ask red on the held job; the summary of this unit says so.
- testing — AC1 runs the pins fixture alone under a moved prefix, seen red at BASE.
- migration — N/A: no stored shape moves.
- user docs — N/A: no user-facing behaviour moves.

## 6. Acceptance criteria

- **AC1** — When `python pins.py --fixture --plant unit-class` and the same with `--plant new-beside`
  run from a copy of the kit installed under a `scripts/` prefix in a scratch repository, every arm
  prints `ok`.
  At BASE the same run prints `the unit plant found no gov unit row`.
  Red when: any fixture path is still spelled with a literal `tools/`.
  fixture: a scratch repository under `%TEMP%` holding the kit at `scripts/playbook/`.
- **AC2** — When §8 F1 reads `RESOLVED`, the unit's acceptance ledger names the answer and the
  observation that the held bound fits, or names the ask still open.
  Red when: the unit closes `TOOL-aCarriedStop-6` while F1 is unresolved.
  permission: measuring the suite's cost runs a slow suite, on the owner's typed `slow suites:` only.

## 7. Gates

`playbook render selftest` · `govkit selftest` · `policy fixtures` · `kit epoch (shipped bytes move, the version moves)` · `memory hygiene` · `writing practice (records and units)`

New arm: tools/playbook/adopt-playbook.sh · covers AC1 · the BASE pins fixture run at a moved prefix · none

## 8. Open questions

- **F1** — How does the playbook render self-test come to fit its held bound?
  - (a) Re-price the suite's row in `tools/run-gates/selftest-budgets.txt` from a reading of the suite
    alone, under the owner's `slow suites:`, as that file's header names the remedy. This widens the
    build's non-goal by one row of a file a sibling build owns.
  - (b) Hand the row to the build that owns `tools/run-gates/`, as an ask naming the held log, and
    leave `TOOL-aCarriedStop-6` open here.
  - (c) Cut the suite's cost inside the playbook kit. Which part to cut needs the same reading (a)
    takes, and no cut is known before it.
  - Recommendation: (a), as one added unit that re-prices this row and `TOOL-dMendedShelf-9`'s, since
    one reading session serves both and it closes both asks inside this build. It needs the owner's
    `slow suites:` and the owner's widening of the non-goal.

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft.

## 10. Reuse audit

No existing seam fits beyond `tools/playbook/instruction_units.py#derive_kit_prefix`, which S1 calls
rather than re-deriving a prefix. No reuse scout record exists for this build, and the recall probe
returned only the held-red ask filings, which is the evidence.

Recall terms used: `held self-test daily job runner fixture default branch init GOV_DEFAULT_BRANCH environment red`
