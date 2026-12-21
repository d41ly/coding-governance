# TOOL-dWellOiledMachine-1015 — one suite that dies on its own scratch folder, and one table that claims other builds' asks

**Status:** CLOSED · rev-2 · 2026-12-20 · node a · Tier-2 · base e93009b37a0ceae2cfc4e544f17671f551d5b2a8 · streams tooling · order 106 · advances TOOL-dWellOiledMachine-62
**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-06-build-TOOL-dWellOiledMachine-1015-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-1015-acceptance-ledger.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-1015-deviation-1651.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-1015-deviation-1651.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-1015-seen-red.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-1015-seen-red.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-1015-widen-100.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-1015-widen-100.md) | widen | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-1015-widen-99.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-1015-widen-99.md) | widen | — |
| [2026-12-21-build-TOOL-dWellOiledMachine-1015-widen-109.md](../build/2026-12-21-build-TOOL-dWellOiledMachine-1015-widen-109.md) | widen | — |
| [2026-12-20-prompt-TOOL-dWellOiledMachine-1015-1-prompt-writer.md](../prompts/2026-12-20-prompt-TOOL-dWellOiledMachine-1015-1-prompt-writer.md) | log | — |
| [2026-12-20-prompt-TOOL-dWellOiledMachine-1015-2-spec-writer.md](../prompts/2026-12-20-prompt-TOOL-dWellOiledMachine-1015-2-spec-writer.md) | log | — |
| [2026-12-20-prompt-TOOL-dWellOiledMachine-1015-adopt-brief.md](../prompts/2026-12-20-prompt-TOOL-dWellOiledMachine-1015-adopt-brief.md) | journal | — |
| [2026-12-20-prompt-TOOL-dWellOiledMachine-1015-table-brief.md](../prompts/2026-12-20-prompt-TOOL-dWellOiledMachine-1015-table-brief.md) | journal | — |

<!-- /gen:spec-records -->

## 1. Goal

The non-suite legs ran again over the run branch at `60c8b7807`, every unit built. Two faults of this
build's own are left, and no converged unit's fix pass may take them. This unit repairs both at their sites.

## 2. Scope (IN)

- **S1** — In `_selftest` of `tools/settings-merge.py`, case 14 makes its folder as `root / "q"` and not
  `root / "k"`. One string on the line that sets `sf14` changes, and nothing else. Observed by AC1.
- **S2** — In spec TOOL-dWellOiledMachine-997, the table of thirteen asks under §4 "M2: V10 sees a released
  hold" puts the column `Its DEFERRED row` first and the column `Ask` second. `until` stays third. The
  header and the thirteen rows swap their first two cells, and no word changes. That spec is CLOSED, so the
  edit is this unit's: its status, its rev and its revision log stay as they are. The spec writer makes
  this edit, not the builder, since the write guard gives the spec class to the role `gov-spec-writer`
  alone. Observed by AC2 and AC3.

## 3. Non-goals (OUT)

- No `claims` value on the `spec` record kind. Spec TOOL-dUnclaimedCitation-1 rules it out, and the
  corpus-ids selftest holds an arm against it.
- No change to what a leg counts as a finding, and no other edit to spec 997.
- No work on the `leak shapes` red, which wedged shells on this node cause, or on a leg that waits for the
  owner's opt-in.

### Edges

- **consumes-from** external — the second sweep's printed reds, taken by the main loop on 2026-12-20

## 4. Design

| item | leg and its command | cause | fix |
|---|---|---|---|
| S1 | settings-merge selftest · `python3 tools/settings-merge.py --selftest` | cases 14 and 13b both make the folder `k` under one scratch root, so the second `mkdir` raises `FileExistsError` and the suite prints no verdict | case 14 takes `q`, which no other case uses |
| S2 | memory hygiene, check 13 · `bash tools/memory-tree/check-memory-hygiene.sh` | an id in a table row's first cell is read as a claim by the folder that holds the file, so thirteen ids read as claimed by two builds | the ask moves to the second cell, where it is a citation |

S1: unit 10 wrote case 14, TOOL-aRepatriatedFork-36 wrote case 13b on main, and a merge of main brought
them together. The main loop made this one change in a throwaway clone on 2026-12-20, and the suite printed
`settings-merge selftest: PASS`.

S2: the reader is `tools/memory-tree/id_grammar.py#anchor_at`. Over spec 997 at the base it finds thirteen
ids of other builds. With the two cells swapped in memory it finds none (both PINNED 2026-12-20).

### Inventory

No identifier is minted. `q` is a folder name inside the suite's scratch root.

### Files touched (estimate)

- S1: `tools/settings-merge.py`
- S2: `memory/builds/dWellOiledMachine/spec/2026-12-19-spec-TOOL-dWellOiledMachine-997.md`

### Alternatives rejected

- `exist_ok=True` on the second `mkdir`. Two cases would then share one folder and each other's files.

## 5. Production-readiness checklist

- security — N/A — no write path or check changes.
- perf / scale — N/A — no work is added.
- error / empty / loading states — S1 ends a traceback that hid the suite's verdict.
- observability — both legs print their own verdict again.
- risks — none beyond a wrong cell swap, which AC3 observes.
- testing — the criteria in §6. Both legs exist, so §7 declares no new arm.
- migration — N/A — no data or installed file changes shape.
- user docs — N/A — no user-facing behaviour changes.

## 6. Acceptance criteria

- **AC1** — When `grep -cF 'root / "q" / "settings.json"' tools/settings-merge.py` runs, it prints `1`, and
  `grep -cF 'root / "k" / "settings.json"' tools/settings-merge.py` prints `0`.
  Red when: case 14 still makes `k`. At the base the two print `0` and `1`.
- **AC2** — When a probe calls `anchor_at` of `tools/memory-tree/id_grammar.py` on each line of spec 997, no
  id it returns carries a slug other than `dWellOiledMachine`.
  Red when: a row still opens with its ask. At the base the probe returns thirteen such ids.
- **AC3** — When a probe compares spec 997 from `## 1. Goal` down with the same file's text at
  commit `e93009b37`, read by `git show`, exactly 14 lines differ, and each holds the same cells as its base line with the first two swapped.
  Red when: a cell's text moved to another row, or any other line changed.
  figure: 14 is PINNED 2026-12-20, the header and thirteen rows.

## 7. Gates

`settings-merge selftest` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `govkit selftest` · `recall floor` · `recall floor arms`

What these gates do not check: no leg refuses a scratch folder two cases share until the suite runs and dies on it.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-20 · initial draft, by the brief 2026-12-20-prompt-TOOL-dWellOiledMachine-1015-adopt-brief.
- rev-2 · 2026-12-20 · S2 · the spec writer makes the edit, by the brief 2026-12-20-prompt-TOOL-dWellOiledMachine-1015-table-brief.

## 10. Reuse audit

No existing seam fits, because nothing is built: one string and one column order change in place. The build's
reuse scout is `memory/builds/dWellOiledMachine/build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-a.md`.
Spec 1013 is the precedent for clearing a leg's red at its site.

Recall terms used: `python tools/memory-recall/query.py "two cases of one suite make the same scratch folder, and a spec table whose first cell claims another build's ask id" --terms "settings-merge selftest FileExistsError scratch fixture anchor claim check-13 corpus_ids own-slug BACKLOG table first-cell collision"`

That query was still running, with nothing printed, when this spec was finished, so no recall hit is cited here.
