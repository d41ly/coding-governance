**Serves:** research TOOL-aPunctualDriver-1 TOOL-aPunctualDriver-2 TOOL-aPunctualDriver-3 TOOL-aPunctualDriver-4 TOOL-aPunctualDriver-5
**Caused-by:** TOOL-aPunctualDriver-1

# Brief: the ten deviation records of aPunctualDriver, folded into its specs

## The prompt

> Start all fixes that can run in parallel, dont wait

— the owner, 2026-12-23, to the session that ran the review aCountedHours. That session gave this one four of the open asks.

## The brief

### Goal

FOLD: the build shipped with ten departures from its specs at rev-1, each on record, and the routed-commits gate refuses a closed
build whose specs do not carry them. Fold each record's After into the spec of its own unit. The code stands as built and does
not change.

### Items

The records are `memory/builds/aPunctualDriver/build/2026-12-23-build-TOOL-aPunctualDriver-<unit>-deviation-<n>.md`.

1. Spec TOOL-aPunctualDriver-1 takes record 1, in section 6.
2. Spec TOOL-aPunctualDriver-2 takes records 2 and 5 in section 7, and records 3 and 4 in section 4.
3. Spec TOOL-aPunctualDriver-3 takes record 6, in section 4, Files touched.
4. Spec TOOL-aPunctualDriver-4 takes records 7 and 10 in section 4, The list at preflight, and record 8 in section 4, The fast leg.
5. Spec TOOL-aPunctualDriver-5 takes record 9, in section 4, The rule.
6. Each of the five specs takes a rev bump to rev-2, dated 2026-12-23, and keeps its status word: INPROGRESS on spec 4, CLOSED on the
   others. Its revision log gains one entry that names each record it folds by the whole file stem, on one line of the entry and unbroken.
7. A sentence elsewhere in a spec that one of the records makes false is corrected in the same revision, and the entry says so.

### Acceptance

- `python tools/check-spec-tokens.py --spec <path>` exits 0 on each of the five specs.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` exits 0 on each of the five specs.
- `python tools/memory-tree/build_records.py fold <the records of one unit>` exits 3, already folded, for each unit that has records.

### Gates

The spec-token checker and hygiene check 12 over the five specs. No code is written, and no suite runs.

### Non-goals

- No change to a scope item, an acceptance criterion or a design choice beyond what a record's After states.
- Spec TOOL-aPunctualDriver-6. It has no deviation record, and its red-fix record already states what the driver held.
- The count of refusal sites that specs 1, 2 and 3 state. No record changes it.
- No new deviation record, and no edit to the ten that stand.

### Limitations

Write only the five specs. Do not run the build-index renderer; the main loop renders it. Do not commit; the main loop commits.
Pin a measured figure on its own line with an id, a path and line, or (PINNED 2026-12-23).

### Reuse

The records hold the wording, and the shipped code is the source of any name.
