# Run record

**Serves:** log KICK-aFullMint-2 TOOL-aFullMint-1
**Caused-by:** KICK-aFullMint-2

Rendered from the run model by the runlog kit's `record` command. Every value below is drawn from a closed schema, so no line carries free text. Re-render it rather than edit it.

## Summary

- run-state: memory/builds/aFullMint/RUN.md
- run: 1 of 1
- start: 4e64797ff627e235905ac2d2da0e7d495c423ff2
- phase: LANDING
- terminal: no
- window: 2026-12-28T23:54:06Z to 2026-12-29T08:38:33Z
- window opened by: git
- window closed by: last-activity
- duration: 31467s · DERIVED from the window
- own commits: 0
- last own commit: -
- merged: -
- units served: 2
- sources present: 7 of 7
- owner turns: launch 1 · pre-run 0 · in-window 0 · post-close 0
- usage main: requests 215 · in 518 · out 154173 · cache-read 112777272 · cache-write 729361
- usage agent: requests 84 · in 172 · out 102061 · cache-read 5225780 · cache-write 748089
- usage workflow: requests 268 · in 538 · out 451376 · cache-read 26340850 · cache-write 3492043
- attributed calls: 591 of 813
- values withheld: 0
- commitment: sha256 a3acaed75884ca9040ce4d7d1e4cdb44db4c048c2afed77034d394b203f89e64 · lines 248

## Timeline

- events: 15 · shown 15 · elided 0
- withheld rows: verb 105 · push 17 · push-refused 0 · gate 4 · compact 1 · limit 0 · idle 0 · workflow 8

| UTC | source | event | value | phase | rc | more |
|---|---|---|---|---|---|---|
| 2026-12-28T23:49:35Z | run-state | dispatch | TOOL-aFullMint-1 | - | - | - |
| 2026-12-28T23:50:19Z | run-state | dispatch | KICK-aFullMint-2 | - | - | - |
| 2026-12-28T23:50:35Z | run-state | brief | TOOL-aFullMint-1 | - | - | - |
| 2026-12-28T23:50:38Z | run-state | brief | KICK-aFullMint-2 | - | - | - |
| 2026-12-28T23:54:06Z | run-state | phase | acef60b26a49 | RUNNING | - | - |
| 2026-12-29T00:55:22Z | run-state | dispatch | KICK-aFullMint-2 | - | - | - |
| 2026-12-29T00:55:50Z | run-state | brief | KICK-aFullMint-2 | - | - | - |
| 2026-12-29T01:02:48Z | run-state | phase | db29e8ee1b1a | REVIEWING | - | - |
| 2026-12-29T01:38:33Z | run-state | dispatch | KICK-aFullMint-2 | - | - | - |
| 2026-12-29T01:38:37Z | run-state | brief | KICK-aFullMint-2 | - | - | - |
| 2026-12-29T02:52:19Z | run-state | dispatch | KICK-aFullMint-2 | - | - | - |
| 2026-12-29T02:52:27Z | run-state | brief | KICK-aFullMint-2 | - | - | - |
| 2026-12-29T04:15:22Z | run-state | phase | a4c9b43f435a | VERIFYING | - | - |
| 2026-12-29T04:17:18Z | run-state | brief | TOOL-aFullMint-1 | - | - | - |
| 2026-12-29T08:38:33Z | run-state | phase | a4c9b43f435a | LANDING | - | - |

## Units

- units: 2 · shown 2 · aggregated no
- acts: 0 · shown 0

| order | unit | status | commits | dispatched | briefed | built |
|---|---|---|---|---|---|---|
| 1 | KICK-aFullMint-2 | CLOSED | 0 | 4 | 4 | - |
| 1 | TOOL-aFullMint-1 | CLOSED | 0 | 1 | 2 | - |

## Decisions

- entries: 2 · shown 2 · aggregated no
- trailer near-misses: 0
- decision-log rows the owner's: 0
- spec marks: owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 1
- excluded rows: proposal 0 · rescope 0 · dispatch 5 · review 2 · brief 6 · hold 0 · resume 0 · refusal 0 · fix-pass 0 · fix-of 0
- review rounds: 2 · shown 2 · aggregated no

| # | source | entries |
|---|---|---|
| 1 | decision | 1 |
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
| 1 | decision | memory/builds/aFullMint/RUN.md:60 | - |
| 2 | spec-mark | memory/builds/aFullMint/spec/2026-12-29-spec-KICK-aFullMint-2.md | - |

| # | UTC | verdict | blockers | exit |
|---|---|---|---|---|
| 1 | 2026-12-29T02:11:04Z | CLEAN WITH FIXES | 0 | - |
| 2 | 2026-12-29T04:02:32Z | CLEAN WITH FIXES | 0 | CONVERGED |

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
| 3 | refusal-loop | - |
| 4 | killed-verb | - |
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
| 2 | driver | present | 210 | 1 |
| 3 | gates | present | 4 | 0 |
| 4 | pushes | present | 17 | 0 |
| 5 | git | present | - | - |
| 6 | transcripts | present | - | - |
| 7 | build-folder | present | - | - |

## Data

```json
{"schema":1,"sections":{
"Summary":{"facts":{"run-state":"memory/builds/aFullMint/RUN.md","run":"1 of 1","start":"4e64797ff627e235905ac2d2da0e7d495c423ff2","phase":"LANDING","terminal":"no","window":"2026-12-28T23:54:06Z to 2026-12-29T08:38:33Z","window opened by":"git","window closed by":"last-activity","duration":"31467s · DERIVED from the window","own commits":"0","last own commit":"-","merged":"-","units served":"2","sources present":"7 of 7","owner turns":"launch 1 · pre-run 0 · in-window 0 · post-close 0","usage main":"requests 215 · in 518 · out 154173 · cache-read 112777272 · cache-write 729361","usage agent":"requests 84 · in 172 · out 102061 · cache-read 5225780 · cache-write 748089","usage workflow":"requests 268 · in 538 · out 451376 · cache-read 26340850 · cache-write 3492043","attributed calls":"591 of 813","values withheld":"0","commitment":"sha256 a3acaed75884ca9040ce4d7d1e4cdb44db4c048c2afed77034d394b203f89e64 · lines 248"},"tables":[]},
"Timeline":{"facts":{"events":"15 · shown 15 · elided 0","withheld rows":"verb 105 · push 17 · push-refused 0 · gate 4 · compact 1 · limit 0 · idle 0 · workflow 8"},"tables":[{"name":"events","header":["UTC","source","event","value","phase","rc","more"],"rows":[
["2026-12-28T23:49:35Z","run-state","dispatch","TOOL-aFullMint-1","-","-","-"],
["2026-12-28T23:50:19Z","run-state","dispatch","KICK-aFullMint-2","-","-","-"],
["2026-12-28T23:50:35Z","run-state","brief","TOOL-aFullMint-1","-","-","-"],
["2026-12-28T23:50:38Z","run-state","brief","KICK-aFullMint-2","-","-","-"],
["2026-12-28T23:54:06Z","run-state","phase","acef60b26a49","RUNNING","-","-"],
["2026-12-29T00:55:22Z","run-state","dispatch","KICK-aFullMint-2","-","-","-"],
["2026-12-29T00:55:50Z","run-state","brief","KICK-aFullMint-2","-","-","-"],
["2026-12-29T01:02:48Z","run-state","phase","db29e8ee1b1a","REVIEWING","-","-"],
["2026-12-29T01:38:33Z","run-state","dispatch","KICK-aFullMint-2","-","-","-"],
["2026-12-29T01:38:37Z","run-state","brief","KICK-aFullMint-2","-","-","-"],
["2026-12-29T02:52:19Z","run-state","dispatch","KICK-aFullMint-2","-","-","-"],
["2026-12-29T02:52:27Z","run-state","brief","KICK-aFullMint-2","-","-","-"],
["2026-12-29T04:15:22Z","run-state","phase","a4c9b43f435a","VERIFYING","-","-"],
["2026-12-29T04:17:18Z","run-state","brief","TOOL-aFullMint-1","-","-","-"],
["2026-12-29T08:38:33Z","run-state","phase","a4c9b43f435a","LANDING","-","-"]]}]},
"Units":{"facts":{"units":"2 · shown 2 · aggregated no","acts":"0 · shown 0"},"tables":[{"name":"units","header":["order","unit","status","commits","dispatched","briefed","built"],"rows":[
["1","KICK-aFullMint-2","CLOSED","0","4","4","-"],
["1","TOOL-aFullMint-1","CLOSED","0","1","2","-"]]}]},
"Decisions":{"facts":{"entries":"2 · shown 2 · aggregated no","trailer near-misses":"0","decision-log rows the owner's":"0","spec marks":"owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 1","excluded rows":"proposal 0 · rescope 0 · dispatch 5 · review 2 · brief 6 · hold 0 · resume 0 · refusal 0 · fix-pass 0 · fix-of 0","review rounds":"2 · shown 2 · aggregated no"},"tables":[{"name":"by-source","header":["#","source","entries"],"rows":[
["1","decision","1"],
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
["1","decision","memory/builds/aFullMint/RUN.md:60","-"],
["2","spec-mark","memory/builds/aFullMint/spec/2026-12-29-spec-KICK-aFullMint-2.md","-"]]},
{"name":"rounds","header":["#","UTC","verdict","blockers","exit"],"rows":[
["1","2026-12-29T02:11:04Z","CLEAN WITH FIXES","0","-"],
["2","2026-12-29T04:02:32Z","CLEAN WITH FIXES","0","CONVERGED"]]}]},
"Conformance":{"facts":{"items":"5 · shown 5 · aggregated no"},"tables":[{"name":"items","header":["#","item","unit","state"],"rows":[
["1","brief-before-build","-","UNJUDGEABLE"],
["2","phases-walked","-","UNMET"],
["3","green-at-close","-","MET"],
["4","keepalive-reaped","-","MET"],
["5","review-exited","-","MET"]]}]},
"Anomalies":{"facts":{"anomalies":"18 · shown 18 · aggregated no"},"tables":[{"name":"anomalies","header":["#","kind","subclass"],"rows":[
["1","no-progress","-"],
["2","out-of-band-edit","-"],
["3","refusal-loop","-"],
["4","killed-verb","-"],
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
["2","driver","present","210","1"],
["3","gates","present","4","0"],
["4","pushes","present","17","0"],
["5","git","present","-","-"],
["6","transcripts","present","-","-"],
["7","build-folder","present","-","-"]]}]}}}
```
