# the fold of the deviation record of TOOL-dLeanLanding-3 into its spec

**Serves:** research TOOL-dLeanLanding-3
**Caused-by:** TOOL-dLeanLanding-3

## The prompt

The gov-builder pass of TOOL-dLeanLanding-3 minted the deviation record the Goal names against its rev-1 spec, and
`build_records.py fold` refused it as a section rewrite. Fold it into the unit's spec and return.

## The brief

### Goal

FOLD: fold `memory/builds/dLeanLanding/build/2026-12-21-build-TOOL-dLeanLanding-3-deviation-3.md` into the spec of the built, CLOSED unit it departs from: one rev bump, one section 9 line naming the record by its file stem, and the section its `Departs from` names rewritten to the record's `After`. Change no status and no criterion's label or number.

### Items

1. `memory/builds/dLeanLanding/spec/2026-12-20-spec-TOOL-dLeanLanding-3.md`, rev-1 to rev-2, folds the record of the Goal [planned TOOL-dLeanLanding-3]

### Acceptance

- D1 The spec reads rev-2 in its status header, and its revision log names the file stem of the record of the Goal.
- D2 Section 4's Files touched names the `last-audit` re-stamp of `memory/guides/SESSION-KICKOFF.md` and `memory/map/generated/symbols.json` re-rendered by `gen_map.py --write`, as the record's `After` says, and no sentence left in the spec contradicts it.
- D3 `git diff --stat` shows that spec and nothing else that this pass wrote.

### Gates

The spec writer's own gates over the spec in Items. A figure the record carries into the spec is pinned as the pinned-facts arm asks, or left to the record the revision-log line names.

### Non-goals

- Any code, any record, any index, and any other spec: the fold of TOOL-dLeanLanding-4 runs at the same time.
- The generated `gen:spec-records` block of the spec, which the main loop renders.
- A commit: the main loop commits.
