# Revision — aLoweredFloor: spec 3's criteria name the scratch location as its sibling specs do

**Serves:** research TOOL-aLoweredFloor-3
**Caused-by:** TOOL-aLoweredFloor-3

## The prompt

> Fix all of them now.

The owner's answer on 2026-12-03 to the question about the closing review's open findings.

## The brief

### Goal
Close item L5 of the closing review `2026-12-03-review-TOOL-aLoweredFloor-3-closing-diff-review-round1` by revising `memory/builds/aLoweredFloor/spec/2026-12-02-spec-TOOL-aLoweredFloor-3.md` to rev-3.

### Items
1. The criteria preamble places each probe's scratch repository under "the system temp directory", as specs 6 and 7 do, in place of the cmd.exe spelling `%TEMP%`, which a bash fixture would create as a literal directory.
2. Section 9 logs rev-3.

### Non-goals
No change to any criterion's meaning, and no code change.

## Drawn from the session

> pasted into bash, the spelling makes a literal `%TEMP%` directory inside the worktree the same sentence says the fixture must sit outside of.
— agent, the closing review's item L5
