# the fold of the deviation records of TOOL-dGradedGrowth-17 into its spec

**Serves:** research TOOL-dGradedGrowth-17
**Caused-by:** TOOL-dGradedGrowth-17

## The prompt

Each record below departs from rev-1 of its unit's spec, which a gov-builder pass built. `build_records.py fold` refused every one as a section rewrite, so the spec writer folds them.

## The brief

### Goal

FOLD: fold `memory/builds/dGradedGrowth/build/2026-12-20-build-TOOL-dGradedGrowth-17-deviation-11.md`, `memory/builds/dGradedGrowth/build/2026-12-20-build-TOOL-dGradedGrowth-17-deviation-12.md`, `memory/builds/dGradedGrowth/build/2026-12-20-build-TOOL-dGradedGrowth-17-deviation-13.md`, `memory/builds/dGradedGrowth/build/2026-12-20-build-TOOL-dGradedGrowth-17-deviation-14.md`, `memory/builds/dGradedGrowth/build/2026-12-20-build-TOOL-dGradedGrowth-17-deviation-15.md`, `memory/builds/dGradedGrowth/build/2026-12-20-build-TOOL-dGradedGrowth-17-deviation-16.md` and `memory/builds/dGradedGrowth/build/2026-12-20-build-TOOL-dGradedGrowth-17-deviation-17.md` into the spec of the built, CLOSED unit they depart from: one rev bump, one section 9 line naming each record by its file stem, and each section a record's `Departs from` names rewritten to the record's `After`. Change no status and no criterion's label or number.

### Items

1. `memory/builds/dGradedGrowth/spec/2026-12-20-spec-TOOL-dGradedGrowth-17.md`, rev-1 to rev-2, folds the seven records of the Goal [planned TOOL-dGradedGrowth-17]

### Acceptance

- D1 The spec reads rev-2 in its status header, and its revision log names the file stem of every record of the Goal.
- D2 Each section a record departs from says what the record's `After` says, and no sentence left in the spec contradicts it: the state table and its notes, the subscript, the rows, their count and the one whose value changed, the floor, the counts on the `New arm:` lines, AC1's figure, and the list of what the scan does not check.
- D3 `git diff --stat` shows that spec and nothing else that this pass wrote.

### Gates

The spec writer's own gates over the spec in Items. A figure a record carries into the spec is pinned as the pinned-facts arm asks, or left to the record the revision-log line names.

### Non-goals

- Any code, any record, any index, and any other spec. The built code in `tools/gate-lint/sh_hygiene.py` is read, never changed.
- The generated `gen:spec-records` block of the spec, which the main loop renders.
- A commit: the main loop commits, and commits nothing while the writer works.
