# Run record

**Serves:** log TOOL-aGoodNeighbour-1
**Caused-by:** TOOL-aGoodNeighbour-1

Rendered from the run model by the runlog kit's `record` command. Every value below is drawn from a closed schema, so no line carries free text. Re-render it rather than edit it.

## Summary

- run-state: memory/builds/aGoodNeighbour/RUN.md
- run: 1 of 1
- start: 8bd4d7294ed77180c4af046b249baef77cae870a
- phase: ABORTED
- terminal: yes
- window: 2026-12-27T14:18:50Z to 2026-12-27T16:25:19Z
- window opened by: git
- window closed by: terminal-pending
- duration: 7589s · DERIVED from the window
- own commits: 0
- last own commit: -
- merged: -
- units served: 1
- sources present: 7 of 7
- owner turns: launch 1 · pre-run 0 · in-window 0 · post-close 0
- usage main: requests 90 · in 210 · out 46206 · cache-read 34844259 · cache-write 178169
- usage agent: requests 79 · in 162 · out 94050 · cache-read 6061880 · cache-write 769243
- usage workflow: requests 23 · in 46 · out 28100 · cache-read 972873 · cache-write 378883
- attributed calls: 166 of 242
- values withheld: 0
- commitment: sha256 efa274b8ef51914a1afd4edf77281eb59e70251431b2ef492e77380d7031650d · lines 82

## Timeline

- events: 5 · shown 5 · elided 0
- withheld rows: verb 34 · push 7 · push-refused 0 · gate 0 · compact 0 · limit 0 · idle 0 · workflow 1

| UTC | source | event | value | phase | rc | more |
|---|---|---|---|---|---|---|
| 2026-12-27T14:18:50Z | run-state | phase | e2dcaf5c249c | RUNNING | - | - |
| 2026-12-27T14:54:01Z | run-state | dispatch | TOOL-aGoodNeighbour-1 | - | - | - |
| 2026-12-27T14:55:12Z | run-state | brief | TOOL-aGoodNeighbour-1 | - | - | - |
| 2026-12-27T14:56:23Z | run-state | phase | 8bd4d7294ed7 | BUILDING | - | - |
| 2026-12-27T16:25:19Z | run-state | phase | e9b8a132b6f2 | VERIFYING | - | - |

## Units

- units: 1 · shown 1 · aggregated no
- acts: 0 · shown 0

| order | unit | status | commits | dispatched | briefed | built |
|---|---|---|---|---|---|---|
| 1 | TOOL-aGoodNeighbour-1 | CLOSED | 0 | 1 | 1 | - |

## Decisions

- entries: 1 · shown 1 · aggregated no
- trailer near-misses: 0
- decision-log rows the owner's: 0
- spec marks: owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 0
- excluded rows: proposal 0 · rescope 0 · dispatch 1 · review 1 · brief 1 · hold 0 · resume 0 · refusal 0 · fix-pass 0 · fix-of 0
- review rounds: 1 · shown 1 · aggregated no

| # | source | entries |
|---|---|---|
| 1 | decision | 0 |
| 2 | abort | 1 |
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

| # | source | ref | verdict |
|---|---|---|---|
| 1 | abort | memory/builds/aGoodNeighbour/RUN.md:43 | - |

| # | UTC | verdict | blockers | exit |
|---|---|---|---|---|
| 1 | 2026-12-27T16:18:47Z | CLEAN | 0 | CONVERGED |

## Conformance

- items: 5 · shown 5 · aggregated no

| # | item | unit | state |
|---|---|---|---|
| 1 | brief-before-build | - | UNJUDGEABLE |
| 2 | phases-walked | - | MET |
| 3 | green-at-close | - | UNJUDGEABLE |
| 4 | keepalive-reaped | - | MET |
| 5 | review-exited | - | MET |

## Anomalies

- anomalies: 3 · shown 3 · aggregated no

| # | kind | subclass |
|---|---|---|
| 1 | multi-run-session | - |
| 2 | multi-run-session | - |
| 3 | multi-run-session | - |

## Coverage

- journal starts: 1 joined of 1 record-creating
- unjoined starts: 0
- sessions: 1 named · 1 extracted
- idle gaps: judged yes · near an owner turn 0
- anomaly kinds: judged 12 of 12

| # | source | state | lines | bad |
|---|---|---|---|---|
| 1 | run-state | present | - | - |
| 2 | driver | present | 68 | 1 |
| 3 | gates | present | 0 | 0 |
| 4 | pushes | present | 7 | 0 |
| 5 | git | present | - | - |
| 6 | transcripts | present | - | - |
| 7 | build-folder | present | - | - |

## Data

```json
{"schema":1,"sections":{
"Summary":{"facts":{"run-state":"memory/builds/aGoodNeighbour/RUN.md","run":"1 of 1","start":"8bd4d7294ed77180c4af046b249baef77cae870a","phase":"ABORTED","terminal":"yes","window":"2026-12-27T14:18:50Z to 2026-12-27T16:25:19Z","window opened by":"git","window closed by":"terminal-pending","duration":"7589s · DERIVED from the window","own commits":"0","last own commit":"-","merged":"-","units served":"1","sources present":"7 of 7","owner turns":"launch 1 · pre-run 0 · in-window 0 · post-close 0","usage main":"requests 90 · in 210 · out 46206 · cache-read 34844259 · cache-write 178169","usage agent":"requests 79 · in 162 · out 94050 · cache-read 6061880 · cache-write 769243","usage workflow":"requests 23 · in 46 · out 28100 · cache-read 972873 · cache-write 378883","attributed calls":"166 of 242","values withheld":"0","commitment":"sha256 efa274b8ef51914a1afd4edf77281eb59e70251431b2ef492e77380d7031650d · lines 82"},"tables":[]},
"Timeline":{"facts":{"events":"5 · shown 5 · elided 0","withheld rows":"verb 34 · push 7 · push-refused 0 · gate 0 · compact 0 · limit 0 · idle 0 · workflow 1"},"tables":[{"name":"events","header":["UTC","source","event","value","phase","rc","more"],"rows":[
["2026-12-27T14:18:50Z","run-state","phase","e2dcaf5c249c","RUNNING","-","-"],
["2026-12-27T14:54:01Z","run-state","dispatch","TOOL-aGoodNeighbour-1","-","-","-"],
["2026-12-27T14:55:12Z","run-state","brief","TOOL-aGoodNeighbour-1","-","-","-"],
["2026-12-27T14:56:23Z","run-state","phase","8bd4d7294ed7","BUILDING","-","-"],
["2026-12-27T16:25:19Z","run-state","phase","e9b8a132b6f2","VERIFYING","-","-"]]}]},
"Units":{"facts":{"units":"1 · shown 1 · aggregated no","acts":"0 · shown 0"},"tables":[{"name":"units","header":["order","unit","status","commits","dispatched","briefed","built"],"rows":[
["1","TOOL-aGoodNeighbour-1","CLOSED","0","1","1","-"]]}]},
"Decisions":{"facts":{"entries":"1 · shown 1 · aggregated no","trailer near-misses":"0","decision-log rows the owner's":"0","spec marks":"owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 0","excluded rows":"proposal 0 · rescope 0 · dispatch 1 · review 1 · brief 1 · hold 0 · resume 0 · refusal 0 · fix-pass 0 · fix-of 0","review rounds":"1 · shown 1 · aggregated no"},"tables":[{"name":"by-source","header":["#","source","entries"],"rows":[
["1","decision","0"],
["2","abort","1"],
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
{"name":"entries","header":["#","source","ref","verdict"],"rows":[
["1","abort","memory/builds/aGoodNeighbour/RUN.md:43","-"]]},
{"name":"rounds","header":["#","UTC","verdict","blockers","exit"],"rows":[
["1","2026-12-27T16:18:47Z","CLEAN","0","CONVERGED"]]}]},
"Conformance":{"facts":{"items":"5 · shown 5 · aggregated no"},"tables":[{"name":"items","header":["#","item","unit","state"],"rows":[
["1","brief-before-build","-","UNJUDGEABLE"],
["2","phases-walked","-","MET"],
["3","green-at-close","-","UNJUDGEABLE"],
["4","keepalive-reaped","-","MET"],
["5","review-exited","-","MET"]]}]},
"Anomalies":{"facts":{"anomalies":"3 · shown 3 · aggregated no"},"tables":[{"name":"anomalies","header":["#","kind","subclass"],"rows":[
["1","multi-run-session","-"],
["2","multi-run-session","-"],
["3","multi-run-session","-"]]}]},
"Coverage":{"facts":{"journal starts":"1 joined of 1 record-creating","unjoined starts":"0","sessions":"1 named · 1 extracted","idle gaps":"judged yes · near an owner turn 0","anomaly kinds":"judged 12 of 12"},"tables":[{"name":"sources","header":["#","source","state","lines","bad"],"rows":[
["1","run-state","present","-","-"],
["2","driver","present","68","1"],
["3","gates","present","0","0"],
["4","pushes","present","7","0"],
["5","git","present","-","-"],
["6","transcripts","present","-","-"],
["7","build-folder","present","-","-"]]}]}}}
```
