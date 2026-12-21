# the fold of dEarlyRed's deviation records into the specs of TOOL-dEarlyRed-9, TOOL-dEarlyRed-10, TOOL-dEarlyRed-12, TOOL-dEarlyRed-13

**Serves:** research TOOL-dEarlyRed-9 TOOL-dEarlyRed-10 TOOL-dEarlyRed-12 TOOL-dEarlyRed-13
**Caused-by:** TOOL-dEarlyRed-9

## The prompt

The close's bar redded the routed-commits leg: each record below departs from a revision its unit's spec still reads. `build_records.py fold` refused every one as a section rewrite, so the spec writer folds them.

## The brief

### Goal

FOLD: fold the deviation records of 4 built, CLOSED units into their own specs, every spec in Items in this one pass. In each spec: one rev bump, the status header's date moved to 2026-12-19, one section 9 line naming each of its records by its file stem, and each section a record's `Departs from` names rewritten to the record's `After`. Change no status and no criterion's label or number.

### Items

Every record is under `memory/builds/dEarlyRed/build/`.

1. `memory/builds/dEarlyRed/spec/2026-12-14-spec-TOOL-dEarlyRed-9.md`, rev-1 to rev-2, folds `2026-12-14-build-TOOL-dEarlyRed-9-deviation-17.md` [planned TOOL-dEarlyRed-9]
2. `memory/builds/dEarlyRed/spec/2026-12-14-spec-TOOL-dEarlyRed-10.md`, rev-1 to rev-2, folds `2026-12-14-build-TOOL-dEarlyRed-10-deviation-17.md` [planned TOOL-dEarlyRed-10]
3. `memory/builds/dEarlyRed/spec/2026-12-14-spec-TOOL-dEarlyRed-12.md`, rev-1 to rev-2, folds `2026-12-14-build-TOOL-dEarlyRed-12-deviation-18.md`, `2026-12-15-build-TOOL-dEarlyRed-12-deviation-19.md`, `2026-12-15-build-TOOL-dEarlyRed-12-deviation-20.md`, `2026-12-15-build-TOOL-dEarlyRed-12-deviation-21.md` [planned TOOL-dEarlyRed-12]
4. `memory/builds/dEarlyRed/spec/2026-12-14-spec-TOOL-dEarlyRed-13.md`, rev-1 to rev-2, folds `2026-12-14-build-TOOL-dEarlyRed-13-deviation-19.md`, `2026-12-14-build-TOOL-dEarlyRed-13-deviation-20.md`, `2026-12-14-build-TOOL-dEarlyRed-13-deviation-21.md` [planned TOOL-dEarlyRed-13]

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
