# Fold record — TOOL-aForeignRunner-1: the fix pass's deviations go into the spec

**Serves:** research TOOL-aForeignRunner-1
**Caused-by:** TOOL-aForeignRunner-1

## The prompt

> the spec writer folds it · Hand-off spec-to-code

— the memory-tree kit's fold verb, over the records named below

## The brief

### Goal
FOLD: write what these records state into `memory/builds/aForeignRunner/spec/2026-12-30-spec-TOOL-aForeignRunner-1.md`, in one rev bump and one revision-log line that names each:

- `memory/builds/aForeignRunner/build/2026-12-30-build-TOOL-aForeignRunner-1-deviation-4.md`
- `memory/builds/aForeignRunner/build/2026-12-30-build-TOOL-aForeignRunner-1-deviation-5.md`

The code is built, as commit a1e3b5ac. The spec describes what was built; nothing is redesigned.

### Items
1. What each record's After says, in the sections it names.

### Acceptance
The spec's rev rises by one with the status its header holds, its revision log names each record, and no sentence of it contradicts the code at a1e3b5ac.

### Gates
The merge bar `bash tools/run-gates/run-gates.sh`, at the push boundary.

### Non-goals
- Any change to code, to another unit's spec or to a deviation record.
- Any status but the one the header holds.

### Limitations
- The records and the lines above are the whole input. A disagreement found beyond them goes back in the return.
