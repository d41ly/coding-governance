# Fix brief 2 — aBusyIdler unit 4: an arm refuses a date walk that starts at the newest add alone

**Serves:** research TOOL-aBusyIdler-4
**Caused-by:** TOOL-aBusyIdler-4

## The prompt

> Fix what the closing review confirms

## The brief

### Goal
A reader whose walk starts at the newest add alone turns an arm of `tools/unattended/check-unattended.test.sh` red.

### Items
The source is memory/builds/aBusyIdler/reviews/2026-12-25-review-TOOL-aBusyIdler-1-closing-diff-review-round2.md, item 2.
1. Beside the two histories already there, a third: two parallel lines each add the same path, with different filler and no rename
   source, at 2026-02-01 and 2026-03-01, and are merged with a resolution that differs from both sides. The reader prints 2026-02-01.
2. The comment above the arms says which wrong start each history refuses, and that on the third the walk from HEAD agrees, because it has
   no rename source.
3. `FLOOR_ASSERTIONS` and `FLOOR_SHARD_1` rise by one each, and the shell-line row of the suite follows by a widen record if it must.

### Acceptance
- By a direct probe of the block, the third history is red with `| head -1` after the list of adds, and green on the shipped library.
  The two older histories and the signed add stay green on it.
- The walk from HEAD prints 2026-02-01 there too.

### Gates
`spec tokens (a spec's own names resolve)` · the legs guarded by the files the pass touches.

### Non-goals
- Any change to `tools/unattended/lib-unattended.sh`, and any run of a self-test suite.

### Limitations
- The New arm line of section 6 of the spec follows after this pass, by the spec writer. Leave one deviation record for it.

### Reuse
The block of arms beside the tFloor arm, `write_lg_filler` and `write_lg_commit`.
