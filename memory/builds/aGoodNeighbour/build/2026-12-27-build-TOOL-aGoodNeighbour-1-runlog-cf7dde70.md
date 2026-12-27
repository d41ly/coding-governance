# Run record

**Serves:** log TOOL-aGoodNeighbour-1
**Caused-by:** TOOL-aGoodNeighbour-1

Rendered from the run model by the runlog kit's `record` command. Every value below is drawn from a closed schema, so no line carries free text. Re-render it rather than edit it.

## Summary

- run-state: memory/builds/aGoodNeighbour/RUN.md
- run: 2 of 2
- start: cf7dde7054adb6de235453bb7223d7bc264f96b9
- phase: LANDING
- terminal: no
- window: 2026-12-27T16:54:54Z to 2026-12-27T22:59:24Z
- window opened by: git
- window closed by: last-activity
- duration: 21870s · DERIVED from the window
- own commits: 0
- last own commit: -
- merged: -
- units served: 1
- sources present: 7 of 7
- owner turns: launch 1 · pre-run 0 · in-window 0 · post-close 0
- usage main: requests 103 · in 267 · out 37067 · cache-read 55835847 · cache-write 129962
- usage agent: requests 11 · in 22 · out 11943 · cache-read 479029 · cache-write 172635
- usage workflow: requests 0 · in 0 · out 0 · cache-read 0 · cache-write 0
- attributed calls: 64 of 91
- values withheld: 0
- commitment: sha256 6540e02f1348240bf3e99d310e2b3f40a9ab791188923952bb9a3fbc2b484237 · lines 212

## Timeline

- events: 5 · shown 5 · elided 0
- withheld rows: verb 92 · push 13 · push-refused 0 · gate 2 · compact 0 · limit 0 · idle 0 · workflow 0

| UTC | source | event | value | phase | rc | more |
|---|---|---|---|---|---|---|
| 2026-12-27T16:52:25Z | run-state | dispatch | TOOL-aGoodNeighbour-1 | - | - | - |
| 2026-12-27T16:52:38Z | run-state | brief | TOOL-aGoodNeighbour-1 | - | - | - |
| 2026-12-27T16:54:54Z | run-state | phase | ba6489344fda | BUILDING | - | - |
| 2026-12-27T17:31:01Z | run-state | phase | 437ab1d539fa | VERIFYING | - | - |
| 2026-12-27T22:59:24Z | run-state | phase | 437ab1d539fa | LANDING | - | - |

## Units

- units: 1 · shown 1 · aggregated no
- acts: 0 · shown 0

| order | unit | status | commits | dispatched | briefed | built |
|---|---|---|---|---|---|---|
| 1 | TOOL-aGoodNeighbour-1 | CLOSED | 0 | 1 | 1 | - |

## Decisions

- entries: 0 · shown 0 · aggregated no
- trailer near-misses: 0
- decision-log rows the owner's: 0
- spec marks: owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 0
- excluded rows: proposal 0 · rescope 0 · dispatch 1 · review 1 · brief 1 · hold 0 · resume 0 · refusal 0 · fix-pass 0 · fix-of 0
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
| 1 | 2026-12-27T16:59:18Z | CLEAN | 0 | CONVERGED |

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

- anomalies: 8 · shown 8 · aggregated no

| # | kind | subclass |
|---|---|---|
| 1 | no-progress | - |
| 2 | out-of-band-edit | - |
| 3 | out-of-band-edit | - |
| 4 | out-of-band-edit | - |
| 5 | refusal-loop | - |
| 6 | killed-verb | - |
| 7 | destructive-git | - |
| 8 | multi-run-session | - |

## Coverage

- journal starts: 2 joined of 2 record-creating
- unjoined starts: 0
- sessions: 1 named · 1 extracted
- idle gaps: judged yes · near an owner turn 0
- anomaly kinds: judged 12 of 12

| # | source | state | lines | bad |
|---|---|---|---|---|
| 1 | run-state | present | - | - |
| 2 | driver | present | 184 | 1 |
| 3 | gates | present | 2 | 0 |
| 4 | pushes | present | 13 | 0 |
| 5 | git | present | - | - |
| 6 | transcripts | present | - | - |
| 7 | build-folder | present | - | - |

## Data

```json
{"schema":1,"sections":{
"Summary":{"facts":{"run-state":"memory/builds/aGoodNeighbour/RUN.md","run":"2 of 2","start":"cf7dde7054adb6de235453bb7223d7bc264f96b9","phase":"LANDING","terminal":"no","window":"2026-12-27T16:54:54Z to 2026-12-27T22:59:24Z","window opened by":"git","window closed by":"last-activity","duration":"21870s · DERIVED from the window","own commits":"0","last own commit":"-","merged":"-","units served":"1","sources present":"7 of 7","owner turns":"launch 1 · pre-run 0 · in-window 0 · post-close 0","usage main":"requests 103 · in 267 · out 37067 · cache-read 55835847 · cache-write 129962","usage agent":"requests 11 · in 22 · out 11943 · cache-read 479029 · cache-write 172635","usage workflow":"requests 0 · in 0 · out 0 · cache-read 0 · cache-write 0","attributed calls":"64 of 91","values withheld":"0","commitment":"sha256 6540e02f1348240bf3e99d310e2b3f40a9ab791188923952bb9a3fbc2b484237 · lines 212"},"tables":[]},
"Timeline":{"facts":{"events":"5 · shown 5 · elided 0","withheld rows":"verb 92 · push 13 · push-refused 0 · gate 2 · compact 0 · limit 0 · idle 0 · workflow 0"},"tables":[{"name":"events","header":["UTC","source","event","value","phase","rc","more"],"rows":[
["2026-12-27T16:52:25Z","run-state","dispatch","TOOL-aGoodNeighbour-1","-","-","-"],
["2026-12-27T16:52:38Z","run-state","brief","TOOL-aGoodNeighbour-1","-","-","-"],
["2026-12-27T16:54:54Z","run-state","phase","ba6489344fda","BUILDING","-","-"],
["2026-12-27T17:31:01Z","run-state","phase","437ab1d539fa","VERIFYING","-","-"],
["2026-12-27T22:59:24Z","run-state","phase","437ab1d539fa","LANDING","-","-"]]}]},
"Units":{"facts":{"units":"1 · shown 1 · aggregated no","acts":"0 · shown 0"},"tables":[{"name":"units","header":["order","unit","status","commits","dispatched","briefed","built"],"rows":[
["1","TOOL-aGoodNeighbour-1","CLOSED","0","1","1","-"]]}]},
"Decisions":{"facts":{"entries":"0 · shown 0 · aggregated no","trailer near-misses":"0","decision-log rows the owner's":"0","spec marks":"owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 0","excluded rows":"proposal 0 · rescope 0 · dispatch 1 · review 1 · brief 1 · hold 0 · resume 0 · refusal 0 · fix-pass 0 · fix-of 0","review rounds":"1 · shown 1 · aggregated no"},"tables":[{"name":"by-source","header":["#","source","entries"],"rows":[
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
["1","2026-12-27T16:59:18Z","CLEAN","0","CONVERGED"]]}]},
"Conformance":{"facts":{"items":"5 · shown 5 · aggregated no"},"tables":[{"name":"items","header":["#","item","unit","state"],"rows":[
["1","brief-before-build","-","UNJUDGEABLE"],
["2","phases-walked","-","MET"],
["3","green-at-close","-","MET"],
["4","keepalive-reaped","-","MET"],
["5","review-exited","-","MET"]]}]},
"Anomalies":{"facts":{"anomalies":"8 · shown 8 · aggregated no"},"tables":[{"name":"anomalies","header":["#","kind","subclass"],"rows":[
["1","no-progress","-"],
["2","out-of-band-edit","-"],
["3","out-of-band-edit","-"],
["4","out-of-band-edit","-"],
["5","refusal-loop","-"],
["6","killed-verb","-"],
["7","destructive-git","-"],
["8","multi-run-session","-"]]}]},
"Coverage":{"facts":{"journal starts":"2 joined of 2 record-creating","unjoined starts":"0","sessions":"1 named · 1 extracted","idle gaps":"judged yes · near an owner turn 0","anomaly kinds":"judged 12 of 12"},"tables":[{"name":"sources","header":["#","source","state","lines","bad"],"rows":[
["1","run-state","present","-","-"],
["2","driver","present","184","1"],
["3","gates","present","2","0"],
["4","pushes","present","13","0"],
["5","git","present","-","-"],
["6","transcripts","present","-","-"],
["7","build-folder","present","-","-"]]}]}}}
```
