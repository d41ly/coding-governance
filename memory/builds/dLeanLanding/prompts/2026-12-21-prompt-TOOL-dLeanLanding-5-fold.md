# the fold of the deviation record of TOOL-dLeanLanding-5 into its spec

**Serves:** research TOOL-dLeanLanding-5
**Caused-by:** TOOL-dLeanLanding-5

## The prompt

The gov-builder pass of TOOL-dLeanLanding-5 minted the deviation record the Goal names against its rev-1 spec, and `build_records.py fold` refused it as a section rewrite. Fold it into the unit's spec and return.

## The brief

### Goal

FOLD: fold `memory/builds/dLeanLanding/build/2026-12-21-build-TOOL-dLeanLanding-5-deviation-10.md` into the spec of the built, CLOSED unit it departs from: one rev bump, one section 9 line naming the record by its file stem, and the section its `Departs from` names rewritten to the record's `After`. Change no status and no criterion's label or number.

### Items

1. `memory/builds/dLeanLanding/spec/2026-12-21-spec-TOOL-dLeanLanding-5.md`, rev-1 to rev-2, folds the record of the Goal [planned TOOL-dLeanLanding-5]

### Acceptance

- D1 The spec reads rev-2 in its status header, and its revision log names the file stem of the record of the Goal.
- D2 Section 7 states that run_h9b declares `ROOT="$h9b_dir"` local beside the two new modes, as the record's `After` says, and no sentence left in the spec contradicts it, Section 4's Files touched included.
- D3 `git diff --stat` shows that spec and nothing else that this pass wrote.

### Gates

The spec writer's own gates over the spec in Items. A figure the record carries into the spec is pinned as the pinned-facts arm asks, or spelled in words.

### Non-goals

- Any code, any record, any index, and any other spec.
- The generated `gen:spec-records` block of the spec, which the main loop renders.
- A commit: the main loop commits.
