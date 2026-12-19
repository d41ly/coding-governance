# Run record

**Serves:** log DEPL-dBlankedReceipt-1..6
**Caused-by:** DEPL-dBlankedReceipt-1

Rendered from the run model by the runlog kit's `record` command. Every value below is drawn from a closed schema, so no line carries free text. Re-render it rather than edit it.

## Summary

- run-state: memory/builds/dBlankedReceipt/RUN.md
- run: 1 of 1
- start: ecf0239f8a86e2ea9feb08c563e4103bdbac5a47
- phase: LANDING
- terminal: no
- window: 2026-12-14T14:43:34Z to 2026-12-19T17:33:40Z
- window opened by: git
- window closed by: last-activity
- duration: 442206s · DERIVED from the window
- own commits: 0
- last own commit: -
- merged: -
- units served: 6
- sources present: 7 of 7
- owner turns: launch 1 · pre-run 0 · in-window 5 · post-close 0
- usage main: requests 801 · in 1602 · out 532431 · cache-read 242262564 · cache-write 3097554
- usage agent: requests 477 · in 1016 · out 501802 · cache-read 50082408 · cache-write 2158245
- usage workflow: requests 1047 · in 2110 · out 738141 · cache-read 104546792 · cache-write 3994743
- attributed calls: 1852 of 2471
- values withheld: 0
- commitment: sha256 a9a512995b8f671c40ab4d04b8b419a3fb485a3484fa24352a4481c4844bfa0e · lines 629

## Timeline

- events: 27 · shown 27 · elided 0
- withheld rows: verb 280 · push 29 · push-refused 0 · gate 11 · compact 5 · limit 1 · idle 4 · workflow 13

| UTC | source | event | value | phase | rc | more |
|---|---|---|---|---|---|---|
| 2026-12-14T14:43:34Z | run-state | phase | 2a194c4b1c49 | RUNNING | - | - |
| 2026-12-14T14:46:46Z | run-state | phase | 6d4c540863e9 | SPECCING | - | - |
| 2026-12-14T15:12:41Z | run-state | brief | DEPL-dBlankedReceipt-1 | - | - | - |
| 2026-12-14T15:15:59Z | run-state | dispatch | DEPL-dBlankedReceipt-1 | - | - | - |
| 2026-12-14T15:16:46Z | run-state | phase | 99e630970d8c | BUILDING | - | - |
| 2026-12-14T15:36:24Z | run-state | dispatch | DEPL-dBlankedReceipt-1 | - | - | - |
| 2026-12-14T15:38:51Z | run-state | dispatch | DEPL-dBlankedReceipt-1 | - | - | - |
| 2026-12-14T16:09:27Z | run-state | brief | DEPL-dBlankedReceipt-2 | - | - | - |
| 2026-12-14T16:12:18Z | run-state | dispatch | DEPL-dBlankedReceipt-2 | - | - | - |
| 2026-12-14T16:22:05Z | run-state | dispatch | DEPL-dBlankedReceipt-2 | - | - | - |
| 2026-12-14T16:25:31Z | run-state | dispatch | DEPL-dBlankedReceipt-2 | - | - | - |
| 2026-12-14T17:52:06Z | run-state | brief | DEPL-dBlankedReceipt-3 | - | - | - |
| 2026-12-14T17:56:31Z | run-state | dispatch | DEPL-dBlankedReceipt-3 | - | - | - |
| 2026-12-14T18:16:25Z | run-state | dispatch | DEPL-dBlankedReceipt-3 | - | - | - |
| 2026-12-14T18:21:59Z | run-state | dispatch | DEPL-dBlankedReceipt-3 | - | - | - |
| 2026-12-14T18:52:49Z | run-state | brief | DEPL-dBlankedReceipt-4 | - | - | - |
| 2026-12-14T18:58:10Z | run-state | dispatch | DEPL-dBlankedReceipt-4 | - | - | - |
| 2026-12-14T19:21:54Z | run-state | dispatch | DEPL-dBlankedReceipt-4 | - | - | - |
| 2026-12-14T20:09:32Z | run-state | dispatch | DEPL-dBlankedReceipt-4 | - | - | - |
| 2026-12-14T20:36:33Z | run-state | phase | d47f719e55f9 | VERIFYING | - | - |
| 2026-12-19T09:14:26Z | run-state | brief | DEPL-dBlankedReceipt-5 | - | - | - |
| 2026-12-19T09:18:05Z | run-state | dispatch | DEPL-dBlankedReceipt-5 | - | - | - |
| 2026-12-19T09:18:53Z | run-state | phase | 4ee5c6d1e5fb | BUILDING | - | - |
| 2026-12-19T10:24:53Z | run-state | brief | DEPL-dBlankedReceipt-6 | - | - | - |
| 2026-12-19T10:28:28Z | run-state | dispatch | DEPL-dBlankedReceipt-6 | - | - | - |
| 2026-12-19T13:34:27Z | run-state | phase | 3c6d12db1758 | VERIFYING | - | - |
| 2026-12-19T17:33:40Z | run-state | phase | 3c6d12db1758 | LANDING | - | - |

## Units

- units: 6 · shown 6 · aggregated no

| order | unit | status | commits | dispatched | briefed | built |
|---|---|---|---|---|---|---|
| 1 | DEPL-dBlankedReceipt-1 | CLOSED | 0 | 3 | 1 | - |
| 2 | DEPL-dBlankedReceipt-2 | CLOSED | 0 | 3 | 1 | - |
| 3 | DEPL-dBlankedReceipt-3 | CLOSED | 0 | 3 | 1 | - |
| 4 | DEPL-dBlankedReceipt-4 | CLOSED | 0 | 3 | 1 | - |
| 5 | DEPL-dBlankedReceipt-5 | CLOSED | 0 | 1 | 1 | - |
| 6 | DEPL-dBlankedReceipt-6 | CLOSED | 0 | 1 | 1 | - |

## Decisions

- entries: 6 · shown 6 · aggregated no
- trailer near-misses: 0
- decision-log rows the owner's: 0
- spec marks: owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 2
- excluded rows: proposal 0 · rescope 4 · dispatch 14 · review 2 · brief 6 · hold 1 · resume 2 · refusal 0 · fix-pass 0 · fix-of 0
- review rounds: 2 · shown 2 · aggregated no

| # | source | entries |
|---|---|---|
| 1 | decision | 3 |
| 2 | abort | 0 |
| 3 | override | 0 |
| 4 | waiver | 0 |
| 5 | handoff | 1 |
| 6 | rescope-retire | 0 |
| 7 | rescope-supersede | 0 |
| 8 | rescope-defer | 0 |
| 9 | review | 0 |
| 10 | trailer | 0 |
| 11 | spec-mark | 2 |
| 12 | decision-log | 0 |
| 13 | ledger | 0 |

| # | source | ref | verdict |
|---|---|---|---|
| 1 | decision | memory/builds/dBlankedReceipt/RUN.md:94 | - |
| 2 | decision | memory/builds/dBlankedReceipt/RUN.md:96 | - |
| 3 | handoff | memory/builds/dBlankedReceipt/RUN.md:98 | - |
| 4 | decision | memory/builds/dBlankedReceipt/RUN.md:119 | - |
| 5 | spec-mark | memory/builds/dBlankedReceipt/spec/2026-12-14-spec-DEPL-dBlankedReceipt-1.md | - |
| 6 | spec-mark | memory/builds/dBlankedReceipt/spec/2026-12-19-spec-DEPL-dBlankedReceipt-5.md | - |

| # | UTC | verdict | blockers | exit |
|---|---|---|---|---|
| 1 | 2026-12-14T17:23:53Z | CLEAN WITH FIXES | 0 | - |
| 2 | 2026-12-14T18:29:56Z | CLEAN WITH FIXES | 0 | CONVERGED |

## Conformance

- items: 5 · shown 5 · aggregated no

| # | item | unit | state |
|---|---|---|---|
| 1 | brief-before-build | - | UNJUDGEABLE |
| 2 | phases-walked | - | MET |
| 3 | green-at-close | - | MET |
| 4 | keepalive-reaped | - | MET |
| 5 | review-exited | - | MET |

## Anomalies

- anomalies: 27 · shown 0 · aggregated yes

| # | kind | subclass | count |
|---|---|---|---|
| 1 | no-progress | - | 1 |
| 2 | out-of-band-edit | - | 10 |
| 3 | refusal-loop | - | 1 |
| 4 | killed-verb | - | 2 |
| 5 | destructive-git | - | 7 |
| 6 | idle-gap | - | 4 |
| 7 | multi-run-session | - | 2 |

## Coverage

- journal starts: 1 joined of 1 record-creating
- unjoined starts: 0
- sessions: 1 named · 1 extracted
- idle gaps: judged yes · near an owner turn 2
- anomaly kinds: judged 12 of 12

| # | source | state | lines | bad |
|---|---|---|---|---|
| 1 | run-state | present | - | - |
| 2 | driver | present | 560 | 0 |
| 3 | gates | present | 11 | 0 |
| 4 | pushes | present | 29 | 0 |
| 5 | git | present | - | - |
| 6 | transcripts | present | - | - |
| 7 | build-folder | present | - | - |

## Data

```json
{"schema":1,"sections":{
"Summary":{"facts":{"run-state":"memory/builds/dBlankedReceipt/RUN.md","run":"1 of 1","start":"ecf0239f8a86e2ea9feb08c563e4103bdbac5a47","phase":"LANDING","terminal":"no","window":"2026-12-14T14:43:34Z to 2026-12-19T17:33:40Z","window opened by":"git","window closed by":"last-activity","duration":"442206s · DERIVED from the window","own commits":"0","last own commit":"-","merged":"-","units served":"6","sources present":"7 of 7","owner turns":"launch 1 · pre-run 0 · in-window 5 · post-close 0","usage main":"requests 801 · in 1602 · out 532431 · cache-read 242262564 · cache-write 3097554","usage agent":"requests 477 · in 1016 · out 501802 · cache-read 50082408 · cache-write 2158245","usage workflow":"requests 1047 · in 2110 · out 738141 · cache-read 104546792 · cache-write 3994743","attributed calls":"1852 of 2471","values withheld":"0","commitment":"sha256 a9a512995b8f671c40ab4d04b8b419a3fb485a3484fa24352a4481c4844bfa0e · lines 629"},"tables":[]},
"Timeline":{"facts":{"events":"27 · shown 27 · elided 0","withheld rows":"verb 280 · push 29 · push-refused 0 · gate 11 · compact 5 · limit 1 · idle 4 · workflow 13"},"tables":[{"name":"events","header":["UTC","source","event","value","phase","rc","more"],"rows":[
["2026-12-14T14:43:34Z","run-state","phase","2a194c4b1c49","RUNNING","-","-"],
["2026-12-14T14:46:46Z","run-state","phase","6d4c540863e9","SPECCING","-","-"],
["2026-12-14T15:12:41Z","run-state","brief","DEPL-dBlankedReceipt-1","-","-","-"],
["2026-12-14T15:15:59Z","run-state","dispatch","DEPL-dBlankedReceipt-1","-","-","-"],
["2026-12-14T15:16:46Z","run-state","phase","99e630970d8c","BUILDING","-","-"],
["2026-12-14T15:36:24Z","run-state","dispatch","DEPL-dBlankedReceipt-1","-","-","-"],
["2026-12-14T15:38:51Z","run-state","dispatch","DEPL-dBlankedReceipt-1","-","-","-"],
["2026-12-14T16:09:27Z","run-state","brief","DEPL-dBlankedReceipt-2","-","-","-"],
["2026-12-14T16:12:18Z","run-state","dispatch","DEPL-dBlankedReceipt-2","-","-","-"],
["2026-12-14T16:22:05Z","run-state","dispatch","DEPL-dBlankedReceipt-2","-","-","-"],
["2026-12-14T16:25:31Z","run-state","dispatch","DEPL-dBlankedReceipt-2","-","-","-"],
["2026-12-14T17:52:06Z","run-state","brief","DEPL-dBlankedReceipt-3","-","-","-"],
["2026-12-14T17:56:31Z","run-state","dispatch","DEPL-dBlankedReceipt-3","-","-","-"],
["2026-12-14T18:16:25Z","run-state","dispatch","DEPL-dBlankedReceipt-3","-","-","-"],
["2026-12-14T18:21:59Z","run-state","dispatch","DEPL-dBlankedReceipt-3","-","-","-"],
["2026-12-14T18:52:49Z","run-state","brief","DEPL-dBlankedReceipt-4","-","-","-"],
["2026-12-14T18:58:10Z","run-state","dispatch","DEPL-dBlankedReceipt-4","-","-","-"],
["2026-12-14T19:21:54Z","run-state","dispatch","DEPL-dBlankedReceipt-4","-","-","-"],
["2026-12-14T20:09:32Z","run-state","dispatch","DEPL-dBlankedReceipt-4","-","-","-"],
["2026-12-14T20:36:33Z","run-state","phase","d47f719e55f9","VERIFYING","-","-"],
["2026-12-19T09:14:26Z","run-state","brief","DEPL-dBlankedReceipt-5","-","-","-"],
["2026-12-19T09:18:05Z","run-state","dispatch","DEPL-dBlankedReceipt-5","-","-","-"],
["2026-12-19T09:18:53Z","run-state","phase","4ee5c6d1e5fb","BUILDING","-","-"],
["2026-12-19T10:24:53Z","run-state","brief","DEPL-dBlankedReceipt-6","-","-","-"],
["2026-12-19T10:28:28Z","run-state","dispatch","DEPL-dBlankedReceipt-6","-","-","-"],
["2026-12-19T13:34:27Z","run-state","phase","3c6d12db1758","VERIFYING","-","-"],
["2026-12-19T17:33:40Z","run-state","phase","3c6d12db1758","LANDING","-","-"]]}]},
"Units":{"facts":{"units":"6 · shown 6 · aggregated no"},"tables":[{"name":"units","header":["order","unit","status","commits","dispatched","briefed","built"],"rows":[
["1","DEPL-dBlankedReceipt-1","CLOSED","0","3","1","-"],
["2","DEPL-dBlankedReceipt-2","CLOSED","0","3","1","-"],
["3","DEPL-dBlankedReceipt-3","CLOSED","0","3","1","-"],
["4","DEPL-dBlankedReceipt-4","CLOSED","0","3","1","-"],
["5","DEPL-dBlankedReceipt-5","CLOSED","0","1","1","-"],
["6","DEPL-dBlankedReceipt-6","CLOSED","0","1","1","-"]]}]},
"Decisions":{"facts":{"entries":"6 · shown 6 · aggregated no","trailer near-misses":"0","decision-log rows the owner's":"0","spec marks":"owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 2","excluded rows":"proposal 0 · rescope 4 · dispatch 14 · review 2 · brief 6 · hold 1 · resume 2 · refusal 0 · fix-pass 0 · fix-of 0","review rounds":"2 · shown 2 · aggregated no"},"tables":[{"name":"by-source","header":["#","source","entries"],"rows":[
["1","decision","3"],
["2","abort","0"],
["3","override","0"],
["4","waiver","0"],
["5","handoff","1"],
["6","rescope-retire","0"],
["7","rescope-supersede","0"],
["8","rescope-defer","0"],
["9","review","0"],
["10","trailer","0"],
["11","spec-mark","2"],
["12","decision-log","0"],
["13","ledger","0"]]},
{"name":"entries","header":["#","source","ref","verdict"],"rows":[
["1","decision","memory/builds/dBlankedReceipt/RUN.md:94","-"],
["2","decision","memory/builds/dBlankedReceipt/RUN.md:96","-"],
["3","handoff","memory/builds/dBlankedReceipt/RUN.md:98","-"],
["4","decision","memory/builds/dBlankedReceipt/RUN.md:119","-"],
["5","spec-mark","memory/builds/dBlankedReceipt/spec/2026-12-14-spec-DEPL-dBlankedReceipt-1.md","-"],
["6","spec-mark","memory/builds/dBlankedReceipt/spec/2026-12-19-spec-DEPL-dBlankedReceipt-5.md","-"]]},
{"name":"rounds","header":["#","UTC","verdict","blockers","exit"],"rows":[
["1","2026-12-14T17:23:53Z","CLEAN WITH FIXES","0","-"],
["2","2026-12-14T18:29:56Z","CLEAN WITH FIXES","0","CONVERGED"]]}]},
"Conformance":{"facts":{"items":"5 · shown 5 · aggregated no"},"tables":[{"name":"items","header":["#","item","unit","state"],"rows":[
["1","brief-before-build","-","UNJUDGEABLE"],
["2","phases-walked","-","MET"],
["3","green-at-close","-","MET"],
["4","keepalive-reaped","-","MET"],
["5","review-exited","-","MET"]]}]},
"Anomalies":{"facts":{"anomalies":"27 · shown 0 · aggregated yes"},"tables":[{"name":"by-kind","header":["#","kind","subclass","count"],"rows":[
["1","no-progress","-","1"],
["2","out-of-band-edit","-","10"],
["3","refusal-loop","-","1"],
["4","killed-verb","-","2"],
["5","destructive-git","-","7"],
["6","idle-gap","-","4"],
["7","multi-run-session","-","2"]]}]},
"Coverage":{"facts":{"journal starts":"1 joined of 1 record-creating","unjoined starts":"0","sessions":"1 named · 1 extracted","idle gaps":"judged yes · near an owner turn 2","anomaly kinds":"judged 12 of 12"},"tables":[{"name":"sources","header":["#","source","state","lines","bad"],"rows":[
["1","run-state","present","-","-"],
["2","driver","present","560","0"],
["3","gates","present","11","0"],
["4","pushes","present","29","0"],
["5","git","present","-","-"],
["6","transcripts","present","-","-"],
["7","build-folder","present","-","-"]]}]}}}
```
