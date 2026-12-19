# Run record

**Serves:** log KICK-dReboundCard-1..5
**Caused-by:** KICK-dReboundCard-1

Rendered from the run model by the runlog kit's `record` command. Every value below is drawn from a closed schema, so no line carries free text. Re-render it rather than edit it.

## Summary

- run-state: memory/builds/dReboundCard/RUN.md
- run: 1 of 1
- start: 325e112efd9f22911768500a4379e66d1120a892
- phase: LANDING
- terminal: no
- window: 2026-12-14T14:13:27Z to 2026-12-19T22:15:01Z
- window opened by: git
- window closed by: last-activity
- duration: 460894s · DERIVED from the window
- own commits: 0
- last own commit: -
- merged: -
- units served: 5
- sources present: 7 of 7
- owner turns: launch 1 · pre-run 0 · in-window 2 · post-close 0
- usage main: requests 599 · in 1198 · out 337524 · cache-read 186693508 · cache-write 1929023
- usage agent: requests 695 · in 1442 · out 518541 · cache-read 77870802 · cache-write 1982303
- usage workflow: requests 121 · in 246 · out 96627 · cache-read 5351897 · cache-write 659653
- attributed calls: 1126 of 1438
- values withheld: 0
- commitment: sha256 63976f3804f6694c9d765ca9a9ba6f631c5cfa2fc425f3e8ee3a71c1dc095373 · lines 467

## Timeline

- events: 16 · shown 16 · elided 0
- withheld rows: verb 198 · push 32 · push-refused 0 · gate 8 · compact 4 · limit 175 · idle 2 · workflow 1

| UTC | source | event | value | phase | rc | more |
|---|---|---|---|---|---|---|
| 2026-12-14T14:13:27Z | run-state | phase | 8eb206180fa1 | RUNNING | - | - |
| 2026-12-14T14:55:31Z | run-state | brief | KICK-dReboundCard-1 | - | - | - |
| 2026-12-14T14:57:45Z | run-state | dispatch | KICK-dReboundCard-1 | - | - | - |
| 2026-12-14T15:23:15Z | run-state | brief | KICK-dReboundCard-2 | - | - | - |
| 2026-12-14T15:26:43Z | run-state | dispatch | KICK-dReboundCard-2 | - | - | - |
| 2026-12-14T16:17:47Z | run-state | brief | KICK-dReboundCard-3 | - | - | - |
| 2026-12-14T16:20:26Z | run-state | dispatch | KICK-dReboundCard-3 | - | - | - |
| 2026-12-14T17:12:28Z | run-state | brief | KICK-dReboundCard-4 | - | - | - |
| 2026-12-14T17:16:31Z | run-state | dispatch | KICK-dReboundCard-4 | - | - | - |
| 2026-12-14T18:51:17Z | run-state | brief | KICK-dReboundCard-5 | - | - | - |
| 2026-12-14T18:56:13Z | run-state | dispatch | KICK-dReboundCard-5 | - | - | - |
| 2026-12-14T19:38:11Z | run-state | dispatch | KICK-dReboundCard-5 | - | - | - |
| 2026-12-14T20:10:00Z | run-state | phase | 885a8a003347 | VERIFYING | - | - |
| 2026-12-19T08:46:39Z | run-state | phase | 33b28fec2071 | HELD | - | - |
| 2026-12-19T19:47:58Z | run-state | phase | 25394f5ebf7b | VERIFYING | - | - |
| 2026-12-19T22:15:01Z | run-state | phase | 25394f5ebf7b | LANDING | - | - |

## Units

- units: 5 · shown 5 · aggregated no

| order | unit | status | commits | dispatched | briefed | built |
|---|---|---|---|---|---|---|
| 1 | KICK-dReboundCard-1 | CLOSED | 0 | 1 | 1 | - |
| 2 | KICK-dReboundCard-2 | CLOSED | 0 | 1 | 1 | - |
| 3 | KICK-dReboundCard-3 | CLOSED | 0 | 1 | 1 | - |
| 4 | KICK-dReboundCard-4 | CLOSED | 0 | 1 | 1 | - |
| 5 | KICK-dReboundCard-5 | CLOSED | 0 | 2 | 1 | - |

## Decisions

- entries: 2 · shown 2 · aggregated no
- trailer near-misses: 0
- decision-log rows the owner's: 0
- spec marks: owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 0
- excluded rows: proposal 0 · rescope 0 · dispatch 6 · review 1 · brief 5 · hold 1 · resume 1 · refusal 0 · fix-pass 0 · fix-of 0
- review rounds: 1 · shown 1 · aggregated no

| # | source | entries |
|---|---|---|
| 1 | decision | 1 |
| 2 | abort | 0 |
| 3 | override | 0 |
| 4 | waiver | 0 |
| 5 | handoff | 1 |
| 6 | rescope-retire | 0 |
| 7 | rescope-supersede | 0 |
| 8 | rescope-defer | 0 |
| 9 | review | 0 |
| 10 | trailer | 0 |
| 11 | spec-mark | 0 |
| 12 | decision-log | 0 |
| 13 | ledger | 0 |

| # | source | ref | verdict |
|---|---|---|---|
| 1 | decision | memory/builds/dReboundCard/RUN.md:73 | - |
| 2 | handoff | memory/builds/dReboundCard/RUN.md:75 | - |

| # | UTC | verdict | blockers | exit |
|---|---|---|---|---|
| 1 | 2026-12-14T18:13:42Z | CLEAN WITH FIXES | 0 | CONVERGED |

## Conformance

- items: 5 · shown 5 · aggregated no

| # | item | unit | state |
|---|---|---|---|
| 1 | brief-before-build | - | UNJUDGEABLE |
| 2 | phases-walked | - | UNMET |
| 3 | green-at-close | - | MET |
| 4 | keepalive-reaped | - | MET |
| 5 | review-exited | - | MET |

## Anomalies

- anomalies: 21 · shown 0 · aggregated yes

| # | kind | subclass | count |
|---|---|---|---|
| 1 | no-progress | - | 1 |
| 2 | out-of-band-edit | - | 5 |
| 3 | refusal-loop | - | 1 |
| 4 | killed-verb | - | 3 |
| 5 | destructive-git | - | 7 |
| 6 | idle-gap | - | 2 |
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
| 2 | driver | present | 395 | 0 |
| 3 | gates | present | 8 | 0 |
| 4 | pushes | present | 32 | 0 |
| 5 | git | present | - | - |
| 6 | transcripts | present | - | - |
| 7 | build-folder | present | - | - |

## Data

```json
{"schema":1,"sections":{
"Summary":{"facts":{"run-state":"memory/builds/dReboundCard/RUN.md","run":"1 of 1","start":"325e112efd9f22911768500a4379e66d1120a892","phase":"LANDING","terminal":"no","window":"2026-12-14T14:13:27Z to 2026-12-19T22:15:01Z","window opened by":"git","window closed by":"last-activity","duration":"460894s · DERIVED from the window","own commits":"0","last own commit":"-","merged":"-","units served":"5","sources present":"7 of 7","owner turns":"launch 1 · pre-run 0 · in-window 2 · post-close 0","usage main":"requests 599 · in 1198 · out 337524 · cache-read 186693508 · cache-write 1929023","usage agent":"requests 695 · in 1442 · out 518541 · cache-read 77870802 · cache-write 1982303","usage workflow":"requests 121 · in 246 · out 96627 · cache-read 5351897 · cache-write 659653","attributed calls":"1126 of 1438","values withheld":"0","commitment":"sha256 63976f3804f6694c9d765ca9a9ba6f631c5cfa2fc425f3e8ee3a71c1dc095373 · lines 467"},"tables":[]},
"Timeline":{"facts":{"events":"16 · shown 16 · elided 0","withheld rows":"verb 198 · push 32 · push-refused 0 · gate 8 · compact 4 · limit 175 · idle 2 · workflow 1"},"tables":[{"name":"events","header":["UTC","source","event","value","phase","rc","more"],"rows":[
["2026-12-14T14:13:27Z","run-state","phase","8eb206180fa1","RUNNING","-","-"],
["2026-12-14T14:55:31Z","run-state","brief","KICK-dReboundCard-1","-","-","-"],
["2026-12-14T14:57:45Z","run-state","dispatch","KICK-dReboundCard-1","-","-","-"],
["2026-12-14T15:23:15Z","run-state","brief","KICK-dReboundCard-2","-","-","-"],
["2026-12-14T15:26:43Z","run-state","dispatch","KICK-dReboundCard-2","-","-","-"],
["2026-12-14T16:17:47Z","run-state","brief","KICK-dReboundCard-3","-","-","-"],
["2026-12-14T16:20:26Z","run-state","dispatch","KICK-dReboundCard-3","-","-","-"],
["2026-12-14T17:12:28Z","run-state","brief","KICK-dReboundCard-4","-","-","-"],
["2026-12-14T17:16:31Z","run-state","dispatch","KICK-dReboundCard-4","-","-","-"],
["2026-12-14T18:51:17Z","run-state","brief","KICK-dReboundCard-5","-","-","-"],
["2026-12-14T18:56:13Z","run-state","dispatch","KICK-dReboundCard-5","-","-","-"],
["2026-12-14T19:38:11Z","run-state","dispatch","KICK-dReboundCard-5","-","-","-"],
["2026-12-14T20:10:00Z","run-state","phase","885a8a003347","VERIFYING","-","-"],
["2026-12-19T08:46:39Z","run-state","phase","33b28fec2071","HELD","-","-"],
["2026-12-19T19:47:58Z","run-state","phase","25394f5ebf7b","VERIFYING","-","-"],
["2026-12-19T22:15:01Z","run-state","phase","25394f5ebf7b","LANDING","-","-"]]}]},
"Units":{"facts":{"units":"5 · shown 5 · aggregated no"},"tables":[{"name":"units","header":["order","unit","status","commits","dispatched","briefed","built"],"rows":[
["1","KICK-dReboundCard-1","CLOSED","0","1","1","-"],
["2","KICK-dReboundCard-2","CLOSED","0","1","1","-"],
["3","KICK-dReboundCard-3","CLOSED","0","1","1","-"],
["4","KICK-dReboundCard-4","CLOSED","0","1","1","-"],
["5","KICK-dReboundCard-5","CLOSED","0","2","1","-"]]}]},
"Decisions":{"facts":{"entries":"2 · shown 2 · aggregated no","trailer near-misses":"0","decision-log rows the owner's":"0","spec marks":"owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 0","excluded rows":"proposal 0 · rescope 0 · dispatch 6 · review 1 · brief 5 · hold 1 · resume 1 · refusal 0 · fix-pass 0 · fix-of 0","review rounds":"1 · shown 1 · aggregated no"},"tables":[{"name":"by-source","header":["#","source","entries"],"rows":[
["1","decision","1"],
["2","abort","0"],
["3","override","0"],
["4","waiver","0"],
["5","handoff","1"],
["6","rescope-retire","0"],
["7","rescope-supersede","0"],
["8","rescope-defer","0"],
["9","review","0"],
["10","trailer","0"],
["11","spec-mark","0"],
["12","decision-log","0"],
["13","ledger","0"]]},
{"name":"entries","header":["#","source","ref","verdict"],"rows":[
["1","decision","memory/builds/dReboundCard/RUN.md:73","-"],
["2","handoff","memory/builds/dReboundCard/RUN.md:75","-"]]},
{"name":"rounds","header":["#","UTC","verdict","blockers","exit"],"rows":[
["1","2026-12-14T18:13:42Z","CLEAN WITH FIXES","0","CONVERGED"]]}]},
"Conformance":{"facts":{"items":"5 · shown 5 · aggregated no"},"tables":[{"name":"items","header":["#","item","unit","state"],"rows":[
["1","brief-before-build","-","UNJUDGEABLE"],
["2","phases-walked","-","UNMET"],
["3","green-at-close","-","MET"],
["4","keepalive-reaped","-","MET"],
["5","review-exited","-","MET"]]}]},
"Anomalies":{"facts":{"anomalies":"21 · shown 0 · aggregated yes"},"tables":[{"name":"by-kind","header":["#","kind","subclass","count"],"rows":[
["1","no-progress","-","1"],
["2","out-of-band-edit","-","5"],
["3","refusal-loop","-","1"],
["4","killed-verb","-","3"],
["5","destructive-git","-","7"],
["6","idle-gap","-","2"],
["7","multi-run-session","-","2"]]}]},
"Coverage":{"facts":{"journal starts":"1 joined of 1 record-creating","unjoined starts":"0","sessions":"1 named · 1 extracted","idle gaps":"judged yes · near an owner turn 2","anomaly kinds":"judged 12 of 12"},"tables":[{"name":"sources","header":["#","source","state","lines","bad"],"rows":[
["1","run-state","present","-","-"],
["2","driver","present","395","0"],
["3","gates","present","8","0"],
["4","pushes","present","32","0"],
["5","git","present","-","-"],
["6","transcripts","present","-","-"],
["7","build-folder","present","-","-"]]}]}}}
```
