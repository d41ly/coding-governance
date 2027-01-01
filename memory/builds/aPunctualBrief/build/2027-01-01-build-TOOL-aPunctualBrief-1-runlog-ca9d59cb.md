# Run record

**Serves:** log TOOL-aPunctualBrief-1..3
**Caused-by:** TOOL-aPunctualBrief-1

Rendered from the run model by the runlog kit's `record` command. Every value below is drawn from a closed schema, so no line carries free text. Re-render it rather than edit it.

## Summary

- run-state: memory/builds/aPunctualBrief/RUN.md
- run: 1 of 1
- start: ca9d59cb2e79e2e8976a9e6dbe60907c06ba654d
- phase: LANDING
- terminal: no
- window: 2027-01-01T12:00:47Z to 2027-01-01T18:08:23Z
- window opened by: git
- window closed by: last-activity
- duration: 22056s · DERIVED from the window
- own commits: 0
- last own commit: -
- merged: -
- units served: 3
- sources present: 7 of 7
- owner turns: launch 1 · pre-run 0 · in-window 0 · post-close 0
- usage main: requests 210 · in 538 · out 127461 · cache-read 150877251 · cache-write 427426
- usage agent: requests 287 · in 584 · out 409005 · cache-read 37521778 · cache-write 3403000
- usage workflow: requests 120 · in 248 · out 174036 · cache-read 7101685 · cache-write 2037294
- attributed calls: 498 of 870
- values withheld: 0
- commitment: sha256 5d8c6cf4e572e899723e63979d2176dc36d508c098f652b38678beec17ecd918 · lines 247

## Timeline

- events: 17 · shown 17 · elided 0
- withheld rows: verb 103 · push 19 · push-refused 0 · gate 3 · compact 0 · limit 0 · idle 0 · workflow 2

| UTC | source | event | value | phase | rc | more |
|---|---|---|---|---|---|---|
| 2027-01-01T12:00:47Z | run-state | phase | e49ce6a11dff | RUNNING | - | - |
| 2027-01-01T12:35:38Z | run-state | dispatch | TOOL-aPunctualBrief-1 | - | - | - |
| 2027-01-01T12:36:04Z | run-state | brief | TOOL-aPunctualBrief-1 | - | - | - |
| 2027-01-01T12:36:26Z | run-state | phase | ca9d59cb2e79 | BUILDING | - | - |
| 2027-01-01T13:12:48Z | run-state | dispatch | TOOL-aPunctualBrief-2 | - | - | - |
| 2027-01-01T13:12:51Z | run-state | brief | TOOL-aPunctualBrief-2 | - | - | - |
| 2027-01-01T13:35:25Z | run-state | dispatch | TOOL-aPunctualBrief-3 | - | - | - |
| 2027-01-01T13:35:28Z | run-state | brief | TOOL-aPunctualBrief-3 | - | - | - |
| 2027-01-01T14:41:38Z | run-state | dispatch | TOOL-aPunctualBrief-3 | - | - | - |
| 2027-01-01T14:41:48Z | run-state | brief | TOOL-aPunctualBrief-3 | - | - | - |
| 2027-01-01T15:26:38Z | run-state | dispatch | TOOL-aPunctualBrief-1 | - | - | - |
| 2027-01-01T15:26:41Z | run-state | brief | TOOL-aPunctualBrief-1 | - | - | - |
| 2027-01-01T15:30:27Z | run-state | brief | TOOL-aPunctualBrief-1 | - | - | - |
| 2027-01-01T15:56:29Z | run-state | phase | be4f3e613349 | VERIFYING | - | - |
| 2027-01-01T16:04:05Z | run-state | dispatch | TOOL-aPunctualBrief-2 | - | - | - |
| 2027-01-01T16:04:08Z | run-state | brief | TOOL-aPunctualBrief-2 | - | - | - |
| 2027-01-01T18:08:23Z | run-state | phase | be4f3e613349 | LANDING | - | - |

## Units

- units: 3 · shown 3 · aggregated no
- acts: 0 · shown 0

| order | unit | status | commits | dispatched | briefed | built |
|---|---|---|---|---|---|---|
| 1 | TOOL-aPunctualBrief-1 | CLOSED | 0 | 2 | 3 | - |
| 2 | TOOL-aPunctualBrief-2 | CLOSED | 0 | 2 | 2 | - |
| 2 | TOOL-aPunctualBrief-3 | CLOSED | 0 | 2 | 2 | - |

## Decisions

- entries: 0 · shown 0 · aggregated no
- trailer near-misses: 0
- decision-log rows the owner's: 0
- spec marks: owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 0
- excluded rows: proposal 0 · rescope 0 · dispatch 6 · review 2 · brief 7 · hold 0 · resume 0 · refusal 0 · fix-pass 4 · fix-of 0
- review rounds: 2 · shown 2 · aggregated no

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
| 1 | 2027-01-01T15:11:22Z | CLEAN WITH FIXES | 0 | - |
| 2 | 2027-01-01T15:47:59Z | CLEAN WITH FIXES | 0 | CONVERGED |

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
| 5 | destructive-git | - |
| 6 | multi-run-session | - |
| 7 | multi-run-session | - |
| 8 | multi-run-session | - |

## Coverage

- journal starts: 1 joined of 1 record-creating
- unjoined starts: 0
- sessions: 1 named · 1 extracted
- idle gaps: judged yes · near an owner turn 0
- anomaly kinds: judged 12 of 12

| # | source | state | lines | bad |
|---|---|---|---|---|
| 1 | run-state | present | - | - |
| 2 | driver | present | 206 | 1 |
| 3 | gates | present | 3 | 0 |
| 4 | pushes | present | 19 | 0 |
| 5 | git | present | - | - |
| 6 | transcripts | present | - | - |
| 7 | build-folder | present | - | - |

## Data

```json
{"schema":1,"sections":{
"Summary":{"facts":{"run-state":"memory/builds/aPunctualBrief/RUN.md","run":"1 of 1","start":"ca9d59cb2e79e2e8976a9e6dbe60907c06ba654d","phase":"LANDING","terminal":"no","window":"2027-01-01T12:00:47Z to 2027-01-01T18:08:23Z","window opened by":"git","window closed by":"last-activity","duration":"22056s · DERIVED from the window","own commits":"0","last own commit":"-","merged":"-","units served":"3","sources present":"7 of 7","owner turns":"launch 1 · pre-run 0 · in-window 0 · post-close 0","usage main":"requests 210 · in 538 · out 127461 · cache-read 150877251 · cache-write 427426","usage agent":"requests 287 · in 584 · out 409005 · cache-read 37521778 · cache-write 3403000","usage workflow":"requests 120 · in 248 · out 174036 · cache-read 7101685 · cache-write 2037294","attributed calls":"498 of 870","values withheld":"0","commitment":"sha256 5d8c6cf4e572e899723e63979d2176dc36d508c098f652b38678beec17ecd918 · lines 247"},"tables":[]},
"Timeline":{"facts":{"events":"17 · shown 17 · elided 0","withheld rows":"verb 103 · push 19 · push-refused 0 · gate 3 · compact 0 · limit 0 · idle 0 · workflow 2"},"tables":[{"name":"events","header":["UTC","source","event","value","phase","rc","more"],"rows":[
["2027-01-01T12:00:47Z","run-state","phase","e49ce6a11dff","RUNNING","-","-"],
["2027-01-01T12:35:38Z","run-state","dispatch","TOOL-aPunctualBrief-1","-","-","-"],
["2027-01-01T12:36:04Z","run-state","brief","TOOL-aPunctualBrief-1","-","-","-"],
["2027-01-01T12:36:26Z","run-state","phase","ca9d59cb2e79","BUILDING","-","-"],
["2027-01-01T13:12:48Z","run-state","dispatch","TOOL-aPunctualBrief-2","-","-","-"],
["2027-01-01T13:12:51Z","run-state","brief","TOOL-aPunctualBrief-2","-","-","-"],
["2027-01-01T13:35:25Z","run-state","dispatch","TOOL-aPunctualBrief-3","-","-","-"],
["2027-01-01T13:35:28Z","run-state","brief","TOOL-aPunctualBrief-3","-","-","-"],
["2027-01-01T14:41:38Z","run-state","dispatch","TOOL-aPunctualBrief-3","-","-","-"],
["2027-01-01T14:41:48Z","run-state","brief","TOOL-aPunctualBrief-3","-","-","-"],
["2027-01-01T15:26:38Z","run-state","dispatch","TOOL-aPunctualBrief-1","-","-","-"],
["2027-01-01T15:26:41Z","run-state","brief","TOOL-aPunctualBrief-1","-","-","-"],
["2027-01-01T15:30:27Z","run-state","brief","TOOL-aPunctualBrief-1","-","-","-"],
["2027-01-01T15:56:29Z","run-state","phase","be4f3e613349","VERIFYING","-","-"],
["2027-01-01T16:04:05Z","run-state","dispatch","TOOL-aPunctualBrief-2","-","-","-"],
["2027-01-01T16:04:08Z","run-state","brief","TOOL-aPunctualBrief-2","-","-","-"],
["2027-01-01T18:08:23Z","run-state","phase","be4f3e613349","LANDING","-","-"]]}]},
"Units":{"facts":{"units":"3 · shown 3 · aggregated no","acts":"0 · shown 0"},"tables":[{"name":"units","header":["order","unit","status","commits","dispatched","briefed","built"],"rows":[
["1","TOOL-aPunctualBrief-1","CLOSED","0","2","3","-"],
["2","TOOL-aPunctualBrief-2","CLOSED","0","2","2","-"],
["2","TOOL-aPunctualBrief-3","CLOSED","0","2","2","-"]]}]},
"Decisions":{"facts":{"entries":"0 · shown 0 · aggregated no","trailer near-misses":"0","decision-log rows the owner's":"0","spec marks":"owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 0","excluded rows":"proposal 0 · rescope 0 · dispatch 6 · review 2 · brief 7 · hold 0 · resume 0 · refusal 0 · fix-pass 4 · fix-of 0","review rounds":"2 · shown 2 · aggregated no"},"tables":[{"name":"by-source","header":["#","source","entries"],"rows":[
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
["1","2027-01-01T15:11:22Z","CLEAN WITH FIXES","0","-"],
["2","2027-01-01T15:47:59Z","CLEAN WITH FIXES","0","CONVERGED"]]}]},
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
["5","destructive-git","-"],
["6","multi-run-session","-"],
["7","multi-run-session","-"],
["8","multi-run-session","-"]]}]},
"Coverage":{"facts":{"journal starts":"1 joined of 1 record-creating","unjoined starts":"0","sessions":"1 named · 1 extracted","idle gaps":"judged yes · near an owner turn 0","anomaly kinds":"judged 12 of 12"},"tables":[{"name":"sources","header":["#","source","state","lines","bad"],"rows":[
["1","run-state","present","-","-"],
["2","driver","present","206","1"],
["3","gates","present","3","0"],
["4","pushes","present","19","0"],
["5","git","present","-","-"],
["6","transcripts","present","-","-"],
["7","build-folder","present","-","-"]]}]}}}
```
