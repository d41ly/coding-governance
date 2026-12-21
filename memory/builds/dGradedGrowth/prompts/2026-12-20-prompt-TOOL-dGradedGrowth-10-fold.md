# the fold of the deviation records of TOOL-dGradedGrowth-10 into its spec

**Serves:** research TOOL-dGradedGrowth-10
**Caused-by:** TOOL-dGradedGrowth-10

## The prompt

Each record below departs from rev-1 of its unit's spec, which a gov-builder pass built. `build_records.py fold` refused every one as a section rewrite, so the spec writer folds them.

## The brief

### Goal

FOLD: fold `memory/builds/dGradedGrowth/build/2026-12-20-build-TOOL-dGradedGrowth-10-deviation-8.md`, `memory/builds/dGradedGrowth/build/2026-12-20-build-TOOL-dGradedGrowth-10-deviation-9.md` and `memory/builds/dGradedGrowth/build/2026-12-20-build-TOOL-dGradedGrowth-10-deviation-10.md` into the spec of the built, CLOSED unit they depart from: one rev bump, one section 9 line naming each record by its file stem, and each section a record's `Departs from` names rewritten to the record's `After`. Change no status and no criterion's label or number.

### Items

1. `memory/builds/dGradedGrowth/spec/2026-12-20-spec-TOOL-dGradedGrowth-10.md`, rev-1 to rev-2, folds the three records of the Goal [planned TOOL-dGradedGrowth-10]

### Acceptance

- D1 The spec reads rev-2 in its status header, and its revision log names the file stem of every record of the Goal.
- D2 Each section a record departs from says what the record's `After` says, and no sentence left in the spec contradicts it: the refusal table, the rows and their count, the floor in S6 and in section 7, and the walk's account of where a `case` can start.
- D3 `git diff --stat` shows that spec and nothing else that this pass wrote.

### Gates

The spec writer's own gates over the spec in Items. A figure a record carries into the spec is pinned as the pinned-facts arm asks, or left to the record the revision-log line names.

### Non-goals

- Any code, any record, any index, and any other spec: the closing review of this build is reading the tree and writes its own record at the same time.
- The generated `gen:spec-records` block of the spec, which the main loop renders.
- A commit: the main loop commits.
