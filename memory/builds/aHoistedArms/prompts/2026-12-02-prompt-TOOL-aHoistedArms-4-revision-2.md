# Revision — aHoistedArms: TOOL-aHoistedArms-4 rev-3, its checker figures re-read after the landing

**Serves:** research TOOL-aHoistedArms-4
**Caused-by:** TOOL-aHoistedArms-4

## The prompt

> Yes, fix the spec

The owner's answer, 2026-12-02, to "Fix unit 4's stale parity count in its spec now?", asked after aHoistedArms
landed at `d6688718a`. TOOL-aHoistedArms-5's builder and spec writer both flagged it: AC3 and AC4 still expect
`parity 34 verb(s) rowed`, measured at `76d287f9e`, and the merge of origin/main plus TOOL-aHoistedArms-5's twelve rows
moved the count to 49 (observed at `8b9d6a159`).

## The brief

### Goal
TOOL-aHoistedArms-4 can be built as written at `d6688718a`: every figure, line citation, blob and seed text in it that
was read at `76d287f9e` or `73f5ec3f` is re-read at `d6688718a`, so no criterion expects output the tree no longer
produces.

### Items
1. The checker's clean-line figures: `parity 34 verb(s) rowed` in §4's measured table, AC3 and AC4, and `parity 7
   verb(s) rowed` in that table and AC1, re-measured on scratch copies at `d6688718a` with S3's awk where the table
   says so, each marked PINNED with the sha it was measured at.
2. Every `@<blob>:<line>` citation in §4 and §6, and S4's seed text (the closing row `a malformed SPEC_FOLD_CUTOFF, rc
   2`, the `--overlaps` row), re-read at `d6688718a`. A seed that no longer matches the tree is rewritten to the
   tree's text, and the measured table re-run for it.
3. A revision-log line naming this record by its file stem; rev bumped to rev-3.

### Acceptance
No figure, blob or line in the spec predates `d6688718a` unless it is labelled as history; the measured table's rows
were re-run at `d6688718a`; the spec's three gates are clean.

### Gates
The spec writer's three gates. No suite run.

### Non-goals
No build of TOOL-aHoistedArms-4. No change to its design, to F1's resolution (rev-2) or to TOOL-aHoistedArms-5's spec.

## Owner confirmation

Asked: Fix unit 4's stale parity count in its spec now?
Answer: Yes, fix the spec
