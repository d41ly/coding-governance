# Brief — TOOL-aTetheredBrood-42: each run of the leak shapes pool owns a fresh top directory

**Serves:** research TOOL-aTetheredBrood-42
**Caused-by:** TOOL-aTetheredBrood-42

## The prompt

The whole prompt is the record `2026-11-25-prompt-TOOL-aTetheredBrood-1-brief.md`; its passage this unit serves:

> - D2 The catalogue is a permanent gate leg.

## The brief

### Goal
The leak shapes leg's serial re-run inside a bar tests the shapes, instead of crashing on the first attempt's directory. Candidate F3 of `build/2026-11-28-build-TOOL-aTetheredBrood-40-1-research.md` is the design.

### Evidence
Run `unattended-1795801130993636943-2440765`, leg 129, re-run: `run_pool` raised `FileExistsError` on `os.makedirs` of `C:\Temp\gate-work.Y5mhnq2y\tmp\leak`. Inside a bar, `init_owned_tempdir` reuses the bar's own `$WORK/tmp`, and the first attempt's `leak` directory is still there (PINNED, that run's `129.rerun.out`).

### Items
1. `run_pool` makes a top directory no earlier run made, under the owned temp root, and reads nothing from one it did not make.
2. An arm runs the pool's directory step twice under one owned temp root. Both runs succeed, and neither reads the other's directory. It is seen red over a copy that makes the fixed `leak` path.

### Acceptance
- Item 2's arm reads its want over the landed file and reds over the copy with the fixed path.

### Gates
The spec-format check; the `leak shapes (every leftover ends within its bound)` leg at the close.

### Non-goals
- Any change to `owner.py`, `read_settled`, or how a shape is judged.
- Any shape row of `SHAPES`, or any bound or ceiling.
- Any other unit's spec.

### Limitations
C1 to C9 of the build's prompt. A figure with a unit carries PINNED or DERIVED on its line.

### Reuse
`run_pool` and `init_owned_tempdir` in `leak_shapes.py`.
