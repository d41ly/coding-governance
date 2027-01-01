# Run record

**Serves:** log TOOL-aForeignRunner-1..3
**Caused-by:** TOOL-aForeignRunner-1

Rendered from the run model by the runlog kit's `record` command. Every value below is drawn from a closed schema, so no line carries free text. Re-render it rather than edit it.

## Summary

- run-state: memory/builds/aForeignRunner/RUN.md
- run: 1 of 1
- start: 72b06bddceaf88f2b5cd2ac3e60f61ca101c9b11
- phase: LANDING
- terminal: no
- window: 2026-12-30T09:48:33Z to 2026-12-30T18:56:55Z
- window opened by: git
- window closed by: last-activity
- duration: 32902s · DERIVED from the window
- own commits: 0
- last own commit: -
- merged: -
- units served: 3
- sources present: 7 of 7
- owner turns: launch 1 · pre-run 0 · in-window 0 · post-close 0
- usage main: requests 221 · in 534 · out 143304 · cache-read 125411578 · cache-write 634441
- usage agent: requests 72 · in 144 · out 89018 · cache-read 4165585 · cache-write 919680
- usage workflow: requests 241 · in 486 · out 421047 · cache-read 42234611 · cache-write 3857983
- attributed calls: 440 of 797
- values withheld: 0
- commitment: sha256 4e5f3ae059c06dfde69533cbd177c8e2677f5324972263d55c82bc14b3ddb78d · lines 239

## Timeline

- events: 11 · shown 11 · elided 0
- withheld rows: verb 98 · push 20 · push-refused 0 · gate 3 · compact 1 · limit 0 · idle 0 · workflow 6

| UTC | source | event | value | phase | rc | more |
|---|---|---|---|---|---|---|
| 2026-12-30T09:48:33Z | run-state | phase | b709f77b2e18 | RUNNING | - | - |
| 2026-12-30T10:29:11Z | run-state | dispatch | TOOL-aForeignRunner-1 | - | - | - |
| 2026-12-30T10:29:29Z | run-state | brief | TOOL-aForeignRunner-1 | - | - | - |
| 2026-12-30T10:58:43Z | run-state | dispatch | TOOL-aForeignRunner-2 | - | - | - |
| 2026-12-30T10:58:46Z | run-state | brief | TOOL-aForeignRunner-2 | - | - | - |
| 2026-12-30T11:17:46Z | run-state | dispatch | TOOL-aForeignRunner-3 | - | - | - |
| 2026-12-30T11:17:49Z | run-state | brief | TOOL-aForeignRunner-3 | - | - | - |
| 2026-12-30T13:24:38Z | run-state | dispatch | TOOL-aForeignRunner-1 | - | - | - |
| 2026-12-30T13:24:41Z | run-state | brief | TOOL-aForeignRunner-1 | - | - | - |
| 2026-12-30T14:57:51Z | run-state | phase | 9d4f07bf3270 | VERIFYING | - | - |
| 2026-12-30T18:56:55Z | run-state | phase | 9d4f07bf3270 | LANDING | - | - |

## Units

- units: 3 · shown 3 · aggregated no
- acts: 0 · shown 0

| order | unit | status | commits | dispatched | briefed | built |
|---|---|---|---|---|---|---|
| 1 | TOOL-aForeignRunner-1 | CLOSED | 0 | 2 | 2 | - |
| 1 | TOOL-aForeignRunner-2 | CLOSED | 0 | 1 | 1 | - |
| 1 | TOOL-aForeignRunner-3 | CLOSED | 0 | 1 | 1 | - |

## Decisions

- entries: 2 · shown 2 · aggregated no
- trailer near-misses: 0
- decision-log rows the owner's: 0
- spec marks: owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 2
- excluded rows: proposal 0 · rescope 0 · dispatch 4 · review 1 · brief 4 · hold 0 · resume 0 · refusal 0 · fix-pass 0 · fix-of 0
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
| 11 | spec-mark | 2 |
| 12 | decision-log | 0 |
| 13 | ledger | 0 |

| # | source | ref | verdict |
|---|---|---|---|
| 1 | spec-mark | memory/builds/aForeignRunner/spec/2026-12-30-spec-TOOL-aForeignRunner-3.md | - |
| 2 | spec-mark | memory/builds/aForeignRunner/spec/2026-12-30-spec-TOOL-aForeignRunner-3.md | - |

| # | UTC | verdict | blockers | exit |
|---|---|---|---|---|
| 1 | 2026-12-30T14:19:43Z | CLEAN WITH FIXES | 0 | CONVERGED |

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

- anomalies: 18 · shown 18 · aggregated no

| # | kind | subclass |
|---|---|---|
| 1 | no-progress | - |
| 2 | out-of-band-edit | - |
| 3 | out-of-band-edit | - |
| 4 | destructive-git | - |
| 5 | destructive-git | - |
| 6 | destructive-git | - |
| 7 | destructive-git | - |
| 8 | destructive-git | - |
| 9 | destructive-git | - |
| 10 | destructive-git | - |
| 11 | destructive-git | - |
| 12 | destructive-git | - |
| 13 | destructive-git | - |
| 14 | destructive-git | - |
| 15 | destructive-git | - |
| 16 | multi-run-session | - |
| 17 | multi-run-session | - |
| 18 | multi-run-session | - |

## Coverage

- journal starts: 1 joined of 1 record-creating
- unjoined starts: 0
- sessions: 1 named · 1 extracted
- idle gaps: judged yes · near an owner turn 0
- anomaly kinds: judged 12 of 12

| # | source | state | lines | bad |
|---|---|---|---|---|
| 1 | run-state | present | - | - |
| 2 | driver | present | 196 | 1 |
| 3 | gates | present | 3 | 0 |
| 4 | pushes | present | 20 | 0 |
| 5 | git | present | - | - |
| 6 | transcripts | present | - | - |
| 7 | build-folder | present | - | - |

## Data

```json
{"schema":1,"sections":{
"Summary":{"facts":{"run-state":"memory/builds/aForeignRunner/RUN.md","run":"1 of 1","start":"72b06bddceaf88f2b5cd2ac3e60f61ca101c9b11","phase":"LANDING","terminal":"no","window":"2026-12-30T09:48:33Z to 2026-12-30T18:56:55Z","window opened by":"git","window closed by":"last-activity","duration":"32902s · DERIVED from the window","own commits":"0","last own commit":"-","merged":"-","units served":"3","sources present":"7 of 7","owner turns":"launch 1 · pre-run 0 · in-window 0 · post-close 0","usage main":"requests 221 · in 534 · out 143304 · cache-read 125411578 · cache-write 634441","usage agent":"requests 72 · in 144 · out 89018 · cache-read 4165585 · cache-write 919680","usage workflow":"requests 241 · in 486 · out 421047 · cache-read 42234611 · cache-write 3857983","attributed calls":"440 of 797","values withheld":"0","commitment":"sha256 4e5f3ae059c06dfde69533cbd177c8e2677f5324972263d55c82bc14b3ddb78d · lines 239"},"tables":[]},
"Timeline":{"facts":{"events":"11 · shown 11 · elided 0","withheld rows":"verb 98 · push 20 · push-refused 0 · gate 3 · compact 1 · limit 0 · idle 0 · workflow 6"},"tables":[{"name":"events","header":["UTC","source","event","value","phase","rc","more"],"rows":[
["2026-12-30T09:48:33Z","run-state","phase","b709f77b2e18","RUNNING","-","-"],
["2026-12-30T10:29:11Z","run-state","dispatch","TOOL-aForeignRunner-1","-","-","-"],
["2026-12-30T10:29:29Z","run-state","brief","TOOL-aForeignRunner-1","-","-","-"],
["2026-12-30T10:58:43Z","run-state","dispatch","TOOL-aForeignRunner-2","-","-","-"],
["2026-12-30T10:58:46Z","run-state","brief","TOOL-aForeignRunner-2","-","-","-"],
["2026-12-30T11:17:46Z","run-state","dispatch","TOOL-aForeignRunner-3","-","-","-"],
["2026-12-30T11:17:49Z","run-state","brief","TOOL-aForeignRunner-3","-","-","-"],
["2026-12-30T13:24:38Z","run-state","dispatch","TOOL-aForeignRunner-1","-","-","-"],
["2026-12-30T13:24:41Z","run-state","brief","TOOL-aForeignRunner-1","-","-","-"],
["2026-12-30T14:57:51Z","run-state","phase","9d4f07bf3270","VERIFYING","-","-"],
["2026-12-30T18:56:55Z","run-state","phase","9d4f07bf3270","LANDING","-","-"]]}]},
"Units":{"facts":{"units":"3 · shown 3 · aggregated no","acts":"0 · shown 0"},"tables":[{"name":"units","header":["order","unit","status","commits","dispatched","briefed","built"],"rows":[
["1","TOOL-aForeignRunner-1","CLOSED","0","2","2","-"],
["1","TOOL-aForeignRunner-2","CLOSED","0","1","1","-"],
["1","TOOL-aForeignRunner-3","CLOSED","0","1","1","-"]]}]},
"Decisions":{"facts":{"entries":"2 · shown 2 · aggregated no","trailer near-misses":"0","decision-log rows the owner's":"0","spec marks":"owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 2","excluded rows":"proposal 0 · rescope 0 · dispatch 4 · review 1 · brief 4 · hold 0 · resume 0 · refusal 0 · fix-pass 0 · fix-of 0","review rounds":"1 · shown 1 · aggregated no"},"tables":[{"name":"by-source","header":["#","source","entries"],"rows":[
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
["11","spec-mark","2"],
["12","decision-log","0"],
["13","ledger","0"]]},
{"name":"entries","header":["#","source","ref","verdict"],"rows":[
["1","spec-mark","memory/builds/aForeignRunner/spec/2026-12-30-spec-TOOL-aForeignRunner-3.md","-"],
["2","spec-mark","memory/builds/aForeignRunner/spec/2026-12-30-spec-TOOL-aForeignRunner-3.md","-"]]},
{"name":"rounds","header":["#","UTC","verdict","blockers","exit"],"rows":[
["1","2026-12-30T14:19:43Z","CLEAN WITH FIXES","0","CONVERGED"]]}]},
"Conformance":{"facts":{"items":"5 · shown 5 · aggregated no"},"tables":[{"name":"items","header":["#","item","unit","state"],"rows":[
["1","brief-before-build","-","UNJUDGEABLE"],
["2","phases-walked","-","UNMET"],
["3","green-at-close","-","MET"],
["4","keepalive-reaped","-","MET"],
["5","review-exited","-","MET"]]}]},
"Anomalies":{"facts":{"anomalies":"18 · shown 18 · aggregated no"},"tables":[{"name":"anomalies","header":["#","kind","subclass"],"rows":[
["1","no-progress","-"],
["2","out-of-band-edit","-"],
["3","out-of-band-edit","-"],
["4","destructive-git","-"],
["5","destructive-git","-"],
["6","destructive-git","-"],
["7","destructive-git","-"],
["8","destructive-git","-"],
["9","destructive-git","-"],
["10","destructive-git","-"],
["11","destructive-git","-"],
["12","destructive-git","-"],
["13","destructive-git","-"],
["14","destructive-git","-"],
["15","destructive-git","-"],
["16","multi-run-session","-"],
["17","multi-run-session","-"],
["18","multi-run-session","-"]]}]},
"Coverage":{"facts":{"journal starts":"1 joined of 1 record-creating","unjoined starts":"0","sessions":"1 named · 1 extracted","idle gaps":"judged yes · near an owner turn 0","anomaly kinds":"judged 12 of 12"},"tables":[{"name":"sources","header":["#","source","state","lines","bad"],"rows":[
["1","run-state","present","-","-"],
["2","driver","present","196","1"],
["3","gates","present","3","0"],
["4","pushes","present","20","0"],
["5","git","present","-","-"],
["6","transcripts","present","-","-"],
["7","build-folder","present","-","-"]]}]}}}
```
