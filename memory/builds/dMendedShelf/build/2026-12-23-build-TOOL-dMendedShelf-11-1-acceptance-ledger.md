# TOOL-dMendedShelf-11 — acceptance ledger

**Serves:** journal TOOL-dMendedShelf-11
**Caused-by:** TOOL-dMendedShelf-11

Observed by the gov-builder pass on node d, 2026-12-23, over base `548d11529f`, reading the
foreign-prefix suite's `WHOLE_RUN` array out of its source, the held log of run 51049694464 at the
`scripts` prefix (its `foreign-prefix parity (every self-test at three prefixes)` step, 59 reds), and
each row's `argv` out of `tools/gate-legs.json`. No gate, suite or bar ran in the pass: the suite's
own reds at the tip are owed to the owner's typed `slow suites:`, and the new arm's RED-first
observation is the main loop's at the close.

**Evidences:** TOOL-dMendedShelf-11
- AC1 — `WHOLE_RUN` — a python probe joining the array to the held log's `an undeclared whole run` rows: 26 held rows, every one declared at the edit, 0 left undeclared; the same probe over the BASE blob `f04fd28f` names all 26 undeclared.
- AC2 — `WHOLE_RUN` — the same probe joins each of the 26 entries to its leg's `argv`: 0 mismatches. 16 `--selftest` reasons sit on rows carrying `--selftest`, 3 `--fixture` reasons on rows carrying `--fixture`, the one `--replay` reason on `runtime hook-cap fixtures`, and the 6 program reasons on rows carrying none of the three, each naming the `*_fixture.py` its argv runs. A copy with the ratchet reason spelled `--selftest` and the graph reason naming another program reds 2 mismatches.
- AC3 — the 33 inherited reds, read from the held log's top-level `FAIL  [scripts]` lines less the 26 own-arm rows, each named by its suite and its owner in the table below; none is this suite's own arm. Their absence at the tip of the 26 own-arm reds is owed to the owner's typed `slow suites:`.

| # | Suite | Held red | Owner |
|---|---|---|---|
| 1 | branch-reconcile selftest | exit 1 | TOOL-dTrueNorth-102 |
| 2 | build-index selftest | exit 1 | TOOL-dTrueNorth-100 |
| 3 | commit-keys selftest | exit 1 | the runtime kit, a sibling build's; no held ask filed |
| 4 | core selftest | exit 1 | the playbook kit; no held ask filed, and no unit of this build claims it |
| 5 | govkit selftest | exit 1 | TOOL-dMendedShelf-4, for TOOL-aLevelledCopy-14 |
| 6 | instruction edits selftest | exit 1 | the playbook kit; no held ask filed, and no unit of this build claims it |
| 7 | instruction units selftest | exit 1 | TOOL-aTetheredBrood-26 and TOOL-dBoundRoles-103 |
| 8 | loop budget fixtures | exit 1 | TOOL-dQuietDisk-46 |
| 9 | loop claim fixtures | exit 1 | TOOL-aTetheredBrood-31 and TOOL-dBoundRoles-99 |
| 10 | loop factories fixtures | exit 1 | the loop kit, a sibling build's; no held ask filed |
| 11 | loop guard fixtures | exit 1 | TOOL-dTrackedAtlas-14 |
| 12 | loop item kind | exit 1 | TOOL-dQuietDisk-45 |
| 13 | loop placement fixtures | exit 1 | TOOL-aTetheredBrood-28 and TOOL-dBoundRoles-101 |
| 14 | loop position fixtures | exit 1 | TOOL-aTetheredBrood-30 and TOOL-dBoundRoles-102 |
| 15 | loop review bounds fixtures | exit 1 | the loop kit, a sibling build's; no held ask filed |
| 16 | loop termination | exit 1 | TOOL-dPlacedRequest-110 |
| 17 | loop transition record | exit 1 | TOOL-aTetheredBrood-27 and TOOL-dBoundRoles-98 |
| 18 | measure-legs selftest | exit 1 | TOOL-dTrueNorth-101 |
| 19 | playbook render selftest | exit 1 | TOOL-dMendedShelf-7, for TOOL-aCarriedStop-6 |
| 20 | policy fixtures | exit 1 | TOOL-dTotalRecall-101 |
| 21 | recall floor arms | exit 1 | TOOL-dGroundRules-100 |
| 22 | record door fixtures | exit 1 | the memory-tree kit, a sibling build's; no held ask filed |
| 23 | review-replay selftest | exit 1 | TOOL-dMendedShelf-8, for DEPL-dBlankedReceipt-7 |
| 24 | runtime selftest | a hang, killed at 3x its 401 s budget (run 51049694464) | the runtime kit, a sibling build's; no held ask filed |
| 25 | runtime workspace fixtures | exit 1 | the runtime kit, a sibling build's; no held ask filed |
| 26 | tags bundle selftest | exit 1 | TOOL-aTetheredBrood-33 and TOOL-dBoundRoles-104 |
| 27 | tier2-review self-test | exit 1 | TOOL-dMendedShelf-10, for TOOL-aTetheredBrood-32 and TOOL-dBoundRoles-105 |
| 28 | unattended brief-recorded selftest | exit 1 | TOOL-dTrackedAtlas-15 |
| 29 | unattended gate selftest shard 1/8 | exit 1 | TOOL-aLevelledCopy-22 |
| 30 | unattended kit gate | exit 1 | TOOL-aMeasuredDrag-13 |
| 31 | unattended pass-order selftest | exit 1 | TOOL-dTrackedAtlas-16 |
| 32 | unattended runlog-writer selftest | exit 1 | TOOL-dCalibratedLens-55 |
| 33 | upgrade-walk | exit 2 | TOOL-dMendedShelf-5, for TOOL-dCalibratedLens-52 |

The owner column names the open held ask that files the suite's red, read from `memory/backlog/` by
the phrase `held red: suite <name>`, or the unit of this build whose spec closes it. Eight suites
match no open ask: rows 3, 4, 6, 10, 15, 22, 24 and 25. Rows 4 and 6 are in the playbook kit, which
this build's brief lists, and no unit of this build claims them.
