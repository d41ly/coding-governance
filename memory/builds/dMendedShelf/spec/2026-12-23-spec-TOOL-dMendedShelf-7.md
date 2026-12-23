# TOOL-dMendedShelf-7 — the playbook pins fixture spells its kit paths through the derived prefix

**Status:** CLOSED · rev-3 · 2026-12-23 · node d · Tier-2 · base e0f261ed · streams tooling · order 1 · advances TOOL-aCarriedStop-6

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dMendedShelf-7-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dMendedShelf-7-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-dMendedShelf-7-deviation-15.md](../build/2026-12-23-build-TOOL-dMendedShelf-7-deviation-15.md) | deviation | — |
| [2026-12-23-build-TOOL-dMendedShelf-7-deviation-16.md](../build/2026-12-23-build-TOOL-dMendedShelf-7-deviation-16.md) | deviation | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-1-brief.md) | research | TOOL-dMendedShelf-1 TOOL-dMendedShelf-2 TOOL-dMendedShelf-3 TOOL-dMendedShelf-4 TOOL-dMendedShelf-5 TOOL-dMendedShelf-6 TOOL-dMendedShelf-8 TOOL-dMendedShelf-9 TOOL-dMendedShelf-10 TOOL-dMendedShelf-11 |
| [2026-12-23-prompt-TOOL-dMendedShelf-7-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-7-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-7-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-7-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-7-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-7-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-7-4-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-7-4-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-7-fold.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-7-fold.md) | research | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-7-revision.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-7-revision.md) | research | — |
| [2026-12-23-review-TOOL-dMendedShelf-1-closing-diff-round1.md](../reviews/2026-12-23-review-TOOL-dMendedShelf-1-closing-diff-round1.md) | diff-review | TOOL-dMendedShelf-1 TOOL-dMendedShelf-2 TOOL-dMendedShelf-3 TOOL-dMendedShelf-4 TOOL-dMendedShelf-5 TOOL-dMendedShelf-6 TOOL-dMendedShelf-8 TOOL-dMendedShelf-9 TOOL-dMendedShelf-10 TOOL-dMendedShelf-11 |
| [2026-12-24-review-TOOL-dMendedShelf-1-closing-diff-round2.md](../reviews/2026-12-24-review-TOOL-dMendedShelf-1-closing-diff-round2.md) | diff-review | TOOL-dMendedShelf-1 TOOL-dMendedShelf-2 TOOL-dMendedShelf-3 TOOL-dMendedShelf-4 TOOL-dMendedShelf-5 TOOL-dMendedShelf-6 TOOL-dMendedShelf-8 TOOL-dMendedShelf-9 TOOL-dMendedShelf-10 TOOL-dMendedShelf-11 |

<!-- /gen:spec-records -->

## 1. Goal

The playbook render self-test reds two ways on held run 51049694464. Under the `scripts` prefix the
`pins` fixture's instruction-units arms find no gov unit row, because the fixture writes
`tools/alpha/instructions.toml` while the reader looks under the derived prefix. At the default prefix
the suite is killed at its held bound of 180 s, PINNED to that run's log. This unit fixes the
instruction-units arms. It files the bound as one ask for the owner of `tools/run-gates/`, as §8 F1's
answer says, so it advances `TOOL-aCarriedStop-6` and does not close it.

## 2. Scope (IN)

- **S1** — `tools/playbook/pins.py` spells each fixture kit path through
  `tools/playbook/instruction_units.py#derive_kit_prefix`, never as a literal `tools/`. `FX_MANIFEST`
  and the two `kit.toml` writes are the three literals at BASE. Observed by AC1.
- **S2** — The held bound is filed as one ask for the owner of `tools/run-gates/`, in the shape §4
  "The bound ask" gives, and this unit edits no budget row. Observed by AC2 and AC3.

## 3. Non-goals (OUT)

- `tools/playbook/instruction_units.py`'s own fixture rows, which spell `tools/alpha/` the same way
  and red the separate `instruction units selftest` under the `scripts` prefix. That suite is not one
  of this build's.
- `tools/playbook/core.py`'s `corekit` fixture, which reds the `core selftest` under the same prefix.
- `tools/run-gates/selftest-budgets.txt` stays untouched: this unit edits no row of it, and the ask
  S2 files hands the row to the build that owns `tools/run-gates/`.
- Closing `TOOL-aCarriedStop-6`. It stays open after this unit, advanced and not closed, because the
  held bound still kills the suite at the default prefix until the filed ask is answered. The status
  line `advances` it and `closes` no ask.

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

### The bound ask

S2 files one ask through the memory-tree kit's records door, `gov_record.py new ask`
(`tools/memory-tree/gov_record.py#write_new_ask`), with `--build dMendedShelf --family TOOL`, never by
hand. The door writes it to this build's own `BACKLOG.md` and mints its id. The ask is for the owner of
`tools/run-gates/` and carries:

- its text: re-price the `playbook render selftest` row of `tools/run-gates/selftest-budgets.txt` from a
  reading of the suite alone, as that file's header names the remedy, naming run 51049694464 at
  `dcfa9270` and its held log line `held: playbook render selftest KILLED at its 180s bound, exit 124`,
  PINNED to that run's log;
- a `seen` clause holding one locator, `{prefix}/playbook/adopt-playbook.sh`@dcfa9270, with the suite's
  command, the shape `TOOL-aCarriedStop-6` carries. A seen value is one locator and an optional run
  command (`tools/memory-tree/backlog.py#parse_seen`), so a run id or a log line there reads as a
  malformed locator;
- an `accept` clause: the row's bound fits the suite's reading on the held job;
- `--sev HIGH`, its why naming `TOOL-aCarriedStop-6`, which stays open on this ask.

### Files touched (estimate)

- `tools/playbook/pins.py`
- `tools/playbook/render_playbook.py` — `KIT_PLAYBOOK_RENDER_VERSION`, where the kit epoch leg asks a
  bump
- `memory/builds/dMendedShelf/BACKLOG.md` — the bound ask, written through `gov_record.py new ask`
  (`tools/memory-tree/gov_record.py#write_new_ask`), as S2 and "The bound ask" require; AC2 greps it

## 5. Production-readiness checklist

- security — N/A: a fixture's paths; no write path or surface.
- perf / scale — S1 moves no cost; the suite's cost is the filed ask's.
- error / empty / loading states — a prefix the reader cannot derive raises in `derive_kit_prefix`,
  as today.
- observability — the arm labels are unchanged.
- risks — the held job stays red at the default prefix until the filed ask is answered; the summary
  of this unit says so.
- testing — AC1 runs the pins fixture alone under a moved prefix, seen red at BASE. The held suite's
  run is owed, since no `slow suites:` has been typed.
- migration — N/A: no stored shape moves.
- user docs — N/A: no user-facing behaviour moves.

## 6. Acceptance criteria

- **AC1** — When `python pins.py --fixture --plant unit-class` and the same with `--plant new-beside`
  run from a copy of the kit installed under a `scripts/` prefix in a scratch repository, every arm
  prints `ok`.
  At BASE the same run prints `the unit plant found no gov unit row`.
  Red when: any fixture path is still spelled with a literal `tools/`.
  fixture: a scratch repository under `%TEMP%` holding the kit at `scripts/playbook/`.
- **AC2** — When `grep -rn --include=BACKLOG.md 51049694464 memory/builds/dMendedShelf/` runs after
  the pass, it prints one ask row naming `tools/run-gates/selftest-budgets.txt` and the held log line
  `held: playbook render selftest KILLED at its 180s bound, exit 124`.
  At BASE the build holds no such file.
  Red when: no ask row names the run id, or the row names no held log line.
- **AC3** — When `git log --grep=TOOL-dMendedShelf-7 --format=%h e0f261ed..HEAD --
  tools/run-gates/selftest-budgets.txt` runs after the pass, it prints nothing, and the spec's status
  line reads `advances TOOL-aCarriedStop-6` with no `closes`.
  Red when: a commit of this unit edits the budgets file, or the status line closes the ask.

## 7. Gates

`playbook render selftest` · `govkit selftest` · `recall floor` · `recall floor arms` · `policy fixtures` · `kit epoch (shipped bytes move, the version moves)` · `memory hygiene` · `writing practice (records and units)`

New arm: tools/playbook/adopt-playbook.sh · covers AC1 · the BASE pins fixture run at a moved prefix · none

## 8. Open questions

- **F1** — How does the playbook render self-test come to fit its held bound?
  RESOLVED (agent, 2026-12-23, delegated): (b), the main loop's pick in the revision record
  2026-12-23-prompt-TOOL-dMendedShelf-7-revision, by P18: no work outside the build's owned area, and no
  slow suite run without the owner's typed `slow suites:`, which (a) and (c) both need.
  options: (b) · pick: (b) · admitted-by: principle.p18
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
- rev-2 · 2026-12-23 · 2026-12-23-prompt-TOOL-dMendedShelf-7-revision: F1 resolved as (b); §1, §2 and
  §6 fix the instruction-units arms and file the bound ask, §3 leaves the budgets file untouched and
  `TOOL-aCarriedStop-6` advanced, §4 gives the ask's shape, and the status line advances the ask.
- rev-3 · 2026-12-23 · §4 Files touched · §4 The bound ask · §7 · folds
  `2026-12-23-build-TOOL-dMendedShelf-7-deviation-15` and `2026-12-23-build-TOOL-dMendedShelf-7-deviation-16`;
  Files touched gains the build's `BACKLOG.md` the records door writes, the ask's text carries the
  held run and its log line while its seen clause is one locator with the suite's command, and §7
  gains the `recall floor` and `recall floor arms` legs whose `memory/` guard that path trips.

## 10. Reuse audit

No existing seam fits beyond `tools/playbook/instruction_units.py#derive_kit_prefix`, which S1 calls
rather than re-deriving a prefix. No reuse scout record exists for this build, and the recall probe
returned only the held-red ask filings, which is the evidence.

Recall terms used: `held self-test daily job runner fixture default branch init GOV_DEFAULT_BRANCH environment red`
