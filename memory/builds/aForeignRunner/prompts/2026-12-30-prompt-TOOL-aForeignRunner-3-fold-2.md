# Fold record — TOOL-aForeignRunner-3: the fix pass's deviations go into the spec

**Serves:** research TOOL-aForeignRunner-3
**Caused-by:** TOOL-aForeignRunner-3

## The prompt

> the spec writer folds it · Hand-off spec-to-code

— the memory-tree kit's fold verb, over the records named below

## The brief

### Goal
FOLD: write what these records state into `memory/builds/aForeignRunner/spec/2026-12-30-spec-TOOL-aForeignRunner-3.md`, in one rev bump and one revision-log line that names each:

- `memory/builds/aForeignRunner/build/2026-12-30-build-TOOL-aForeignRunner-3-deviation-6.md`

The code is built, as commit a1e3b5ac. The spec describes what was built; nothing is redesigned.

### Items
1. What the record's After says, in the sections it names.
2. Section 4, three sentences the earlier fold found loose: `read_commit_paths` also drops the last list it opened when the answer is short of commits; `build_commit` skips the memo where the index it holds is of the same key; and `UNIT_AWK` skips a line ending in ` missing` and goes on.

### Acceptance
The spec's rev rises by one with the status its header holds, its revision log names each record, and no sentence of it contradicts the code at a1e3b5ac.

### Gates
The merge bar `bash tools/run-gates/run-gates.sh`, at the push boundary.

### Non-goals
- Any change to code, to another unit's spec or to a deviation record.
- Any status but the one the header holds.

### Limitations
- The records and the lines above are the whole input. A disagreement found beyond them goes back in the return.
