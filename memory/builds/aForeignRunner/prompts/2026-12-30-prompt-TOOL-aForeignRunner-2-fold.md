# Fold record — TOOL-aForeignRunner-2: the build pass's one deviation goes into the spec

**Serves:** research TOOL-aForeignRunner-2
**Caused-by:** TOOL-aForeignRunner-2

## The prompt

> the spec writer folds it · Hand-off spec-to-code, Risk editorial: the fold rewrites a section

— the memory-tree kit's fold verb, over the deviation record named below

## The brief

### Goal
FOLD: write what `memory/builds/aForeignRunner/build/2026-12-30-build-TOOL-aForeignRunner-2-deviation-1.md` states into `memory/builds/aForeignRunner/spec/2026-12-30-spec-TOOL-aForeignRunner-2.md`, in one rev bump and one revision-log line that names the record. The code is built, as commit 10fe3123. The spec describes what was built; nothing is redesigned.

### Items
1. Scope S4: the arm of `tools/check-wiring.test.sh` runs the two rows of AC1 and passes where both counts are read, are above 1 and are equal. It types no figure, because the suite ships to adopters on other bash versions.

### Acceptance
The spec reads rev-2, still CLOSED, its revision log names the record, and no sentence of it contradicts the code at 10fe3123.

### Gates
The merge bar `bash tools/run-gates/run-gates.sh`, at the push boundary.

### Non-goals
- Any change to code, to another unit's spec or to a deviation record.
- Any status but the one the header holds.

### Limitations
- The one record is the whole input. A disagreement found beyond it goes back in the return.
