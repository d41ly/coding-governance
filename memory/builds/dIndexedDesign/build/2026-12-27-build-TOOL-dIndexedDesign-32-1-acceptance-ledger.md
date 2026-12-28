# TOOL-dIndexedDesign-32 — acceptance ledger

**Serves:** log TOOL-dIndexedDesign-32
**Caused-by:** TOOL-dIndexedDesign-32

Every observation is the builder's, on 2026-12-27, node d, over this tree at base `222f5251cd` with the pass's edits in
place. The scratch repository held the records each criterion names, committed to its index.

**Evidences:** TOOL-dIndexedDesign-32
- AC1 — `python -c` — `tree_lib.read_bindings` over the scratch repository read `-feature-record-door.md` as `bound`, kind
  `feature-design`, and `-fork-1.md` as `bound`, kind `fork`.
- AC2 — `python -c` — the same call read `-fork-2.md`, bound `feature-design`, as `malformed`, named as a fork record; and
  `-feature-x.md`, bound `fork`, as `malformed`, not named `-fork-<n>.md`. Both reasons name `fork`.
- AC3 — `python -c "import build_records"` — imported; a copy of the module with the `fork` entry out of `KINDS` refused its
  import naming `fork`, and so did the module with `fork` out of `TYPED_RECORD_KINDS`. `python build_records.py read` over a
  fork record whose `Class` is `preferences` exited 1 naming `fact · preference · goal`, and exited 0 over a clean one.
  `check_row` gave the `fork` row no finding, one finding naming `Pick` with that field out of the row, and
  `render_unarmed_line` gave its `fork: unarmed` line. OWED to the close: `python record_kinds.py --check`, a gate leg, and
  its exit 1 with the row's `source` staged away.
- AC4 — `python -c` — `design_lib.read_feature_designs` over the AC1 repository returned `feature.record-door` with its unit
  and its boundary; `grep -c '"roster"' tree_lib.py` printed 0.

The fork join of `TOOL-dIndexedDesign-8` reads the typed kind as it read the untyped one: `design_lib.py --decompose tFix`
over the plants `fork-recorded`, `fork-resolver`, `fork-stray`, `fork-classes-park` and `feature` of
`--decompose-fixture` gave each the findings its plant stages, and none to the two clean ones.

Owed to the close: the legs of the spec's Gates section, and the RED-first reading of the new arm, the `typed-kinds` plant
of `tools/memory-tree/build_records.py`, staged by dropping `fork` from `TYPED_RECORD_KINDS`; the plant printed its PASS
line here.
