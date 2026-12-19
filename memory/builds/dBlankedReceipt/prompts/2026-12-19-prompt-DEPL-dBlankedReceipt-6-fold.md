# the fold of DEPL-dBlankedReceipt-6's deviation records into its spec

**Serves:** research DEPL-dBlankedReceipt-6
**Caused-by:** DEPL-dBlankedReceipt-6

## The prompt

The pass of DEPL-dBlankedReceipt-6 committed two deviation records under `build.divergence: proceed-recorded`. Fold them into the unit's spec before the build's close, and return.

## The brief

### Goal
FOLD: `memory/builds/dBlankedReceipt/build/2026-12-19-build-DEPL-dBlankedReceipt-6-deviation-12.md` and `memory/builds/dBlankedReceipt/build/2026-12-19-build-DEPL-dBlankedReceipt-6-deviation-13.md`, the deviation records of DEPL-dBlankedReceipt-6's pass dc45dcd58, into `memory/builds/dBlankedReceipt/spec/2026-12-19-spec-DEPL-dBlankedReceipt-6.md`: one rev bump, one section 9 line naming each record by its file stem, and each section a record's `Departs from` names rewritten to its `After`; no status, label or number changes.

### Items
1. The six fixture commit calls are spelled as calls of `run_dated_commit` with the date as its first argument [planned DEPL-dBlankedReceipt-6]
2. A fixture setup step that fails ends the case red, never silently [planned DEPL-dBlankedReceipt-6]
3. Each case asserts its own setup before the engine runs: HEAD is born in every case; MERGE_HEAD stands in merge; a deletion of the lookup is in history in merge and indel; in deleting the lookup is in HEAD's tree and not in the index [planned DEPL-dBlankedReceipt-6]

### Acceptance
Definition of done:
- D11 Every case of the arm, run against the unit's engine, passes its setup assertions and its verdict lines.
- D12 The merge case, run against the base engine (check-memory-hygiene.sh at f651fbfca), reds on its verdict line naming the merge spec, not on a setup assertion.
- D13 A planted setup failure (a commit call that cannot run) reds its case on a setup assertion.

Testing criteria, each observed red on the base first, then green:
- T8 The merge case, red at the base engine and green at the unit's engine.
- T9 The other four cases, green at the unit's engine with every setup assertion met.

### Gates
The memory-tree kit's own suites, run directly as the kit documents, outside any pass. The merge bar `bash tools/run-gates/run-gates.sh` green at the push boundary through `bash tools/push-main.sh`.

### Non-goals
- Round 1's M1, the re-added lookup's cutoff in `check-memory-hygiene.sh`: a medium, carried to the exit as M8 says.
- The left-shift gate round 1 proposes for unspaced function calls: TOOL-aPrunedIndex-25 already holds that class.
- Any change to `check-memory-hygiene.sh`.
- Any write into an adopter repository.

### Limitations
- The unit edits a shipped kit's test (memory-tree), so it is Tier-2, and the kit's version is minted at the landing, not bumped on the branch.

### Reuse
- The seam: the `run_lookup_case` arm and its helpers `run_dated_commit` and `write_lookup_spec`, in `tools/memory-tree/check-memory-hygiene.test.sh`, and the suite's `hit` and `miss` assertions.
- Records: `memory/builds/dBlankedReceipt/reviews/2026-12-19-review-DEPL-dBlankedReceipt-5-closing-diff-round1.md`, its fix list judged SOUND; the gotcha class `fixture-passes-by-finding-nothing`.
- Recall terms used: `fixture arm setup liveness run_lookup_case merge MERGE_HEAD deletion staged check 12`.
