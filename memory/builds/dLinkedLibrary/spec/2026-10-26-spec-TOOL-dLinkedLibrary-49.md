# TOOL-dLinkedLibrary-49 — `--observe` records `refused` only on the leg's failing status, bounded, and every other outcome as `unobservable`

**Status:** CLOSED · rev-3 · 2026-12-05 · node d · Tier-2 · base 5fede642 · streams tooling · order 6 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-49-deviation-491.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-49-deviation-491.md) | deviation | — |
| [2026-12-05-build-TOOL-dLinkedLibrary-49-acceptance-ledger.md](../build/2026-12-05-build-TOOL-dLinkedLibrary-49-acceptance-ledger.md) | journal | — |
| [2026-12-05-build-TOOL-dLinkedLibrary-49-widen-5.md](../build/2026-12-05-build-TOOL-dLinkedLibrary-49-widen-5.md) | widen | — |
| [2026-12-05-build-TOOL-dLinkedLibrary-49-widen-6.md](../build/2026-12-05-build-TOOL-dLinkedLibrary-49-widen-6.md) | widen | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-49-1-prompt-writer.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-49-1-prompt-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-49-2-spec-writer.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-49-2-spec-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-49-build-brief.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-49-build-brief.md) | journal | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-49-revision-brief.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-49-revision-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->

## 1. Goal

The round-1 spec audit of the 25 unit specs
(`memory/builds/dLinkedLibrary/reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md`) confirmed
finding **id 64 at HIGH**, report item **R13**. No other id shares the item.

`TOOL-dLinkedLibrary-24` is CLOSED at 4fde77003, and its verb `tools/memory-tree/gotchas.py#cmd_observe`
reads a planted run's exit as `refused` whenever it is non-zero: a crash, an exit-2 usage or environment
error, or a death by signal all read as the leg refusing the plant. Neither the clean run nor the planted
run is bounded. A plant that breaks the leg's own script, a missing interpreter or a signal then makes
the class `gated`, and a `gated` class leaves every review checklist: a gate claiming a refusal it never
saw. A hanging run blocks `--observe` for ever. The verb's docstring already names this unit as the owner
of the exit reading and of both runs' bound.

This unit records `refused` only when the clean run exits 0 and the planted run exits 1, bounds both runs
by the leg's own `ceiling`, and records every other outcome as `unobservable`, printing its reason. It
repairs `TOOL-dLinkedLibrary-24` and builds one step after it (order 6).

## 2. Scope (IN)

- **S1** — The verdict. A new function `derive_observe_verdict(clean, planted, ceiling)` in
  `tools/memory-tree/gotchas.py` returns `(verdict, reason)` by §4's table, where `clean` and `planted`
  are each a run's return code, or None for a run past the bound, and `planted` is read only when `clean`
  is 0. `refused` is a planted exit of 1, the failing status the house's checks use (§4 evidence);
  `passed` a planted exit of 0, each with the reason `''`; every other outcome is `unobservable` with its
  reason. `cmd_observe` calls
  it in place of its two inline readings, keeps its `git apply` reading (`unobservable`, the apply's
  stderr as the reason) as it is, and keeps its print: the `observed — <class> · <leg> · <verdict>` line,
  then the reason indented on the line below. The record's `observed:` line keeps the shape
  `OBSERVED_RE` grades, the reason out of it (F2). Observed by AC1 and AC2.
- **S2** — The bound. A new function `run_bounded(argv, cwd, ceiling)` in the same module runs one argv
  as `cmd_observe` runs it at HEAD, with `subprocess.run`'s own `timeout` set to `ceiling`, and returns the
  return code, or None when the run passed the bound and `subprocess.run` killed it. `cmd_observe` runs
  both its clean and its planted run through it, the ceiling read from the leg's manifest row, the row
  `load_leg_names` already returns; a row with no `ceiling` is bounded by a module constant
  `OBSERVE_CEILING = 300`, the `gotchas selftest` leg's own ceiling (PINNED, §4). Observed by AC3.
- **S3** — The status reason. `derive_gate_status` already reads `unobservable`, whatever caused it, as
  `partly-gated`, so its status reading is not rebuilt. Only `REASON_UNOBSERVABLE`, the reason it gives,
  changes: from "the leg is red without the plant", true of one cause alone once S1 lands, to "neither a
  refusal nor a pass was observed — gotchas.py --observe prints why". Observed by AC4.
- **S4** — The page. The bug-class catalogue's sentence on `--observe` in
  `tools/memory-tree/HYGIENE.template.md` (section `## The bug-class catalogue`), and its dogfood copy
  `memory/HYGIENE.md`, says that only a planted exit of 1 on a clean-passing tree is a refusal, that each
  run is bounded by the leg's `ceiling`, and that `unobservable` reads `partly-gated` with its reason
  printed by the verb and not recorded. Observed by AC5.

## 3. Non-goals (OUT)

- Whether the plant stages the class's mistake rather than any break: `TOOL-dLinkedLibrary-24` §4 names it
  the record reviewer's question.
- A leg whose failing status is not 1: no row of `tools/gate-legs.json` declares one at HEAD; such a leg
  would declare its status in its row, which no row carries.
- The class-to-leg link and the observation's record: id 33's item in `TOOL-dLinkedLibrary-52`.
- A grandchild that outlives the kill and holds the run's pipe: `TOOL-dLinkedLibrary-61`, below.
- Any `KIT_*_VERSION` constant or `gov:kit` marker: the lander mints versions (`tools/push-main.sh`'s
  head comment, `TOOL-aMendedFleet-65`).

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-24` — `gotchas.py --observe` and `derive_gate_status`, whose exit reading S1 and S2 replace (id 64)
- **hands-off** `TOOL-dLinkedLibrary-61` — S2's bound, which unit 61 enforces over the process tree (id 24 of the spec audit of units 37 to 53)
- **hands-off** `TOOL-dLinkedLibrary-64` — `--observe`'s runs and verdict spellings, which unit 64 completes (ids 18, 11 of the spec audit of units 37 to 53)

Both hand-offs hold at rev-3. Unit 61's S2 starts each observed run with `Popen` and kills the tree at
the leg's ceiling, recording `unobservable: past <n>s`: it rewrites the body of S2's `run_bounded`, and
its §3 leaves the verdict table, the bound's value and the status reading here. Unit 64's S17 splits
the clean run's two spellings, `clean exit <n>` and `clean past <n>s`, one string per row of §4's table,
which still has the two rows to split. Its S17 and AC14 say `--observe` "records" those spellings; under
F2 they are the printed reason, which unit 64's own revision restates.

## 4. Design

### Evidence

- `tools/memory-tree/gotchas.py#cmd_observe`, as `TOOL-dLinkedLibrary-24` built it: a clean run that
  exits non-zero, or a plant `git apply` refuses, records `unobservable` with its reason printed on the
  line below the `observed —` line; a planted run records `refused` on any non-zero return code and
  `passed` on 0. Both runs are `subprocess.run(argv, cwd=clone, capture_output=True)`, with no timeout.
- `tools/memory-tree/gotchas.py#derive_gate_status` reads a current `refused` as `gated` and a current
  `unobservable` or `passed` as `partly-gated`; `REASON_UNOBSERVABLE` names a red clean run alone.
- `tools/memory-tree/gotchas.py#OBSERVED_RE` grades `observed:` as `<verdict> <blob8> <argv8> <date>`
  with no reason field, read by `derive_gate_status` and by `check_class_fields`. No class record under
  `memory/gotchas/` carries `observed:` at HEAD: `git grep -n "^observed:" -- memory/gotchas` prints
  nothing (DERIVED at 7e2d4176).
- `tools/memory-tree/gotchas.py#load_leg_names` returns each manifest row whole through
  `tools/memory-tree/tree_lib.py#parse_leg_rows`, so a row's `ceiling` is read beside its argv.
- `tools/gate-legs.json`, leg `gotchas selftest`, carries `"ceiling": 300`. Every row of that manifest
  carries a `ceiling` at HEAD (DERIVED at 7e2d4176); the selftest's stub manifest in
  `tools/memory-tree/gotchas.py#cmd_selftest` carries none, and an adopter's need not.
- The house's exit convention, 1 on a finding and 2 on a refusal, as this module keeps it:
  `tools/memory-tree/gotchas.py#main` answers a usage error with exit 2, and `cmd_selftest`'s arm "AC1
  well-formed gate keys draw no class-fields finding, and the red run exits 1" observes `cmd_check`
  exiting 1 on a finding.

### The observation's verdicts

| Clean run | Planted run | Recorded verdict | Printed reason |
|---|---|---|---|
| exit 0 | exit 1 | `refused` | none |
| exit 0 | exit 0 | `passed` | none |
| exit 0 | any other code, a signal's negative code included | `unobservable` | `planted exit <n>` |
| exit 0 | past the bound | `unobservable` | `past <n>s` |
| exit 0, the plant not applying | not run | `unobservable` | `git apply: <stderr>`, as at HEAD |
| not exit 0 | not run | `unobservable` | `clean exit <n>` |
| past the bound | not run | `unobservable` | `past <n>s` |

`<n>` is the return code as `subprocess` gives it, or the ceiling in seconds for a run past the bound.

### Files touched (estimate)

- `tools/memory-tree/gotchas.py`: S1 to S3, and the selftest arms of §7
- `tools/memory-tree/HYGIENE.template.md`, `memory/HYGIENE.md`: S4

### Alternatives rejected

- **Any non-zero planted exit as `refused`, with the stderr inspected.** Reading a leg's message for its
  meaning is a parse of free text per leg; the exit status is the contract the runner already reads.
- **No bound, the runner's wall clock trusted.** `--observe` runs outside the bar, where no wall clock
  stands over it.
- **The process-tree kill here.** `tools/run-gates/regen.py#run_tree_kill` lives in another kit; carrying
  it inline under a parity row is `TOOL-dLinkedLibrary-61`'s unit, and the stdlib timeout bounds the
  single-process run this unit's criteria observe.

## 5. Production-readiness checklist

- security — runs the leg's own argv in a scratch clone, as `TOOL-dLinkedLibrary-24` built it; the bound
  kills the child `subprocess.run` started and nothing else.
- perf / scale — at most two bounded runs per class, each within its leg's ceiling.
- error / empty / loading states — every outcome other than a clean refusal or a clean pass is
  `unobservable` with a printed reason, never `refused`.
- observability — the verb prints `observed — <class> · <leg> · <verdict>`, and the reason indented on
  the line below, as at HEAD.
- risks — a leg that legitimately refuses with 2 reads `unobservable`; it stays `partly-gated`, the safe
  side.
- testing — the direct probes of §6, and the selftest arms of §7's `New arm:` line, which run `--observe`
  end to end against stub legs.
- migration — none: the `observed:` line keeps its shape (F2), and no class record carries one at HEAD
  (§4), so no observation awaits re-running. Reversible by reverting the unit's commit.
- user docs — `memory/HYGIENE.md`, S4; no page under `help/` names `--observe`.

## 6. Acceptance criteria

- **AC1** — When `python -c "import sys; sys.path.insert(0, 'tools/memory-tree'); import gotchas as g;
  print(g.derive_observe_verdict(0, 1, 300), g.derive_observe_verdict(0, 0, 300))"` runs at the repo
  root, it prints `('refused', '') ('passed', '')`.
  Red when: the clean refusal or the clean pass is not recognised.
- **AC2** — When `python -c "import sys; sys.path.insert(0, 'tools/memory-tree'); import gotchas as g;
  print(g.derive_observe_verdict(0, 2, 300), g.derive_observe_verdict(0, -9, 300),
  g.derive_observe_verdict(3, None, 300))"` runs at the repo root, it prints `('unobservable', 'planted
  exit 2') ('unobservable', 'planted exit -9') ('unobservable', 'clean exit 3')`.
  Red when: an error exit or a signal is recorded as a refusal.
- **AC3** — When `python -c "import sys, time; sys.path.insert(0, 'tools/memory-tree'); import gotchas as
  g; t = time.time(); rc = g.run_bounded([sys.executable, '-c', 'import time; time.sleep(10)'], '.', 2);
  print(rc, time.time() - t < 5, g.derive_observe_verdict(0, rc, 2), g.derive_observe_verdict(rc, None,
  2))"` runs at the repo root, a child sleeping past a ceiling of two is killed, and it prints `None True
  ('unobservable', 'past 2s') ('unobservable', 'past 2s')` (the sleep and the margin PINNED by this
  criterion).
  Red when: the run is unbounded, or a run past the bound reads as a refusal.
- **AC4** — When `python -c "import sys; sys.path.insert(0, 'tools/memory-tree'); import gotchas as g; L =
  {'g': {'argv': ['x']}}; print(g.derive_gate_status({'gate': 'g', 'planted': 'p', 'observed':
  'unobservable abcdef01 ' + g.derive_argv_hash(L['g']) + ' 2026-12-05'}, L, {'p': 'abcdef0123'}))"` runs
  at the repo root, it prints `('partly-gated', 'neither a refusal nor a pass was observed — gotchas.py
  --observe prints why')`.
  Red when: the reason still says the leg is red without the plant, or the status is not `partly-gated`.
- **AC5** — When `grep -n "unobservable" memory/HYGIENE.md tools/memory-tree/HYGIENE.template.md` runs, it
  finds, in each, the catalogue sentence naming a planted exit of 1 as the only refusal, the leg's
  `ceiling` as the bound, and `unobservable` reading `partly-gated` with its reason printed.
  Red when: either page says any non-zero exit is a refusal.

## 7. Gates

`gotchas selftest` · `policy fixtures` · `recall floor` · `recall floor arms` · `memory hygiene` · `kit/dogfood doc parity` · `spec tokens (a spec's own names resolve)`

`policy fixtures` is tripped by its guard on `tools/memory-tree/gotchas.py`, and `kit/dogfood doc parity`,
`recall floor` and `recall floor arms` by theirs on `memory/HYGIENE.md`. Both files under
`tools/memory-tree/` also trip that directory's legs, whose guard the spec-token checker excludes as
broad; of them `gotchas selftest` carries this unit's arms. `memory hygiene` carries no guard and runs on
every commit.

New arm: tools/memory-tree/gotchas.py · covers AC2 AC3 AC4 · two stub legs beside `cmd_selftest`'s `stub leg`, a `usage leg` exiting 2 on the plant and a `hang leg` of `ceiling` 2 sleeping 10 then exiting 1 on it, each observed by `cmd_observe`, its arm asserting the `unobservable` verdict line, the printed reason, an `observed:` line `OBSERVED_RE` grades, and the `partly-gated` status; the failing case is HEAD's reading, which records both as `refused` · none

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 24 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — Where does an `unobservable` observation's reason live?** (K2.) Options: (a) the printed line
  alone, the indented line below `observed —` that `cmd_observe` prints at HEAD, the record's `observed:`
  line unchanged; (b) the record line too, `unobservable <blob8> <argv8> <date> <reason>`, which moves
  `OBSERVED_RE`, `check_class_fields`' message naming the shape, check 18's catalogue text and the
  template sentence S4 rewrites; (c) the record line alone. `derive_gate_status` reads the verdict, the
  blob and the argv hash, never a reason, so (b) and (c) widen a graded grammar for a value no reader
  uses, and put free text in a frontmatter key; the reason is re-derived by re-running the verb. No class
  record carries `observed:` at HEAD, so no option migrates a record. Recommendation (a). Unit 64's S17
  and AC14 then name a printed reason where they say "records"; its own revision restates it. RESOLVED (agent, 2026-12-05, delegated): (a). options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, promoted from the round-1 spec audit of the 25 unit specs, id 64
  (HIGH, item R13).
- rev-2 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-61, TOOL-dLinkedLibrary-64, promoted from the spec audit of units 37 to 53; nothing else moved.
- rev-3 · 2026-12-05 · §1 to §8, §10 · re-grounded at HEAD on unit 24 as built, by the revision brief
  `2026-12-05-prompt-TOOL-dLinkedLibrary-49-revision-brief`. K1: §1, S1, S2 and §4's evidence restated
  against `cmd_observe`; S3 narrowed to `REASON_UNOBSERVABLE`'s text, since `derive_gate_status` already
  reads `unobservable` as `partly-gated`. K2: F2, the reason printed and not recorded, `OBSERVED_RE`
  unchanged; §4's table splits the recorded verdict from the printed reason and spells a clean run past
  the bound as S2 always did. K3: AC1 to AC4 observe the two new functions by direct probe and AC5 both
  pages, the `New arm:` line names the selftest's stub-leg arms, every bare line citation re-cited by
  symbol or leg name, §5's migration line corrected (no S8), both hand-offs re-read and held, a non-goal
  for kit versions, and §7's leg line re-derived from the guards and left unchanged.

## 10. Reuse audit

The seams extended are `TOOL-dLinkedLibrary-24`'s `tools/memory-tree/gotchas.py#cmd_observe` and
`tools/memory-tree/gotchas.py#derive_gate_status`. The verb already reads the leg's row from
`LEG_MANIFEST` through `tools/memory-tree/gotchas.py#load_leg_names`, the whole row, so S2 reads the
`ceiling` from the row it already holds; the bound is the stdlib's `subprocess.run` timeout, which kills
the child it started. `tools/run-gates/regen.py#run_tree_kill` is the house's tree kill, left to
`TOOL-dLinkedLibrary-61` (§4). `python tools/codebase-map/reuse_lookup.py "classify a child process exit as
failure versus error with a timeout"` ranked `MapError`, `classify` and two error classes, none an exit
reader, so no existing seam fits beyond the verb being repaired.

Recall terms used: `python tools/memory-recall/query.py "how is a promoted spec-audit finding repaired by a unit placed after the unit it repairs" --terms "spec-audit promoted finding repairs order rescope add batch minors disjoint write set"`
