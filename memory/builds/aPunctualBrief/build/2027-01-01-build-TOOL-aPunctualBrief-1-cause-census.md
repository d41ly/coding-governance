# Why a brief row is missing or late — every exception counted, and each fix replayed

**Serves:** research TOOL-aPunctualBrief-1 TOOL-aPunctualBrief-2 TOOL-aPunctualBrief-3
**Caused-by:** TOOL-aPunctualBrief-1

Read on 2027-01-01 at `c19b841698`. The instrument is `2027-01-01-build-TOOL-aPunctualBrief-1-replay.py` beside this record.
Its population agrees with the leg's own line: 2133 graded CLOSED units, 131 of them violations, and the waiver list
`memory/project/brief-recorded-waiver.txt` holds exactly those 131.

## The causes

| Cause | Units | Which |
|---|---|---|
| late | 84 | aLevelledCopy DEPL-aLevelledCopy-1, 1, 2, 3, 7, 8, 9 · aTetheredBrood 11, 12, 13 · dFairHearing 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 16, 17, 18, 20, 21, 22, 23, 25, 27, 30, 32, 37, 39 · dOwnedPocket 1, 2 · dReboundCard KICK-dReboundCard-1, KICK-dReboundCard-2, KICK-dReboundCard-3, KICK-dReboundCard-4 · dWellOiledMachine 6, 49, 52, 53, 54, 61, 72, 74, 83, 84, 85, 89, 90, 93, 94, 96, 97, 965, 970, 971, 972, 974, 978, 979, 980, 993, 997, 998, 999, 1000, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010, 1011, 1012, 1013 |
| never | 33 | aHalvedInstall DEPL-aHalvedInstall-5 · aHomedAnchor 1, 2, 3, 4, 5, 6, 7 · aRepatriatedFork 44 · aTetheredBrood 46 · dBoundRoles 110, 111 · dEarlyRed 8, 9, 10, 12, 13 · dLinkedLibrary 2, 3, 9, 10, 37, 47, 51, 63, 71, 72, 73, 76, 77, 78, 117 · dWellOiledMachine 1019 |
| misread | 7 | aMendedFleet 39 · aRepatriatedFork 46 · dEarlyVerdict 1 · dGroundRules 86 · dLinkedLibrary 1 · dQuietDisk 11 · dWellOiledMachine 10 |
| after | 5 | aFrugalTurnstile 2, 3, 5 · aNamedLanding 3 · dPlacedRequest 100 |
| edited | 2 | dLinkedLibrary 8, 116 |

- **late** — the row was written before the build commit and its brief joins at that commit, but the commit left `RUN.md` out.
  Two of them, dFairHearing 13 and 16, carried an older hash at the commit and the fresh row came late.
- **never** — no row names the unit in `RUN.md` or in any retired record. The verb was not called.
- **misread** — the leg read a spec or records commit as the build commit. Six have a later commit trailered
  `Pass: <unit>` that carries the row. The seventh, aRepatriatedFork 46, was built before its commits carried the trailer.
- **after** — the row was written after the build commit.
- **edited** — the brief changed after its row was hashed, and no new row was written.

## How one row was lost, step by step

`TOOL-aStraightErrand-8` is the case the owner met. Its branch is not on `origin/main`, so it is outside the 131. Read from
that session's transcript on node a:

1. 06:16Z to 06:21Z: the main loop ran `--dispatch` and `--brief`, which staged `RUN.md`, and spawned the builder with no
   records commit in between. The verbs guide asks for that commit; nothing enforces it.
2. The builder's work order told it that the index "already held RUN.md, staged and not this unit's". Its role text
   tells every builder to stage its own paths by name.
3. 06:28:11Z: the builder ran `git restore --staged` on `RUN.md`, and committed at 06:29:07Z. It staged the file again after.

So nobody slipped. The verb leaves its row for somebody else's commit to carry, and the role that makes that commit is told
not to carry other people's files. aLevelledCopy, aTetheredBrood and dFairHearing record the same instruction in their own
waiver reasons. That one contradiction is the cause of the 84 late rows.

The 33 never-written rows have a second cause. The harness child's prompt orders `--brief`, but a builder spawned directly, or a unit
built inline, gets no such order from anything, and nothing asks before the work starts.

## What the row proves that nothing else does

| Record | What it shows | What it does not |
|---|---|---|
| the prompt file | the words | which unit was built from them, or that anyone was handed them |
| the `dispatch` row | the unit and its write set | the instructions |
| the rendered work order | what one builder was sent | it is rendered after the records commit, so it reaches history with or after the build; the harness route writes none |
| the `brief` row | this unit, this file at these bytes, at this time, in the run's own record | that the text was any good |

The row is the only join from a diff to the instructions behind it that every route makes. It is kept.

## The candidates, replayed

Each was replayed over the 131 and over the units that pass. 1549 passing units and 126 of the 131 have a commit trailered
`Pass: <unit>`, so the commit-time candidate can only be judged on those.

| Candidate | Exceptions it settles or would have stopped | Passing units it would refuse | Verdict |
|---|---|---|---|
| A. the commit check refuses a pass commit whose own tree has no joining row | 120 of 126; the other 6 are the misreads, which carry their row | 0 of 1549 | taken |
| B. no work order until the row is committed at HEAD | all 33 never-written and every late one, at the spawn | none by rule; in December 83 of 359 passing units had the row only staged, and would owe a records commit first | taken: the guide already orders that commit |
| C. the leg takes a row stamped before the build commit, committed later, whose file joins at the build commit | 84 | 0 | taken |
| D. the leg reads the `Pass: <unit>` commit where its pick wrote nothing outside the memory tree | 6 | 0 | taken |
| E. the leg takes any later row that joins | 84 and 4 more | 0 | lost: it passes a row typed after the fact, so a run that forgot could write one at the close |
| F. the leg takes a committed rendered work order in place of the row | 2 of the 33 never-written | 0 | lost: 2 units (PINNED 2027-01-01), and it needs a second proof grammar |
| G. `--brief` commits its own row | the late ones | 0 | lost: a hooked commit per unit beside the records commit that already exists, and the never-called case stays open |

C and D together settle 90 of the 131. The 41 that remain are the never-written, the after, the edited and aRepatriatedFork 46.

## Corrected by the spec writer

The zero in row A covers one commit per unit: the first that carries `Pass: <unit>` and writes a product path. Asked of every
trailered commit under a live record, the same rule admits 2103 and refuses 175. Of those, 136 belong to the exceptions and 39 to
units that pass today: 34 records-only closes (PINNED 2027-01-01), which the method now makes with no trailer, and 5 later passes whose brief had
changed since its row. Each would have been repaired in seconds. Candidate A stands, and the spec of unit 1 carries the figures.
