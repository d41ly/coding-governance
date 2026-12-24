**Serves:** research TOOL-aPunctualDriver-4
**Caused-by:** TOOL-aPunctualDriver-4

# Brief: deviation record 12 of aPunctualDriver, folded into the spec of unit 4

## The prompt

> Start all fixes that can run in parallel, dont wait

— the owner, 2026-12-23, to the session that ran the review aCountedHours. That session gave this one four of the open asks.

## The brief

### Goal

FOLD: the closing review found that unit 4 rests on a picked reading. Deviation 12 records the correction. Fold its After into the spec.
The code stands as this branch holds it and does not change.

### Items

Work in the worktree `C:/projects/coding-governance/.claude/worktrees/fix-driver-cost-row`, and in no other. The record is
`memory/builds/aPunctualDriver/build/2026-12-24-build-TOOL-aPunctualDriver-4-deviation-12.md`, the spec
`memory/builds/aPunctualDriver/spec/2026-12-23-spec-TOOL-aPunctualDriver-4.md`.

1. Section 2, S3, and section 7, AC3, say that `policy check` is no fast leg yet, that the criterion is not met, and that
   TOOL-aPunctualDriver-8 carries it. The acceptance criterion keeps its text beside that note.
2. Section 4, The fast leg, states the cost row, the ceiling and the answer `over-cap` as the record's After gives them. The sentence
   that calls 46.8 s the worst reading is corrected.
3. A rev bump to rev-4, dated 2026-12-24. The status word stays CLOSED. The revision log gains one entry that names the record by its
   whole file stem, on one line of the entry and unbroken.
4. A sentence elsewhere in the spec that the record makes false is corrected in the same revision, and the entry says so.

### Acceptance

- `python tools/check-spec-tokens.py --spec <path>` exits 0.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` exits 0.
- `python tools/memory-tree/build_records.py fold <the record>` exits 3, already folded.

### Gates

The spec-token checker and hygiene check 12 over the one spec. No code is written, and no suite runs.

### Non-goals

- No change to a scope item, an acceptance criterion or a design choice beyond what the record's After states.
- No edit to the record, and no other spec.

### Limitations

Write only the one spec. Do not run the build-index renderer; the main loop renders it. Do not commit; the main loop commits.
Pin a measured figure on its own line with an id, a path and line, or (PINNED 2026-12-24).

### Reuse

The record holds the wording, and the shipped code is the source of any name.
