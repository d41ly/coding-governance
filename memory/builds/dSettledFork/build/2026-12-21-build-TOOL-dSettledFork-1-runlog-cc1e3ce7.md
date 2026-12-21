# Run record

**Serves:** log TOOL-dSettledFork-1..8
**Caused-by:** TOOL-dSettledFork-1

Rendered from the run model by the runlog kit's `record` command. Every value below is drawn from a closed schema, so no line carries free text. Re-render it rather than edit it.

## Summary

- run-state: memory/builds/dSettledFork/RUN.md
- run: 1 of 1
- start: cc1e3ce73a87a638c12c49f2d5d0e1d4f069f3ca
- phase: LANDING
- terminal: no
- window: 2026-12-20T18:06:05Z to 2026-12-21T06:44:44Z
- window opened by: git
- window closed by: last-activity
- duration: 45519s · DERIVED from the window
- own commits: 0
- last own commit: -
- merged: -
- units served: 8
- sources present: 7 of 7
- owner turns: launch 1 · pre-run 0 · in-window 0 · post-close 0
- usage main: requests 610 · in 1220 · out 376163 · cache-read 167763229 · cache-write 2096789
- usage agent: requests 277 · in 560 · out 231004 · cache-read 33826524 · cache-write 1053243
- usage workflow: requests 1228 · in 2464 · out 1134908 · cache-read 195109000 · cache-write 6383372
- attributed calls: 1491 of 2687
- values withheld: 0
- commitment: sha256 a096b51ba73b1d54eb28c045f7d3bb500905184d9c8a4eb73cfa6190516bd374 · lines 471

## Timeline

- events: 22 · shown 22 · elided 0
- withheld rows: verb 211 · push 21 · push-refused 0 · gate 7 · compact 12 · limit 0 · idle 0 · workflow 12

| UTC | source | event | value | phase | rc | more |
|---|---|---|---|---|---|---|
| 2026-12-20T18:06:05Z | run-state | phase | 218167411ae7 | RUNNING | - | - |
| 2026-12-20T18:12:14Z | run-state | phase | cc1e3ce73a87 | SPECCING | - | - |
| 2026-12-20T18:52:49Z | run-state | dispatch | TOOL-dSettledFork-1 | - | - | - |
| 2026-12-20T18:52:52Z | run-state | brief | TOOL-dSettledFork-1 | - | - | - |
| 2026-12-20T18:55:45Z | run-state | dispatch | TOOL-dSettledFork-3 | - | - | - |
| 2026-12-20T18:55:49Z | run-state | brief | TOOL-dSettledFork-3 | - | - | - |
| 2026-12-20T18:56:06Z | run-state | phase | 8c0d1521bede | BUILDING | - | - |
| 2026-12-20T19:48:58Z | run-state | brief | TOOL-dSettledFork-2 | - | - | - |
| 2026-12-20T19:57:11Z | run-state | dispatch | TOOL-dSettledFork-2 | - | - | - |
| 2026-12-20T20:48:07Z | run-state | dispatch | TOOL-dSettledFork-4 | - | - | - |
| 2026-12-20T20:48:09Z | run-state | brief | TOOL-dSettledFork-4 | - | - | - |
| 2026-12-20T21:18:10Z | run-state | dispatch | TOOL-dSettledFork-5 | - | - | - |
| 2026-12-20T21:18:13Z | run-state | brief | TOOL-dSettledFork-5 | - | - | - |
| 2026-12-20T22:10:51Z | run-state | dispatch | TOOL-dSettledFork-6 | - | - | - |
| 2026-12-20T22:10:53Z | run-state | brief | TOOL-dSettledFork-6 | - | - | - |
| 2026-12-21T00:12:08Z | run-state | dispatch | TOOL-dSettledFork-7 | - | - | - |
| 2026-12-21T00:13:38Z | run-state | dispatch | TOOL-dSettledFork-8 | - | - | - |
| 2026-12-21T00:13:39Z | run-state | brief | TOOL-dSettledFork-7 | - | - | - |
| 2026-12-21T00:13:41Z | run-state | brief | TOOL-dSettledFork-8 | - | - | - |
| 2026-12-21T00:33:24Z | run-state | dispatch | TOOL-dSettledFork-8 | - | - | - |
| 2026-12-21T01:14:16Z | run-state | phase | cdb77256a77a | VERIFYING | - | - |
| 2026-12-21T06:44:44Z | run-state | phase | cdb77256a77a | LANDING | - | - |

## Units

- units: 8 · shown 8 · aggregated no

| order | unit | status | commits | dispatched | briefed | built |
|---|---|---|---|---|---|---|
| 1 | TOOL-dSettledFork-1 | CLOSED | 0 | 1 | 1 | - |
| 1 | TOOL-dSettledFork-3 | CLOSED | 0 | 1 | 1 | - |
| 2 | TOOL-dSettledFork-2 | CLOSED | 0 | 1 | 1 | - |
| 3 | TOOL-dSettledFork-4 | CLOSED | 0 | 1 | 1 | - |
| 4 | TOOL-dSettledFork-5 | CLOSED | 0 | 1 | 1 | - |
| 5 | TOOL-dSettledFork-6 | CLOSED | 0 | 1 | 1 | - |
| 6 | TOOL-dSettledFork-7 | CLOSED | 0 | 1 | 1 | - |
| 6 | TOOL-dSettledFork-8 | CLOSED | 0 | 2 | 1 | - |

## Decisions

- entries: 43 · shown 0 · aggregated yes
- trailer near-misses: 0
- decision-log rows the owner's: 0
- spec marks: owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 43
- excluded rows: proposal 0 · rescope 2 · dispatch 9 · review 1 · brief 8 · hold 0 · resume 0 · refusal 0 · fix-pass 0 · fix-of 0
- review rounds: 1 · shown 1 · aggregated no

| # | source | entries |
|---|---|---|
| 1 | decision | 0 |
| 2 | abort | 0 |
| 3 | override | 0 |
| 4 | waiver | 0 |
| 5 | handoff | 0 |
| 6 | rescope-retire | 0 |
| 7 | rescope-supersede | 0 |
| 8 | rescope-defer | 0 |
| 9 | review | 0 |
| 10 | trailer | 0 |
| 11 | spec-mark | 43 |
| 12 | decision-log | 0 |
| 13 | ledger | 0 |

| # | UTC | verdict | blockers | exit |
|---|---|---|---|---|
| 1 | 2026-12-20T23:36:43Z | CLEAN WITH FIXES | 0 | CONVERGED |

## Conformance

- items: 5 · shown 5 · aggregated no

| # | item | unit | state |
|---|---|---|---|
| 1 | brief-before-build | - | UNJUDGEABLE |
| 2 | phases-walked | - | MET |
| 3 | green-at-close | - | UNMET |
| 4 | keepalive-reaped | - | MET |
| 5 | review-exited | - | MET |

## Anomalies

- anomalies: 26 · shown 0 · aggregated yes

| # | kind | subclass | count |
|---|---|---|---|
| 1 | no-progress | - | 1 |
| 2 | out-of-band-edit | - | 4 |
| 3 | refusal-loop | - | 1 |
| 4 | destructive-git | - | 18 |
| 5 | multi-run-session | - | 2 |

## Coverage

- journal starts: 1 joined of 1 record-creating
- unjoined starts: 0
- sessions: 1 named · 1 extracted
- idle gaps: judged yes · near an owner turn 0
- anomaly kinds: judged 12 of 12

| # | source | state | lines | bad |
|---|---|---|---|---|
| 1 | run-state | present | - | - |
| 2 | driver | present | 422 | 0 |
| 3 | gates | present | 7 | 0 |
| 4 | pushes | present | 21 | 0 |
| 5 | git | present | - | - |
| 6 | transcripts | present | - | - |
| 7 | build-folder | present | - | - |

## Data

```json
{"schema":1,"sections":{
"Summary":{"facts":{"run-state":"memory/builds/dSettledFork/RUN.md","run":"1 of 1","start":"cc1e3ce73a87a638c12c49f2d5d0e1d4f069f3ca","phase":"LANDING","terminal":"no","window":"2026-12-20T18:06:05Z to 2026-12-21T06:44:44Z","window opened by":"git","window closed by":"last-activity","duration":"45519s · DERIVED from the window","own commits":"0","last own commit":"-","merged":"-","units served":"8","sources present":"7 of 7","owner turns":"launch 1 · pre-run 0 · in-window 0 · post-close 0","usage main":"requests 610 · in 1220 · out 376163 · cache-read 167763229 · cache-write 2096789","usage agent":"requests 277 · in 560 · out 231004 · cache-read 33826524 · cache-write 1053243","usage workflow":"requests 1228 · in 2464 · out 1134908 · cache-read 195109000 · cache-write 6383372","attributed calls":"1491 of 2687","values withheld":"0","commitment":"sha256 a096b51ba73b1d54eb28c045f7d3bb500905184d9c8a4eb73cfa6190516bd374 · lines 471"},"tables":[]},
"Timeline":{"facts":{"events":"22 · shown 22 · elided 0","withheld rows":"verb 211 · push 21 · push-refused 0 · gate 7 · compact 12 · limit 0 · idle 0 · workflow 12"},"tables":[{"name":"events","header":["UTC","source","event","value","phase","rc","more"],"rows":[
["2026-12-20T18:06:05Z","run-state","phase","218167411ae7","RUNNING","-","-"],
["2026-12-20T18:12:14Z","run-state","phase","cc1e3ce73a87","SPECCING","-","-"],
["2026-12-20T18:52:49Z","run-state","dispatch","TOOL-dSettledFork-1","-","-","-"],
["2026-12-20T18:52:52Z","run-state","brief","TOOL-dSettledFork-1","-","-","-"],
["2026-12-20T18:55:45Z","run-state","dispatch","TOOL-dSettledFork-3","-","-","-"],
["2026-12-20T18:55:49Z","run-state","brief","TOOL-dSettledFork-3","-","-","-"],
["2026-12-20T18:56:06Z","run-state","phase","8c0d1521bede","BUILDING","-","-"],
["2026-12-20T19:48:58Z","run-state","brief","TOOL-dSettledFork-2","-","-","-"],
["2026-12-20T19:57:11Z","run-state","dispatch","TOOL-dSettledFork-2","-","-","-"],
["2026-12-20T20:48:07Z","run-state","dispatch","TOOL-dSettledFork-4","-","-","-"],
["2026-12-20T20:48:09Z","run-state","brief","TOOL-dSettledFork-4","-","-","-"],
["2026-12-20T21:18:10Z","run-state","dispatch","TOOL-dSettledFork-5","-","-","-"],
["2026-12-20T21:18:13Z","run-state","brief","TOOL-dSettledFork-5","-","-","-"],
["2026-12-20T22:10:51Z","run-state","dispatch","TOOL-dSettledFork-6","-","-","-"],
["2026-12-20T22:10:53Z","run-state","brief","TOOL-dSettledFork-6","-","-","-"],
["2026-12-21T00:12:08Z","run-state","dispatch","TOOL-dSettledFork-7","-","-","-"],
["2026-12-21T00:13:38Z","run-state","dispatch","TOOL-dSettledFork-8","-","-","-"],
["2026-12-21T00:13:39Z","run-state","brief","TOOL-dSettledFork-7","-","-","-"],
["2026-12-21T00:13:41Z","run-state","brief","TOOL-dSettledFork-8","-","-","-"],
["2026-12-21T00:33:24Z","run-state","dispatch","TOOL-dSettledFork-8","-","-","-"],
["2026-12-21T01:14:16Z","run-state","phase","cdb77256a77a","VERIFYING","-","-"],
["2026-12-21T06:44:44Z","run-state","phase","cdb77256a77a","LANDING","-","-"]]}]},
"Units":{"facts":{"units":"8 · shown 8 · aggregated no"},"tables":[{"name":"units","header":["order","unit","status","commits","dispatched","briefed","built"],"rows":[
["1","TOOL-dSettledFork-1","CLOSED","0","1","1","-"],
["1","TOOL-dSettledFork-3","CLOSED","0","1","1","-"],
["2","TOOL-dSettledFork-2","CLOSED","0","1","1","-"],
["3","TOOL-dSettledFork-4","CLOSED","0","1","1","-"],
["4","TOOL-dSettledFork-5","CLOSED","0","1","1","-"],
["5","TOOL-dSettledFork-6","CLOSED","0","1","1","-"],
["6","TOOL-dSettledFork-7","CLOSED","0","1","1","-"],
["6","TOOL-dSettledFork-8","CLOSED","0","2","1","-"]]}]},
"Decisions":{"facts":{"entries":"43 · shown 0 · aggregated yes","trailer near-misses":"0","decision-log rows the owner's":"0","spec marks":"owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 43","excluded rows":"proposal 0 · rescope 2 · dispatch 9 · review 1 · brief 8 · hold 0 · resume 0 · refusal 0 · fix-pass 0 · fix-of 0","review rounds":"1 · shown 1 · aggregated no"},"tables":[{"name":"by-source","header":["#","source","entries"],"rows":[
["1","decision","0"],
["2","abort","0"],
["3","override","0"],
["4","waiver","0"],
["5","handoff","0"],
["6","rescope-retire","0"],
["7","rescope-supersede","0"],
["8","rescope-defer","0"],
["9","review","0"],
["10","trailer","0"],
["11","spec-mark","43"],
["12","decision-log","0"],
["13","ledger","0"]]},
{"name":"rounds","header":["#","UTC","verdict","blockers","exit"],"rows":[
["1","2026-12-20T23:36:43Z","CLEAN WITH FIXES","0","CONVERGED"]]}]},
"Conformance":{"facts":{"items":"5 · shown 5 · aggregated no"},"tables":[{"name":"items","header":["#","item","unit","state"],"rows":[
["1","brief-before-build","-","UNJUDGEABLE"],
["2","phases-walked","-","MET"],
["3","green-at-close","-","UNMET"],
["4","keepalive-reaped","-","MET"],
["5","review-exited","-","MET"]]}]},
"Anomalies":{"facts":{"anomalies":"26 · shown 0 · aggregated yes"},"tables":[{"name":"by-kind","header":["#","kind","subclass","count"],"rows":[
["1","no-progress","-","1"],
["2","out-of-band-edit","-","4"],
["3","refusal-loop","-","1"],
["4","destructive-git","-","18"],
["5","multi-run-session","-","2"]]}]},
"Coverage":{"facts":{"journal starts":"1 joined of 1 record-creating","unjoined starts":"0","sessions":"1 named · 1 extracted","idle gaps":"judged yes · near an owner turn 0","anomaly kinds":"judged 12 of 12"},"tables":[{"name":"sources","header":["#","source","state","lines","bad"],"rows":[
["1","run-state","present","-","-"],
["2","driver","present","422","0"],
["3","gates","present","7","0"],
["4","pushes","present","21","0"],
["5","git","present","-","-"],
["6","transcripts","present","-","-"],
["7","build-folder","present","-","-"]]}]}}}
```
