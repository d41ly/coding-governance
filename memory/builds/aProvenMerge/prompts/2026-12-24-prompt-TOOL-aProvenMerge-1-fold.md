# Fold — aProvenMerge: the fix pass's departures, folded into the spec

**Serves:** research TOOL-aProvenMerge-1
**Caused-by:** TOOL-aProvenMerge-1

## The prompt

> Done when: a scratch merge that names build A but carries build B's content is reported FOREIGN, a build's own ordinary merge still passes, both have an arm in `tools/push-main.test.sh` seen red on the old code, and `help/landing.md` matches.

— the starting session's task message, 2026-12-24.

## The brief

### Goal
FOLD: fold each deviation record listed under Items into the spec named above it: `memory/builds/aProvenMerge/build/2026-12-24-build-TOOL-aProvenMerge-1-deviation-1.md`, `memory/builds/aProvenMerge/build/2026-12-24-build-TOOL-aProvenMerge-1-deviation-2.md`, `memory/builds/aProvenMerge/build/2026-12-24-build-TOOL-aProvenMerge-1-deviation-3.md`, `memory/builds/aProvenMerge/build/2026-12-24-build-TOOL-aProvenMerge-1-deviation-4.md`, `memory/builds/aProvenMerge/build/2026-12-24-build-TOOL-aProvenMerge-1-deviation-5.md`, `memory/builds/aProvenMerge/build/2026-12-24-build-TOOL-aProvenMerge-1-deviation-6.md`.

### Items
1. Into `memory/builds/aProvenMerge/spec/2026-12-24-spec-TOOL-aProvenMerge-1.md`, each at the section its **Departs from** line names:
   - record 1 — the rule for a merge that names no build makes its reference merge with the landed attributes
   - record 2 — the named check makes its reference merge with the landed attributes
   - record 3 — the list of differing paths names every submodule pointer
   - record 4 — the path loop is a for loop split on newlines
   - record 5 — nine more rows in the suite, one of them for a rule with no criterion
   - record 6 — a bug class and a help paragraph on attributes
2. Into the same spec, one new acceptance criterion for its own sentence "A failed read refuses, in every step", covered by the arm F7af.

### Acceptance
The spec's code blocks equal the code at a98a3e585e in `tools/push-main.sh`. Section 6 names every arm of the suite's block F7s to F7af
and the floor's rise. The revision log holds one rev-2 row that names the six records.

### Gates
`memory hygiene` · `spec tokens (a spec's own names resolve)`

### Non-goals
No change to the rule, the scope or the owner's choice, and none to any other file.

### Limitations
The status stays SPECCED: the main loop closes the unit.

### Reuse
The fold of `TOOL-aQueuedLanding-3`, `memory/builds/aQueuedLanding/prompts/2026-12-24-prompt-TOOL-aQueuedLanding-1-fold.md`.
