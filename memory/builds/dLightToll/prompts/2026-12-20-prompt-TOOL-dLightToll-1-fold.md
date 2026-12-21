# the fold of dLightToll's deviation records into the specs of its six units

**Serves:** research TOOL-dLightToll-1 TOOL-dLightToll-2 TOOL-dLightToll-3 TOOL-dLightToll-4 TOOL-dLightToll-5 TOOL-dLightToll-6
**Caused-by:** TOOL-dLightToll-1

## The prompt

Each record below departs from a revision its unit's spec still reads. `build_records.py fold` answered that the spec writer folds every one, because each rewrites a section, so the spec writer folds them.

## The brief

### Goal

FOLD: fold the eleven deviation records of dLightToll's six built, CLOSED units into their own specs, every spec in Items in this one pass. `build_records.py fold` answered that the spec writer folds each, because each rewrites a section. In each spec: one rev bump, the status header's date left at 2026-12-20, one section 9 line naming each of its records by its file stem, and each section a record's `Departs from` names rewritten to say what the record's `After` says. Change no status and no criterion's label or number.

### Items

Every record is under `memory/builds/dLightToll/build/`.

1. `memory/builds/dLightToll/spec/2026-12-20-spec-TOOL-dLightToll-1.md`, rev-1 to rev-2, folds `2026-12-20-build-TOOL-dLightToll-1-deviation-1.md`, `2026-12-20-build-TOOL-dLightToll-1-deviation-2.md` [planned TOOL-dLightToll-1]
2. `memory/builds/dLightToll/spec/2026-12-20-spec-TOOL-dLightToll-2.md`, rev-1 to rev-2, folds `2026-12-20-build-TOOL-dLightToll-2-deviation-3.md`, `2026-12-20-build-TOOL-dLightToll-2-deviation-4.md` [planned TOOL-dLightToll-2]
3. `memory/builds/dLightToll/spec/2026-12-20-spec-TOOL-dLightToll-3.md`, rev-1 to rev-2, folds `2026-12-20-build-TOOL-dLightToll-3-deviation-5.md` [planned TOOL-dLightToll-3]
4. `memory/builds/dLightToll/spec/2026-12-20-spec-TOOL-dLightToll-4.md`, rev-1 to rev-2, folds `2026-12-20-build-TOOL-dLightToll-4-deviation-1.md`, `2026-12-20-build-TOOL-dLightToll-4-deviation-2.md` [planned TOOL-dLightToll-4]
5. `memory/builds/dLightToll/spec/2026-12-20-spec-TOOL-dLightToll-5.md`, rev-1 to rev-2, folds `2026-12-20-build-TOOL-dLightToll-5-deviation-3.md`, `2026-12-20-build-TOOL-dLightToll-5-deviation-4.md` [planned TOOL-dLightToll-5]
6. `memory/builds/dLightToll/spec/2026-12-20-spec-TOOL-dLightToll-6.md`, rev-1 to rev-2, folds `2026-12-20-build-TOOL-dLightToll-6-deviation-1.md`, `2026-12-20-build-TOOL-dLightToll-6-deviation-2.md` [planned TOOL-dLightToll-6]

### Acceptance

- D1 Each spec in Items reads its new revision in the status header, and its section 9 names the file stem of every record its item lists.
- D2 Each section a record departs from says what the record's `After` says, and no sentence left in that spec contradicts it.
- D3 `git diff --stat` shows the six specs of Items and nothing else.

### Gates

The spec writer's own gates over each spec in Items. A figure a record carries into a spec is pinned as the writing-practice leg's pinned-facts arm asks, or left to the record the section 9 line names.

### Non-goals

- Any code, any record, any index, and any spec outside Items.
- The generated `gen:spec-records` block of each spec, which the main loop renders.
- A commit: the main loop commits.
