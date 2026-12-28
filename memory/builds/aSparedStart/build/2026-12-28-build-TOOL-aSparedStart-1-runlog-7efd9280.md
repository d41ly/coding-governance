# Run record

**Serves:** log TOOL-aSparedStart-1..3
**Caused-by:** TOOL-aSparedStart-1

Rendered from the run model by the runlog kit's `record` command. Every value below is drawn from a closed schema, so no line carries free text. Re-render it rather than edit it.

## Summary

- run-state: memory/builds/aSparedStart/RUN.md
- run: 1 of 1
- start: 7efd92800590f2d3297af7a877491208e8eb7a80
- phase: LANDING
- terminal: no
- window: 2026-12-27T18:41:20Z to 2026-12-28T04:30:20Z
- window opened by: git
- window closed by: last-activity
- duration: 35340s · DERIVED from the window
- own commits: 0
- last own commit: -
- merged: -
- units served: 3
- sources present: 7 of 7
- owner turns: launch 1 · pre-run 2 · in-window 0 · post-close 0
- usage main: requests 262 · in 657 · out 192744 · cache-read 182910562 · cache-write 564865
- usage agent: requests 35 · in 69 · out 47584 · cache-read 1969607 · cache-write 495579
- usage workflow: requests 237 · in 475 · out 368726 · cache-read 17707416 · cache-write 3595091
- attributed calls: 361 of 774
- values withheld: 0
- commitment: sha256 f24111fa3b3af18083000b24e1c1d5e01624bd32cb65712516aa739d77960e7d · lines 445

## Timeline

- events: 15 · shown 15 · elided 0
- withheld rows: verb 199 · push 23 · push-refused 0 · gate 1 · compact 0 · limit 0 · idle 0 · workflow 9

| UTC | source | event | value | phase | rc | more |
|---|---|---|---|---|---|---|
| 2026-12-27T18:41:20Z | run-state | phase | bced244de1c3 | RUNNING | - | - |
| 2026-12-27T19:03:16Z | run-state | dispatch | TOOL-aSparedStart-1 | - | - | - |
| 2026-12-27T19:03:47Z | run-state | brief | TOOL-aSparedStart-1 | - | - | - |
| 2026-12-27T19:18:35Z | run-state | dispatch | TOOL-aSparedStart-2 | - | - | - |
| 2026-12-27T19:18:39Z | run-state | brief | TOOL-aSparedStart-2 | - | - | - |
| 2026-12-27T19:53:21Z | run-state | dispatch | TOOL-aSparedStart-3 | - | - | - |
| 2026-12-27T19:53:25Z | run-state | brief | TOOL-aSparedStart-3 | - | - | - |
| 2026-12-27T20:38:27Z | run-state | dispatch | TOOL-aSparedStart-1 | - | - | - |
| 2026-12-27T20:38:31Z | run-state | brief | TOOL-aSparedStart-1 | - | - | - |
| 2026-12-27T20:39:09Z | run-state | dispatch | TOOL-aSparedStart-2 | - | - | - |
| 2026-12-27T20:39:12Z | run-state | brief | TOOL-aSparedStart-2 | - | - | - |
| 2026-12-27T21:23:14Z | run-state | dispatch | TOOL-aSparedStart-2 | - | - | - |
| 2026-12-27T21:23:17Z | run-state | brief | TOOL-aSparedStart-2 | - | - | - |
| 2026-12-27T22:15:12Z | run-state | phase | 107a3b647e9a | VERIFYING | - | - |
| 2026-12-28T04:30:20Z | run-state | phase | 107a3b647e9a | LANDING | - | - |

## Units

- units: 3 · shown 3 · aggregated no
- acts: 0 · shown 0

| order | unit | status | commits | dispatched | briefed | built |
|---|---|---|---|---|---|---|
| 1 | TOOL-aSparedStart-1 | CLOSED | 0 | 2 | 2 | - |
| 2 | TOOL-aSparedStart-2 | CLOSED | 0 | 3 | 3 | - |
| 3 | TOOL-aSparedStart-3 | CLOSED | 0 | 1 | 1 | - |

## Decisions

- entries: 1 · shown 1 · aggregated no
- trailer near-misses: 0
- decision-log rows the owner's: 0
- spec marks: owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 1
- excluded rows: proposal 0 · rescope 0 · dispatch 6 · review 1 · brief 6 · hold 0 · resume 0 · refusal 0 · fix-pass 0 · fix-of 0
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
| 11 | spec-mark | 1 |
| 12 | decision-log | 0 |
| 13 | ledger | 0 |

| # | source | ref | verdict |
|---|---|---|---|
| 1 | spec-mark | memory/builds/aSparedStart/spec/2026-12-27-spec-TOOL-aSparedStart-2.md | - |

| # | UTC | verdict | blockers | exit |
|---|---|---|---|---|
| 1 | 2026-12-27T22:12:41Z | CLEAN WITH FIXES | 0 | CONVERGED |

## Conformance

- items: 5 · shown 5 · aggregated no

| # | item | unit | state |
|---|---|---|---|
| 1 | brief-before-build | - | UNJUDGEABLE |
| 2 | phases-walked | - | UNMET |
| 3 | green-at-close | - | UNMET |
| 4 | keepalive-reaped | - | MET |
| 5 | review-exited | - | MET |

## Anomalies

- anomalies: 5 · shown 5 · aggregated no

| # | kind | subclass |
|---|---|---|
| 1 | no-progress | - |
| 2 | out-of-band-edit | - |
| 3 | multi-run-session | - |
| 4 | multi-run-session | - |
| 5 | multi-run-session | - |

## Coverage

- journal starts: 1 joined of 1 record-creating
- unjoined starts: 0
- sessions: 1 named · 1 extracted
- idle gaps: judged yes · near an owner turn 0
- anomaly kinds: judged 12 of 12

| # | source | state | lines | bad |
|---|---|---|---|---|
| 1 | run-state | present | - | - |
| 2 | driver | present | 398 | 1 |
| 3 | gates | present | 1 | 0 |
| 4 | pushes | present | 23 | 0 |
| 5 | git | present | - | - |
| 6 | transcripts | present | - | - |
| 7 | build-folder | present | - | - |

## Data

```json
{"schema":1,"sections":{
"Summary":{"facts":{"run-state":"memory/builds/aSparedStart/RUN.md","run":"1 of 1","start":"7efd92800590f2d3297af7a877491208e8eb7a80","phase":"LANDING","terminal":"no","window":"2026-12-27T18:41:20Z to 2026-12-28T04:30:20Z","window opened by":"git","window closed by":"last-activity","duration":"35340s · DERIVED from the window","own commits":"0","last own commit":"-","merged":"-","units served":"3","sources present":"7 of 7","owner turns":"launch 1 · pre-run 2 · in-window 0 · post-close 0","usage main":"requests 262 · in 657 · out 192744 · cache-read 182910562 · cache-write 564865","usage agent":"requests 35 · in 69 · out 47584 · cache-read 1969607 · cache-write 495579","usage workflow":"requests 237 · in 475 · out 368726 · cache-read 17707416 · cache-write 3595091","attributed calls":"361 of 774","values withheld":"0","commitment":"sha256 f24111fa3b3af18083000b24e1c1d5e01624bd32cb65712516aa739d77960e7d · lines 445"},"tables":[]},
"Timeline":{"facts":{"events":"15 · shown 15 · elided 0","withheld rows":"verb 199 · push 23 · push-refused 0 · gate 1 · compact 0 · limit 0 · idle 0 · workflow 9"},"tables":[{"name":"events","header":["UTC","source","event","value","phase","rc","more"],"rows":[
["2026-12-27T18:41:20Z","run-state","phase","bced244de1c3","RUNNING","-","-"],
["2026-12-27T19:03:16Z","run-state","dispatch","TOOL-aSparedStart-1","-","-","-"],
["2026-12-27T19:03:47Z","run-state","brief","TOOL-aSparedStart-1","-","-","-"],
["2026-12-27T19:18:35Z","run-state","dispatch","TOOL-aSparedStart-2","-","-","-"],
["2026-12-27T19:18:39Z","run-state","brief","TOOL-aSparedStart-2","-","-","-"],
["2026-12-27T19:53:21Z","run-state","dispatch","TOOL-aSparedStart-3","-","-","-"],
["2026-12-27T19:53:25Z","run-state","brief","TOOL-aSparedStart-3","-","-","-"],
["2026-12-27T20:38:27Z","run-state","dispatch","TOOL-aSparedStart-1","-","-","-"],
["2026-12-27T20:38:31Z","run-state","brief","TOOL-aSparedStart-1","-","-","-"],
["2026-12-27T20:39:09Z","run-state","dispatch","TOOL-aSparedStart-2","-","-","-"],
["2026-12-27T20:39:12Z","run-state","brief","TOOL-aSparedStart-2","-","-","-"],
["2026-12-27T21:23:14Z","run-state","dispatch","TOOL-aSparedStart-2","-","-","-"],
["2026-12-27T21:23:17Z","run-state","brief","TOOL-aSparedStart-2","-","-","-"],
["2026-12-27T22:15:12Z","run-state","phase","107a3b647e9a","VERIFYING","-","-"],
["2026-12-28T04:30:20Z","run-state","phase","107a3b647e9a","LANDING","-","-"]]}]},
"Units":{"facts":{"units":"3 · shown 3 · aggregated no","acts":"0 · shown 0"},"tables":[{"name":"units","header":["order","unit","status","commits","dispatched","briefed","built"],"rows":[
["1","TOOL-aSparedStart-1","CLOSED","0","2","2","-"],
["2","TOOL-aSparedStart-2","CLOSED","0","3","3","-"],
["3","TOOL-aSparedStart-3","CLOSED","0","1","1","-"]]}]},
"Decisions":{"facts":{"entries":"1 · shown 1 · aggregated no","trailer near-misses":"0","decision-log rows the owner's":"0","spec marks":"owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 1","excluded rows":"proposal 0 · rescope 0 · dispatch 6 · review 1 · brief 6 · hold 0 · resume 0 · refusal 0 · fix-pass 0 · fix-of 0","review rounds":"1 · shown 1 · aggregated no"},"tables":[{"name":"by-source","header":["#","source","entries"],"rows":[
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
["11","spec-mark","1"],
["12","decision-log","0"],
["13","ledger","0"]]},
{"name":"entries","header":["#","source","ref","verdict"],"rows":[
["1","spec-mark","memory/builds/aSparedStart/spec/2026-12-27-spec-TOOL-aSparedStart-2.md","-"]]},
{"name":"rounds","header":["#","UTC","verdict","blockers","exit"],"rows":[
["1","2026-12-27T22:12:41Z","CLEAN WITH FIXES","0","CONVERGED"]]}]},
"Conformance":{"facts":{"items":"5 · shown 5 · aggregated no"},"tables":[{"name":"items","header":["#","item","unit","state"],"rows":[
["1","brief-before-build","-","UNJUDGEABLE"],
["2","phases-walked","-","UNMET"],
["3","green-at-close","-","UNMET"],
["4","keepalive-reaped","-","MET"],
["5","review-exited","-","MET"]]}]},
"Anomalies":{"facts":{"anomalies":"5 · shown 5 · aggregated no"},"tables":[{"name":"anomalies","header":["#","kind","subclass"],"rows":[
["1","no-progress","-"],
["2","out-of-band-edit","-"],
["3","multi-run-session","-"],
["4","multi-run-session","-"],
["5","multi-run-session","-"]]}]},
"Coverage":{"facts":{"journal starts":"1 joined of 1 record-creating","unjoined starts":"0","sessions":"1 named · 1 extracted","idle gaps":"judged yes · near an owner turn 0","anomaly kinds":"judged 12 of 12"},"tables":[{"name":"sources","header":["#","source","state","lines","bad"],"rows":[
["1","run-state","present","-","-"],
["2","driver","present","398","1"],
["3","gates","present","1","0"],
["4","pushes","present","23","0"],
["5","git","present","-","-"],
["6","transcripts","present","-","-"],
["7","build-folder","present","-","-"]]}]}}}
```
