# Fold record — TOOL-aForeignRunner-3: the build pass's two deviations go into the spec

**Serves:** research TOOL-aForeignRunner-3
**Caused-by:** TOOL-aForeignRunner-3

## The prompt

> the spec writer folds it · Hand-off spec-to-code

— the memory-tree kit's fold verb, over the two deviation records named below

## The brief

### Goal
FOLD: write what these two records state into `memory/builds/aForeignRunner/spec/2026-12-30-spec-TOOL-aForeignRunner-3.md`, in one rev bump and one revision-log line that names both:

- `memory/builds/aForeignRunner/build/2026-12-30-build-TOOL-aForeignRunner-3-deviation-2.md`
- `memory/builds/aForeignRunner/build/2026-12-30-build-TOOL-aForeignRunner-3-deviation-3.md`

The code is built, as commit c5a99c19. The spec describes what was built; nothing is redesigned.

### Items
1. Section 4, the leg's prefetch: a value of `opened:` that ends in a CR goes to the `sed` and `head` pipeline it had, so each platform keeps its answer.
2. Section 4's cache paragraphs and section 10: `build_commit` finds each cache by name with `compgen -A arrayvar`, so an array declared with no value does not opt in, and why `declare -p` is too dear.

### Acceptance
The spec reads rev-2 with the status its header holds, its revision log names both records, and no sentence of it contradicts the code at c5a99c19.

### Gates
The merge bar `bash tools/run-gates/run-gates.sh`, at the push boundary.

### Non-goals
- Any change to code, to another unit's spec or to a deviation record.
- Any status but the one the header holds.

### Limitations
- The two records are the whole input. A disagreement found beyond them goes back in the return.
