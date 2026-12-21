# the fold of unit 6's third deviation record into its spec

**Serves:** research TOOL-dLightToll-6
**Caused-by:** TOOL-dLightToll-6

## The prompt

The record below departs from the revision of unit 6's spec that its fix pass built. `build_records.py fold` answered that the spec writer folds it, because it rewrites a section, so the spec writer folds it.

## The brief

### Goal

FOLD: fold `memory/builds/dLightToll/build/2026-12-21-build-TOOL-dLightToll-6-deviation-3.md` into the CLOSED spec of TOOL-dLightToll-6: one rev bump from rev-3 to rev-4, the status header's date left at 2026-12-21, one section 9 line naming the record by its file stem, and the section it departs from rewritten to its `After`.

### Items

1. `memory/builds/dLightToll/spec/2026-12-20-spec-TOOL-dLightToll-6.md`, rev-3 to rev-4, folds `2026-12-21-build-TOOL-dLightToll-6-deviation-3.md` [planned TOOL-dLightToll-6]

### Acceptance

- D1 The spec reads rev-4 in its status header, and its section 9 names the record's file stem.
- D2 Section 4's files-touched passage names the third shared row the record's `After` names, and no sentence left in the spec contradicts it.
- D3 `git diff --stat` shows the spec alone.

### Gates

The spec writer's own gates over the spec. A figure the record carries into the spec is pinned as the writing-practice leg's pinned-facts arm asks, or left to the record the section 9 line names.

### Non-goals

- Any code, any record, any index, and any other spec.
- The generated `gen:spec-records` block, which the main loop renders.
- A status change or a renumbered criterion.
- A commit: the main loop commits.
