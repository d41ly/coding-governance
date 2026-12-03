# Revision — aHoistedArms: TOOL-aHoistedArms-1 rev-6, one figure pinned

**Serves:** research TOOL-aHoistedArms-1
**Caused-by:** TOOL-aHoistedArms-1

## The prompt

> pinned-facts: red · memory/builds/aHoistedArms/spec/2026-11-17-spec-TOOL-aHoistedArms-1.md · unpinned fact `4 s`: pin it on its line (an id, a path:line, PINNED or DERIVED)

The `writing practice (records and units)` leg's pinned-facts arm, run by the main loop over rev-5 at `971980638`.

## The brief

### Goal
TOOL-aHoistedArms-1 rev-6 reads green on the pinned-facts arm: rev-5's §4 "What the new leg owes" budget row says "any reading of 4 s or under gives 60", and that `4 s`, a DERIVED figure, carries no pin on its line.

### Items
1. Pin the `4 s` on its own line by the form that is true of it: it is DERIVED arithmetic from the row's own formula (60 / 1.5 / ten runs), so DERIVED fits. Change no figure, criterion or design.
2. Bump the status line to rev-6 and add a §9 line naming this record. Touch no other spec.
3. Before returning, stage the spec and clear `python tools/check-spec-tokens.py --spec` over it and `python tools/playbook/writing_practice.py check pinned-facts`, which must print no red line for this spec. Do not commit.

### Acceptance
`python tools/playbook/writing_practice.py check pinned-facts` prints no red line naming `memory/builds/aHoistedArms/spec/2026-11-17-spec-TOOL-aHoistedArms-1.md`, and the spec-token check exits 0 over it.

### Gates
The pinned-facts arm and the spec-token check, run directly.

### Non-goals
- Any design change to TOOL-aHoistedArms-1.
- Any edit to another spec.
