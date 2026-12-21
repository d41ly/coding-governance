# the fold of dEarlyRed's deviation records into the specs of TOOL-dEarlyRed-1, TOOL-dEarlyRed-2, TOOL-dEarlyRed-3, TOOL-dEarlyRed-4

**Serves:** research TOOL-dEarlyRed-1 TOOL-dEarlyRed-2 TOOL-dEarlyRed-3 TOOL-dEarlyRed-4
**Caused-by:** TOOL-dEarlyRed-1

## The prompt

The close's bar redded the routed-commits leg: each record below departs from a revision its unit's spec still reads. `build_records.py fold` refused every one as a section rewrite, so the spec writer folds them.

## The brief

### Goal

FOLD: fold the deviation records of 4 built, CLOSED units into their own specs, every spec in Items in this one pass. In each spec: one rev bump, the status header's date moved to 2026-12-19, one section 9 line naming each of its records by its file stem, and each section a record's `Departs from` names rewritten to the record's `After`. Change no status and no criterion's label or number.

### Items

Every record is under `memory/builds/dEarlyRed/build/`.

1. `memory/builds/dEarlyRed/spec/2026-12-14-spec-TOOL-dEarlyRed-1.md`, rev-1 to rev-2, folds `2026-12-14-build-TOOL-dEarlyRed-1-deviation-5.md`, `2026-12-14-build-TOOL-dEarlyRed-1-deviation-6.md`, `2026-12-14-build-TOOL-dEarlyRed-1-deviation-7.md`, `2026-12-14-build-TOOL-dEarlyRed-1-deviation-8.md` [planned TOOL-dEarlyRed-1]
2. `memory/builds/dEarlyRed/spec/2026-12-14-spec-TOOL-dEarlyRed-2.md`, rev-2 to rev-3, folds `2026-12-14-build-TOOL-dEarlyRed-2-deviation-1.md`, `2026-12-14-build-TOOL-dEarlyRed-2-deviation-2.md` [planned TOOL-dEarlyRed-2]
3. `memory/builds/dEarlyRed/spec/2026-12-14-spec-TOOL-dEarlyRed-3.md`, rev-1 to rev-2, folds `2026-12-14-build-TOOL-dEarlyRed-3-deviation-15.md`, `2026-12-14-build-TOOL-dEarlyRed-3-deviation-16.md` [planned TOOL-dEarlyRed-3]
4. `memory/builds/dEarlyRed/spec/2026-12-14-spec-TOOL-dEarlyRed-4.md`, rev-1 to rev-2, folds `2026-12-14-build-TOOL-dEarlyRed-4-deviation-1.md`, `2026-12-14-build-TOOL-dEarlyRed-4-deviation-2.md`, `2026-12-14-build-TOOL-dEarlyRed-4-deviation-3.md`, `2026-12-14-build-TOOL-dEarlyRed-4-deviation-4.md` [planned TOOL-dEarlyRed-4]

### Acceptance

- D1 Each spec in Items reads its new revision in the status header, and its section 9 names the file stem of every record its item lists.
- D2 Each section a record departs from says what the record's `After` says, and no sentence left in that spec contradicts it.
- D3 `git diff --stat` shows the 4 specs of Items and nothing else.

### Gates

The spec writer's own gates over each spec in Items. A figure a record carries into a spec is pinned as the writing-practice leg's pinned-facts arm asks, or left to the record the section 9 line names.

### Non-goals

- Any code, any record, any index, and any spec outside Items: two other writers are folding the rest of this build's specs at the same time.
- The generated `gen:spec-records` block of each spec, which the main loop renders.
- A commit: the main loop commits.
