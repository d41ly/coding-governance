# the fold of DEPL-dBlankedReceipt-4's deviation records into its spec

**Serves:** research DEPL-dBlankedReceipt-4
**Caused-by:** DEPL-dBlankedReceipt-4

## The prompt

The pass of DEPL-dBlankedReceipt-4 committed two deviation records under `build.divergence: proceed-recorded`, and the close's bar reds routed commits because neither is folded. Fold them into the unit's spec, and return.

## The brief

### Goal
FOLD: `memory/builds/dBlankedReceipt/build/2026-12-14-build-DEPL-dBlankedReceipt-4-deviation-8.md` and `memory/builds/dBlankedReceipt/build/2026-12-14-build-DEPL-dBlankedReceipt-4-deviation-9.md`, the deviation records of DEPL-dBlankedReceipt-4's pass, into `memory/builds/dBlankedReceipt/spec/2026-12-14-spec-DEPL-dBlankedReceipt-4.md`: one rev bump, one section 9 line naming each record by its file stem, and each section a record's `Departs from` names rewritten to its `After`; no status, label or number changes.

### Items
1. Section 4's `add_leg_reader` paragraph says the helper copies every reader DESCRIPTOR_KEYS cites under the run-gates kit, naming the four files deviation 8 names [planned DEPL-dBlankedReceipt-4]
2. Section 4's Files touched list carries `memory/map/generated/symbols.json`, re-rendered by `gen_map.py --write`, as deviation 9 says [planned DEPL-dBlankedReceipt-4]
3. Any other sentence of the spec that says `add_leg_reader` copies one file alone agrees with the record's After [planned DEPL-dBlankedReceipt-4]

### Acceptance
Definition of done:
- D1 The spec's header and its section 9 carry the new rev, and the section 9 line names both records by file stem.
- D2 The spec writer's four gates exit 0 over the spec.

Testing criteria, each observed red on the base first, then green:
- T1 `python tools/memory-tree/routed_commits.py` prints no unfolded-deviation line naming DEPL-dBlankedReceipt-4; it prints two at the base.

### Gates
The spec writer's own four gates. The merge bar `bash tools/run-gates/run-gates.sh` green at the push boundary through `bash tools/push-main.sh`.

### Non-goals
- Any change to code, a test, a gate or another spec.
- Any change to the unit's status, acceptance criteria or ids.

### Limitations
- The unit is CLOSED and its code is built; the fold states what was built, and designs nothing.

### Reuse
- The seam: the fold of DEPL-dBlankedReceipt-6 at 95875b85d, the same shape over deviations 12 and 13.
- Records: the two deviation records above, and `tools/govkit/selftest.py`, whose `add_leg_reader` is the built fact.
- Recall terms used: `fold deviation record spec rev add_leg_reader symbols.json routed commits`.
