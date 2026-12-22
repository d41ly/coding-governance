# Run record

**Serves:** log TOOL-dSummedRow-1..2
**Caused-by:** TOOL-dSummedRow-1

Rendered from the run model by the runlog kit's `record` command. Every value below is drawn from a closed schema, so no line carries free text. Re-render it rather than edit it.

## Summary

- run-state: memory/builds/dSummedRow/RUN.md
- run: 1 of 1
- start: a52346be74d3686e8168a3280c775028a8c3af8a
- phase: LANDING
- terminal: no
- window: 2026-12-21T22:44:57Z to 2026-12-22T04:46:43Z
- window opened by: git
- window closed by: last-activity
- duration: 21706s · DERIVED from the window
- own commits: 0
- last own commit: -
- merged: -
- units served: 2
- sources present: 7 of 7
- owner turns: launch 1 · pre-run 0 · in-window 0 · post-close 0
- usage main: requests 318 · in 636 · out 165567 · cache-read 78315962 · cache-write 608655
- usage agent: requests 67 · in 140 · out 33407 · cache-read 2313197 · cache-write 232592
- usage workflow: requests 348 · in 704 · out 267755 · cache-read 30652534 · cache-write 1398042
- attributed calls: 424 of 753
- values withheld: 0
- commitment: sha256 2091011d390767b6549b7d50afb676cb23f0fa7b1dcca90031fc42c253c547ad · lines 176

## Timeline

- events: 10 · shown 10 · elided 0
- withheld rows: verb 80 · push 6 · push-refused 0 · gate 4 · compact 2 · limit 0 · idle 0 · workflow 7

| UTC | source | event | value | phase | rc | more |
|---|---|---|---|---|---|---|
| 2026-12-21T22:44:57Z | run-state | phase | 83efb38c74eb | RUNNING | - | - |
| 2026-12-21T22:58:56Z | run-state | brief | TOOL-dSummedRow-1 | - | - | - |
| 2026-12-21T22:59:11Z | run-state | dispatch | TOOL-dSummedRow-1 | - | - | - |
| 2026-12-21T23:12:11Z | run-state | dispatch | TOOL-dSummedRow-1 | - | - | - |
| 2026-12-21T23:13:35Z | run-state | dispatch | TOOL-dSummedRow-1 | - | - | - |
| 2026-12-21T23:20:59Z | run-state | brief | TOOL-dSummedRow-2 | - | - | - |
| 2026-12-21T23:21:20Z | run-state | dispatch | TOOL-dSummedRow-2 | - | - | - |
| 2026-12-21T23:31:47Z | run-state | dispatch | TOOL-dSummedRow-2 | - | - | - |
| 2026-12-22T00:08:37Z | run-state | phase | ecbb8c8f04ed | VERIFYING | - | - |
| 2026-12-22T04:46:43Z | run-state | phase | ecbb8c8f04ed | LANDING | - | - |

## Units

- units: 2 · shown 2 · aggregated no
- acts: 0 · shown 0

| order | unit | status | commits | dispatched | briefed | built |
|---|---|---|---|---|---|---|
| 1 | TOOL-dSummedRow-1 | CLOSED | 0 | 3 | 1 | - |
| 2 | TOOL-dSummedRow-2 | CLOSED | 0 | 2 | 1 | - |

## Decisions

- entries: 0 · shown 0 · aggregated no
- trailer near-misses: 0
- decision-log rows the owner's: 0
- spec marks: owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 0
- excluded rows: proposal 0 · rescope 0 · dispatch 5 · review 1 · brief 2 · hold 0 · resume 0 · refusal 0 · fix-pass 0 · fix-of 0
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
| 11 | spec-mark | 0 |
| 12 | decision-log | 0 |
| 13 | ledger | 0 |

| # | UTC | verdict | blockers | exit |
|---|---|---|---|---|
| 1 | 2026-12-22T01:05:15Z | CLEAN WITH FIXES | 0 | CONVERGED |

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

- anomalies: 7 · shown 7 · aggregated no

| # | kind | subclass |
|---|---|---|
| 1 | no-progress | - |
| 2 | out-of-band-edit | - |
| 3 | out-of-band-edit | - |
| 4 | refusal-loop | - |
| 5 | destructive-git | - |
| 6 | multi-run-session | - |
| 7 | multi-run-session | - |

## Coverage

- journal starts: 1 joined of 1 record-creating
- unjoined starts: 0
- sessions: 1 named · 1 extracted
- idle gaps: judged yes · near an owner turn 0
- anomaly kinds: judged 12 of 12

| # | source | state | lines | bad |
|---|---|---|---|---|
| 1 | run-state | present | - | - |
| 2 | driver | present | 160 | 0 |
| 3 | gates | present | 4 | 0 |
| 4 | pushes | present | 6 | 0 |
| 5 | git | present | - | - |
| 6 | transcripts | present | - | - |
| 7 | build-folder | present | - | - |

## Data

```json
{"schema":1,"sections":{
"Summary":{"facts":{"run-state":"memory/builds/dSummedRow/RUN.md","run":"1 of 1","start":"a52346be74d3686e8168a3280c775028a8c3af8a","phase":"LANDING","terminal":"no","window":"2026-12-21T22:44:57Z to 2026-12-22T04:46:43Z","window opened by":"git","window closed by":"last-activity","duration":"21706s · DERIVED from the window","own commits":"0","last own commit":"-","merged":"-","units served":"2","sources present":"7 of 7","owner turns":"launch 1 · pre-run 0 · in-window 0 · post-close 0","usage main":"requests 318 · in 636 · out 165567 · cache-read 78315962 · cache-write 608655","usage agent":"requests 67 · in 140 · out 33407 · cache-read 2313197 · cache-write 232592","usage workflow":"requests 348 · in 704 · out 267755 · cache-read 30652534 · cache-write 1398042","attributed calls":"424 of 753","values withheld":"0","commitment":"sha256 2091011d390767b6549b7d50afb676cb23f0fa7b1dcca90031fc42c253c547ad · lines 176"},"tables":[]},
"Timeline":{"facts":{"events":"10 · shown 10 · elided 0","withheld rows":"verb 80 · push 6 · push-refused 0 · gate 4 · compact 2 · limit 0 · idle 0 · workflow 7"},"tables":[{"name":"events","header":["UTC","source","event","value","phase","rc","more"],"rows":[
["2026-12-21T22:44:57Z","run-state","phase","83efb38c74eb","RUNNING","-","-"],
["2026-12-21T22:58:56Z","run-state","brief","TOOL-dSummedRow-1","-","-","-"],
["2026-12-21T22:59:11Z","run-state","dispatch","TOOL-dSummedRow-1","-","-","-"],
["2026-12-21T23:12:11Z","run-state","dispatch","TOOL-dSummedRow-1","-","-","-"],
["2026-12-21T23:13:35Z","run-state","dispatch","TOOL-dSummedRow-1","-","-","-"],
["2026-12-21T23:20:59Z","run-state","brief","TOOL-dSummedRow-2","-","-","-"],
["2026-12-21T23:21:20Z","run-state","dispatch","TOOL-dSummedRow-2","-","-","-"],
["2026-12-21T23:31:47Z","run-state","dispatch","TOOL-dSummedRow-2","-","-","-"],
["2026-12-22T00:08:37Z","run-state","phase","ecbb8c8f04ed","VERIFYING","-","-"],
["2026-12-22T04:46:43Z","run-state","phase","ecbb8c8f04ed","LANDING","-","-"]]}]},
"Units":{"facts":{"units":"2 · shown 2 · aggregated no","acts":"0 · shown 0"},"tables":[{"name":"units","header":["order","unit","status","commits","dispatched","briefed","built"],"rows":[
["1","TOOL-dSummedRow-1","CLOSED","0","3","1","-"],
["2","TOOL-dSummedRow-2","CLOSED","0","2","1","-"]]}]},
"Decisions":{"facts":{"entries":"0 · shown 0 · aggregated no","trailer near-misses":"0","decision-log rows the owner's":"0","spec marks":"owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 0","excluded rows":"proposal 0 · rescope 0 · dispatch 5 · review 1 · brief 2 · hold 0 · resume 0 · refusal 0 · fix-pass 0 · fix-of 0","review rounds":"1 · shown 1 · aggregated no"},"tables":[{"name":"by-source","header":["#","source","entries"],"rows":[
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
["11","spec-mark","0"],
["12","decision-log","0"],
["13","ledger","0"]]},
{"name":"rounds","header":["#","UTC","verdict","blockers","exit"],"rows":[
["1","2026-12-22T01:05:15Z","CLEAN WITH FIXES","0","CONVERGED"]]}]},
"Conformance":{"facts":{"items":"5 · shown 5 · aggregated no"},"tables":[{"name":"items","header":["#","item","unit","state"],"rows":[
["1","brief-before-build","-","UNJUDGEABLE"],
["2","phases-walked","-","UNMET"],
["3","green-at-close","-","UNMET"],
["4","keepalive-reaped","-","MET"],
["5","review-exited","-","MET"]]}]},
"Anomalies":{"facts":{"anomalies":"7 · shown 7 · aggregated no"},"tables":[{"name":"anomalies","header":["#","kind","subclass"],"rows":[
["1","no-progress","-"],
["2","out-of-band-edit","-"],
["3","out-of-band-edit","-"],
["4","refusal-loop","-"],
["5","destructive-git","-"],
["6","multi-run-session","-"],
["7","multi-run-session","-"]]}]},
"Coverage":{"facts":{"journal starts":"1 joined of 1 record-creating","unjoined starts":"0","sessions":"1 named · 1 extracted","idle gaps":"judged yes · near an owner turn 0","anomaly kinds":"judged 12 of 12"},"tables":[{"name":"sources","header":["#","source","state","lines","bad"],"rows":[
["1","run-state","present","-","-"],
["2","driver","present","160","0"],
["3","gates","present","4","0"],
["4","pushes","present","6","0"],
["5","git","present","-","-"],
["6","transcripts","present","-","-"],
["7","build-folder","present","-","-"]]}]}}}
```
