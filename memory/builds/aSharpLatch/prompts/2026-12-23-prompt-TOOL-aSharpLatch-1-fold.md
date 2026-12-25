**Serves:** research TOOL-aSharpLatch-1 TOOL-aSharpLatch-2 TOOL-aSharpLatch-3
**Caused-by:** TOOL-aSharpLatch-1

# Brief: the four deviation records of aSharpLatch, folded into its three specs

## The prompt

> Start all fixes that can run in parallel, dont wait

— the owner, 2026-12-23, to the session that ran the review aCountedHours. That session gave this one three of the open asks.

## The brief

### Goal

FOLD: the build shipped with four departures from its specs at rev-1, each on record, and the routed-commits gate refuses a
closed build whose specs do not carry them. Fold each record's After into the spec of its own unit. The code stands as built and
does not change.

### Items

1. Spec TOOL-aSharpLatch-1 takes `memory/builds/aSharpLatch/build/2026-12-23-build-TOOL-aSharpLatch-1-deviation-1.md` in section 3
   and `memory/builds/aSharpLatch/build/2026-12-23-build-TOOL-aSharpLatch-1-deviation-4.md` in section 4 and S2. Where section 4
   prints the pattern, it prints `ASSIGN_TARGET` and `ASSIGN_LEAD` as `tools/hooks/scratch-guard.js` holds them now. The limits it
   states are the ones the header of that file states now.
2. Spec TOOL-aSharpLatch-2 takes `memory/builds/aSharpLatch/build/2026-12-23-build-TOOL-aSharpLatch-2-deviation-2.md` in section 4.
3. Spec TOOL-aSharpLatch-3 takes `memory/builds/aSharpLatch/build/2026-12-23-build-TOOL-aSharpLatch-3-deviation-3.md` in section 4.
4. Each of the three specs takes a rev bump to rev-2, dated 2026-12-23, and keeps the status word CLOSED. Its revision log gains one
   entry that names each record it folds by the whole file stem, on one line of the entry and unbroken.
5. A sentence elsewhere in a spec that one of the four records makes false is corrected in the same revision, and the entry says so.

### Acceptance

- `python tools/check-spec-tokens.py --spec <path>` exits 0 on each of the three specs.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` exits 0 on each of the three specs.
- `python tools/memory-tree/build_records.py fold <the records of one unit>` exits 3, already folded, for each unit.

### Gates

The spec-token checker and hygiene check 12 over the three specs. No code is written, and no suite runs.

### Non-goals

- No change to a scope item, an acceptance criterion or a design choice beyond what a record's After states.
- No new deviation record, and no edit to the four that stand.

### Limitations

Write only the three specs. Do not run the build-index renderer; the main loop renders it. Do not commit; the main loop commits.

### Reuse

The four records hold the wording, and the shipped code is the source of the pattern.
