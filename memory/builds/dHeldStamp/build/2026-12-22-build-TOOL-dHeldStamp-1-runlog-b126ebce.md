# Run record

**Serves:** log TOOL-dHeldStamp-1..2
**Caused-by:** TOOL-dHeldStamp-1

Rendered from the run model by the runlog kit's `record` command. Every value below is drawn from a closed schema, so no line carries free text. Re-render it rather than edit it.

## Summary

- run-state: memory/builds/dHeldStamp/RUN.md
- run: 1 of 1
- start: b126ebce85d75fac19526ac6363ad6ffd769f74d
- phase: LANDING
- terminal: no
- window: 2026-12-21T22:50:37Z to 2026-12-22T03:51:09Z
- window opened by: git
- window closed by: last-activity
- duration: 18032s · DERIVED from the window
- own commits: 0
- last own commit: -
- merged: -
- units served: 2
- sources present: 7 of 7
- owner turns: launch 1 · pre-run 0 · in-window 0 · post-close 0
- usage main: requests 281 · in 562 · out 137391 · cache-read 66961044 · cache-write 549805
- usage agent: requests 43 · in 88 · out 24618 · cache-read 1809367 · cache-write 169272
- usage workflow: requests 415 · in 834 · out 253018 · cache-read 31510483 · cache-write 1376793
- attributed calls: 532 of 741
- values withheld: 0
- commitment: sha256 ec502ba9635d645cf45d2db696c3ff351ddbeb836a4b28b42096c84235b41808 · lines 166

## Timeline

- events: 11 · shown 11 · elided 0
- withheld rows: verb 73 · push 7 · push-refused 0 · gate 7 · compact 2 · limit 0 · idle 0 · workflow 7

| UTC | source | event | value | phase | rc | more |
|---|---|---|---|---|---|---|
| 2026-12-21T22:50:37Z | run-state | phase | f38077162855 | RUNNING | - | - |
| 2026-12-21T23:05:53Z | run-state | phase | a3b1644efc3d | BUILDING | - | - |
| 2026-12-21T23:06:21Z | run-state | brief | TOOL-dHeldStamp-1 | - | - | - |
| 2026-12-21T23:06:44Z | run-state | dispatch | TOOL-dHeldStamp-1 | - | - | - |
| 2026-12-21T23:19:56Z | run-state | dispatch | TOOL-dHeldStamp-1 | - | - | - |
| 2026-12-22T00:05:34Z | run-state | brief | TOOL-dHeldStamp-2 | - | - | - |
| 2026-12-22T00:06:01Z | run-state | dispatch | TOOL-dHeldStamp-2 | - | - | - |
| 2026-12-22T00:17:07Z | run-state | dispatch | TOOL-dHeldStamp-2 | - | - | - |
| 2026-12-22T00:17:26Z | run-state | dispatch | TOOL-dHeldStamp-2 | - | - | - |
| 2026-12-22T00:42:48Z | run-state | phase | c7ad2bf0696a | VERIFYING | - | - |
| 2026-12-22T03:51:09Z | run-state | phase | c7ad2bf0696a | LANDING | - | - |

## Units

- units: 2 · shown 2 · aggregated no
- acts: 0 · shown 0

| order | unit | status | commits | dispatched | briefed | built |
|---|---|---|---|---|---|---|
| 1 | TOOL-dHeldStamp-1 | CLOSED | 0 | 2 | 1 | - |
| 2 | TOOL-dHeldStamp-2 | CLOSED | 0 | 3 | 1 | - |

## Decisions

- entries: 1 · shown 1 · aggregated no
- trailer near-misses: 0
- decision-log rows the owner's: 0
- spec marks: owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 1
- excluded rows: proposal 0 · rescope 1 · dispatch 5 · review 1 · brief 2 · hold 0 · resume 0 · refusal 0 · fix-pass 0 · fix-of 0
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
| 1 | spec-mark | memory/builds/dHeldStamp/spec/2026-12-22-spec-TOOL-dHeldStamp-1.md | - |

| # | UTC | verdict | blockers | exit |
|---|---|---|---|---|
| 1 | 2026-12-21T23:42:06Z | CLEAN WITH FIXES | 0 | CONVERGED |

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

- anomalies: 11 · shown 11 · aggregated no

| # | kind | subclass |
|---|---|---|
| 1 | no-progress | - |
| 2 | out-of-band-edit | - |
| 3 | out-of-band-edit | - |
| 4 | out-of-band-edit | - |
| 5 | out-of-band-edit | - |
| 6 | refusal-loop | - |
| 7 | killed-verb | - |
| 8 | destructive-git | - |
| 9 | destructive-git | - |
| 10 | multi-run-session | - |
| 11 | multi-run-session | - |

## Coverage

- journal starts: 1 joined of 1 record-creating
- unjoined starts: 0
- sessions: 1 named · 1 extracted
- idle gaps: judged yes · near an owner turn 0
- anomaly kinds: judged 12 of 12

| # | source | state | lines | bad |
|---|---|---|---|---|
| 1 | run-state | present | - | - |
| 2 | driver | present | 145 | 0 |
| 3 | gates | present | 7 | 0 |
| 4 | pushes | present | 7 | 0 |
| 5 | git | present | - | - |
| 6 | transcripts | present | - | - |
| 7 | build-folder | present | - | - |

## Data

```json
{"schema":1,"sections":{
"Summary":{"facts":{"run-state":"memory/builds/dHeldStamp/RUN.md","run":"1 of 1","start":"b126ebce85d75fac19526ac6363ad6ffd769f74d","phase":"LANDING","terminal":"no","window":"2026-12-21T22:50:37Z to 2026-12-22T03:51:09Z","window opened by":"git","window closed by":"last-activity","duration":"18032s · DERIVED from the window","own commits":"0","last own commit":"-","merged":"-","units served":"2","sources present":"7 of 7","owner turns":"launch 1 · pre-run 0 · in-window 0 · post-close 0","usage main":"requests 281 · in 562 · out 137391 · cache-read 66961044 · cache-write 549805","usage agent":"requests 43 · in 88 · out 24618 · cache-read 1809367 · cache-write 169272","usage workflow":"requests 415 · in 834 · out 253018 · cache-read 31510483 · cache-write 1376793","attributed calls":"532 of 741","values withheld":"0","commitment":"sha256 ec502ba9635d645cf45d2db696c3ff351ddbeb836a4b28b42096c84235b41808 · lines 166"},"tables":[]},
"Timeline":{"facts":{"events":"11 · shown 11 · elided 0","withheld rows":"verb 73 · push 7 · push-refused 0 · gate 7 · compact 2 · limit 0 · idle 0 · workflow 7"},"tables":[{"name":"events","header":["UTC","source","event","value","phase","rc","more"],"rows":[
["2026-12-21T22:50:37Z","run-state","phase","f38077162855","RUNNING","-","-"],
["2026-12-21T23:05:53Z","run-state","phase","a3b1644efc3d","BUILDING","-","-"],
["2026-12-21T23:06:21Z","run-state","brief","TOOL-dHeldStamp-1","-","-","-"],
["2026-12-21T23:06:44Z","run-state","dispatch","TOOL-dHeldStamp-1","-","-","-"],
["2026-12-21T23:19:56Z","run-state","dispatch","TOOL-dHeldStamp-1","-","-","-"],
["2026-12-22T00:05:34Z","run-state","brief","TOOL-dHeldStamp-2","-","-","-"],
["2026-12-22T00:06:01Z","run-state","dispatch","TOOL-dHeldStamp-2","-","-","-"],
["2026-12-22T00:17:07Z","run-state","dispatch","TOOL-dHeldStamp-2","-","-","-"],
["2026-12-22T00:17:26Z","run-state","dispatch","TOOL-dHeldStamp-2","-","-","-"],
["2026-12-22T00:42:48Z","run-state","phase","c7ad2bf0696a","VERIFYING","-","-"],
["2026-12-22T03:51:09Z","run-state","phase","c7ad2bf0696a","LANDING","-","-"]]}]},
"Units":{"facts":{"units":"2 · shown 2 · aggregated no","acts":"0 · shown 0"},"tables":[{"name":"units","header":["order","unit","status","commits","dispatched","briefed","built"],"rows":[
["1","TOOL-dHeldStamp-1","CLOSED","0","2","1","-"],
["2","TOOL-dHeldStamp-2","CLOSED","0","3","1","-"]]}]},
"Decisions":{"facts":{"entries":"1 · shown 1 · aggregated no","trailer near-misses":"0","decision-log rows the owner's":"0","spec marks":"owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 1","excluded rows":"proposal 0 · rescope 1 · dispatch 5 · review 1 · brief 2 · hold 0 · resume 0 · refusal 0 · fix-pass 0 · fix-of 0","review rounds":"1 · shown 1 · aggregated no"},"tables":[{"name":"by-source","header":["#","source","entries"],"rows":[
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
["1","spec-mark","memory/builds/dHeldStamp/spec/2026-12-22-spec-TOOL-dHeldStamp-1.md","-"]]},
{"name":"rounds","header":["#","UTC","verdict","blockers","exit"],"rows":[
["1","2026-12-21T23:42:06Z","CLEAN WITH FIXES","0","CONVERGED"]]}]},
"Conformance":{"facts":{"items":"5 · shown 5 · aggregated no"},"tables":[{"name":"items","header":["#","item","unit","state"],"rows":[
["1","brief-before-build","-","UNJUDGEABLE"],
["2","phases-walked","-","MET"],
["3","green-at-close","-","UNMET"],
["4","keepalive-reaped","-","MET"],
["5","review-exited","-","MET"]]}]},
"Anomalies":{"facts":{"anomalies":"11 · shown 11 · aggregated no"},"tables":[{"name":"anomalies","header":["#","kind","subclass"],"rows":[
["1","no-progress","-"],
["2","out-of-band-edit","-"],
["3","out-of-band-edit","-"],
["4","out-of-band-edit","-"],
["5","out-of-band-edit","-"],
["6","refusal-loop","-"],
["7","killed-verb","-"],
["8","destructive-git","-"],
["9","destructive-git","-"],
["10","multi-run-session","-"],
["11","multi-run-session","-"]]}]},
"Coverage":{"facts":{"journal starts":"1 joined of 1 record-creating","unjoined starts":"0","sessions":"1 named · 1 extracted","idle gaps":"judged yes · near an owner turn 0","anomaly kinds":"judged 12 of 12"},"tables":[{"name":"sources","header":["#","source","state","lines","bad"],"rows":[
["1","run-state","present","-","-"],
["2","driver","present","145","0"],
["3","gates","present","7","0"],
["4","pushes","present","7","0"],
["5","git","present","-","-"],
["6","transcripts","present","-","-"],
["7","build-folder","present","-","-"]]}]}}}
```
