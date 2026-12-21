# Run record

**Serves:** log TOOL-dLeanLanding-1..5
**Caused-by:** TOOL-dLeanLanding-1

Rendered from the run model by the runlog kit's `record` command. Every value below is drawn from a closed schema, so no line carries free text. Re-render it rather than edit it.

## Summary

- run-state: memory/builds/dLeanLanding/RUN.md
- run: 1 of 1
- start: 68acad84fa1f5e07f9e49db9cd3b2ea3e581e3e0
- phase: LANDING
- terminal: no
- window: 2026-12-20T20:29:39Z to 2026-12-21T04:42:34Z
- window opened by: git
- window closed by: last-activity
- duration: 29575s · DERIVED from the window
- own commits: 0
- last own commit: -
- merged: -
- units served: 5
- sources present: 7 of 7
- owner turns: launch 1 · pre-run 1 · in-window 0 · post-close 0
- usage main: requests 455 · in 910 · out 305052 · cache-read 111502863 · cache-write 1695680
- usage agent: requests 205 · in 420 · out 145274 · cache-read 16867762 · cache-write 727480
- usage workflow: requests 1171 · in 2346 · out 886075 · cache-read 159989828 · cache-write 3794229
- attributed calls: 1274 of 1969
- values withheld: 0
- commitment: sha256 0052d4a07feac6ebf21a840baf922a510ebda73e5a287c28135f32d5f8a02a31 · lines 328

## Timeline

- events: 21 · shown 21 · elided 0
- withheld rows: verb 146 · push 13 · push-refused 0 · gate 10 · compact 5 · limit 0 · idle 1 · workflow 14

| UTC | source | event | value | phase | rc | more |
|---|---|---|---|---|---|---|
| 2026-12-20T20:29:39Z | run-state | phase | 8350e9ec10fd | RUNNING | - | - |
| 2026-12-20T20:33:58Z | run-state | phase | 1fadd55469f7 | SPECCING | - | - |
| 2026-12-20T21:04:05Z | run-state | brief | TOOL-dLeanLanding-1 | - | - | - |
| 2026-12-20T21:04:07Z | run-state | brief | TOOL-dLeanLanding-2 | - | - | - |
| 2026-12-20T21:07:14Z | run-state | dispatch | TOOL-dLeanLanding-1 | - | - | - |
| 2026-12-20T21:09:08Z | run-state | dispatch | TOOL-dLeanLanding-2 | - | - | - |
| 2026-12-20T21:10:05Z | run-state | phase | baae6e5f1eca | BUILDING | - | - |
| 2026-12-20T21:37:12Z | run-state | dispatch | TOOL-dLeanLanding-2 | - | - | - |
| 2026-12-20T22:00:10Z | run-state | dispatch | TOOL-dLeanLanding-1 | - | - | - |
| 2026-12-20T22:01:43Z | run-state | dispatch | TOOL-dLeanLanding-2 | - | - | - |
| 2026-12-20T22:25:09Z | run-state | brief | TOOL-dLeanLanding-3 | - | - | - |
| 2026-12-20T22:25:11Z | run-state | brief | TOOL-dLeanLanding-4 | - | - | - |
| 2026-12-20T22:29:47Z | run-state | dispatch | TOOL-dLeanLanding-3 | - | - | - |
| 2026-12-20T22:31:19Z | run-state | dispatch | TOOL-dLeanLanding-4 | - | - | - |
| 2026-12-20T23:51:09Z | run-state | dispatch | TOOL-dLeanLanding-3 | - | - | - |
| 2026-12-21T00:58:48Z | run-state | brief | TOOL-dLeanLanding-5 | - | - | - |
| 2026-12-21T01:02:46Z | run-state | dispatch | TOOL-dLeanLanding-5 | - | - | - |
| 2026-12-21T01:46:15Z | run-state | phase | dbf12ba830db | VERIFYING | - | - |
| 2026-12-21T01:47:58Z | run-state | phase | 89bee747fb32 | HELD | - | - |
| 2026-12-21T03:00:16Z | run-state | phase | 32e8daf83ac4 | VERIFYING | - | - |
| 2026-12-21T04:42:34Z | run-state | phase | 32e8daf83ac4 | LANDING | - | - |

## Units

- units: 5 · shown 5 · aggregated no

| order | unit | status | commits | dispatched | briefed | built |
|---|---|---|---|---|---|---|
| 1 | TOOL-dLeanLanding-1 | CLOSED | 0 | 2 | 1 | - |
| 1 | TOOL-dLeanLanding-2 | CLOSED | 0 | 3 | 1 | - |
| 2 | TOOL-dLeanLanding-3 | CLOSED | 0 | 2 | 1 | - |
| 2 | TOOL-dLeanLanding-4 | CLOSED | 0 | 1 | 1 | - |
| 3 | TOOL-dLeanLanding-5 | CLOSED | 0 | 1 | 1 | - |

## Decisions

- entries: 8 · shown 8 · aggregated no
- trailer near-misses: 0
- decision-log rows the owner's: 0
- spec marks: owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 7
- excluded rows: proposal 0 · rescope 1 · dispatch 9 · review 2 · brief 5 · hold 1 · resume 1 · refusal 0 · fix-pass 3 · fix-of 0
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
| 11 | spec-mark | 7 |
| 12 | decision-log | 0 |
| 13 | ledger | 0 |

| # | source | ref | verdict |
|---|---|---|---|
| 1 | decision | memory/builds/dLeanLanding/RUN.md:94 | - |
| 2 | spec-mark | memory/builds/dLeanLanding/spec/2026-12-20-spec-TOOL-dLeanLanding-1.md | - |
| 3 | spec-mark | memory/builds/dLeanLanding/spec/2026-12-20-spec-TOOL-dLeanLanding-1.md | - |
| 4 | spec-mark | memory/builds/dLeanLanding/spec/2026-12-20-spec-TOOL-dLeanLanding-1.md | - |
| 5 | spec-mark | memory/builds/dLeanLanding/spec/2026-12-20-spec-TOOL-dLeanLanding-2.md | - |
| 6 | spec-mark | memory/builds/dLeanLanding/spec/2026-12-20-spec-TOOL-dLeanLanding-2.md | - |
| 7 | spec-mark | memory/builds/dLeanLanding/spec/2026-12-20-spec-TOOL-dLeanLanding-2.md | - |
| 8 | spec-mark | memory/builds/dLeanLanding/spec/2026-12-20-spec-TOOL-dLeanLanding-3.md | - |

| # | UTC | verdict | blockers | exit |
|---|---|---|---|---|
| 1 | 2026-12-20T23:46:55Z | CLEAN WITH FIXES | 0 | - |
| 2 | 2026-12-21T00:28:54Z | CLEAN | 0 | CONVERGED |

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

- anomalies: 30 · shown 0 · aggregated yes

| # | kind | subclass | count |
|---|---|---|---|
| 1 | no-progress | - | 1 |
| 2 | out-of-band-edit | - | 3 |
| 3 | refusal-loop | - | 1 |
| 4 | killed-verb | - | 1 |
| 5 | destructive-git | - | 21 |
| 6 | idle-gap | - | 1 |
| 7 | multi-run-session | - | 2 |

## Coverage

- journal starts: 1 joined of 1 record-creating
- unjoined starts: 0
- sessions: 1 named · 1 extracted
- idle gaps: judged yes · near an owner turn 0
- anomaly kinds: judged 12 of 12

| # | source | state | lines | bad |
|---|---|---|---|---|
| 1 | run-state | present | - | - |
| 2 | driver | present | 292 | 0 |
| 3 | gates | present | 10 | 0 |
| 4 | pushes | present | 13 | 0 |
| 5 | git | present | - | - |
| 6 | transcripts | present | - | - |
| 7 | build-folder | present | - | - |

## Data

```json
{"schema":1,"sections":{
"Summary":{"facts":{"run-state":"memory/builds/dLeanLanding/RUN.md","run":"1 of 1","start":"68acad84fa1f5e07f9e49db9cd3b2ea3e581e3e0","phase":"LANDING","terminal":"no","window":"2026-12-20T20:29:39Z to 2026-12-21T04:42:34Z","window opened by":"git","window closed by":"last-activity","duration":"29575s · DERIVED from the window","own commits":"0","last own commit":"-","merged":"-","units served":"5","sources present":"7 of 7","owner turns":"launch 1 · pre-run 1 · in-window 0 · post-close 0","usage main":"requests 455 · in 910 · out 305052 · cache-read 111502863 · cache-write 1695680","usage agent":"requests 205 · in 420 · out 145274 · cache-read 16867762 · cache-write 727480","usage workflow":"requests 1171 · in 2346 · out 886075 · cache-read 159989828 · cache-write 3794229","attributed calls":"1274 of 1969","values withheld":"0","commitment":"sha256 0052d4a07feac6ebf21a840baf922a510ebda73e5a287c28135f32d5f8a02a31 · lines 328"},"tables":[]},
"Timeline":{"facts":{"events":"21 · shown 21 · elided 0","withheld rows":"verb 146 · push 13 · push-refused 0 · gate 10 · compact 5 · limit 0 · idle 1 · workflow 14"},"tables":[{"name":"events","header":["UTC","source","event","value","phase","rc","more"],"rows":[
["2026-12-20T20:29:39Z","run-state","phase","8350e9ec10fd","RUNNING","-","-"],
["2026-12-20T20:33:58Z","run-state","phase","1fadd55469f7","SPECCING","-","-"],
["2026-12-20T21:04:05Z","run-state","brief","TOOL-dLeanLanding-1","-","-","-"],
["2026-12-20T21:04:07Z","run-state","brief","TOOL-dLeanLanding-2","-","-","-"],
["2026-12-20T21:07:14Z","run-state","dispatch","TOOL-dLeanLanding-1","-","-","-"],
["2026-12-20T21:09:08Z","run-state","dispatch","TOOL-dLeanLanding-2","-","-","-"],
["2026-12-20T21:10:05Z","run-state","phase","baae6e5f1eca","BUILDING","-","-"],
["2026-12-20T21:37:12Z","run-state","dispatch","TOOL-dLeanLanding-2","-","-","-"],
["2026-12-20T22:00:10Z","run-state","dispatch","TOOL-dLeanLanding-1","-","-","-"],
["2026-12-20T22:01:43Z","run-state","dispatch","TOOL-dLeanLanding-2","-","-","-"],
["2026-12-20T22:25:09Z","run-state","brief","TOOL-dLeanLanding-3","-","-","-"],
["2026-12-20T22:25:11Z","run-state","brief","TOOL-dLeanLanding-4","-","-","-"],
["2026-12-20T22:29:47Z","run-state","dispatch","TOOL-dLeanLanding-3","-","-","-"],
["2026-12-20T22:31:19Z","run-state","dispatch","TOOL-dLeanLanding-4","-","-","-"],
["2026-12-20T23:51:09Z","run-state","dispatch","TOOL-dLeanLanding-3","-","-","-"],
["2026-12-21T00:58:48Z","run-state","brief","TOOL-dLeanLanding-5","-","-","-"],
["2026-12-21T01:02:46Z","run-state","dispatch","TOOL-dLeanLanding-5","-","-","-"],
["2026-12-21T01:46:15Z","run-state","phase","dbf12ba830db","VERIFYING","-","-"],
["2026-12-21T01:47:58Z","run-state","phase","89bee747fb32","HELD","-","-"],
["2026-12-21T03:00:16Z","run-state","phase","32e8daf83ac4","VERIFYING","-","-"],
["2026-12-21T04:42:34Z","run-state","phase","32e8daf83ac4","LANDING","-","-"]]}]},
"Units":{"facts":{"units":"5 · shown 5 · aggregated no"},"tables":[{"name":"units","header":["order","unit","status","commits","dispatched","briefed","built"],"rows":[
["1","TOOL-dLeanLanding-1","CLOSED","0","2","1","-"],
["1","TOOL-dLeanLanding-2","CLOSED","0","3","1","-"],
["2","TOOL-dLeanLanding-3","CLOSED","0","2","1","-"],
["2","TOOL-dLeanLanding-4","CLOSED","0","1","1","-"],
["3","TOOL-dLeanLanding-5","CLOSED","0","1","1","-"]]}]},
"Decisions":{"facts":{"entries":"8 · shown 8 · aggregated no","trailer near-misses":"0","decision-log rows the owner's":"0","spec marks":"owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 7","excluded rows":"proposal 0 · rescope 1 · dispatch 9 · review 2 · brief 5 · hold 1 · resume 1 · refusal 0 · fix-pass 3 · fix-of 0","review rounds":"2 · shown 2 · aggregated no"},"tables":[{"name":"by-source","header":["#","source","entries"],"rows":[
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
["11","spec-mark","7"],
["12","decision-log","0"],
["13","ledger","0"]]},
{"name":"entries","header":["#","source","ref","verdict"],"rows":[
["1","decision","memory/builds/dLeanLanding/RUN.md:94","-"],
["2","spec-mark","memory/builds/dLeanLanding/spec/2026-12-20-spec-TOOL-dLeanLanding-1.md","-"],
["3","spec-mark","memory/builds/dLeanLanding/spec/2026-12-20-spec-TOOL-dLeanLanding-1.md","-"],
["4","spec-mark","memory/builds/dLeanLanding/spec/2026-12-20-spec-TOOL-dLeanLanding-1.md","-"],
["5","spec-mark","memory/builds/dLeanLanding/spec/2026-12-20-spec-TOOL-dLeanLanding-2.md","-"],
["6","spec-mark","memory/builds/dLeanLanding/spec/2026-12-20-spec-TOOL-dLeanLanding-2.md","-"],
["7","spec-mark","memory/builds/dLeanLanding/spec/2026-12-20-spec-TOOL-dLeanLanding-2.md","-"],
["8","spec-mark","memory/builds/dLeanLanding/spec/2026-12-20-spec-TOOL-dLeanLanding-3.md","-"]]},
{"name":"rounds","header":["#","UTC","verdict","blockers","exit"],"rows":[
["1","2026-12-20T23:46:55Z","CLEAN WITH FIXES","0","-"],
["2","2026-12-21T00:28:54Z","CLEAN","0","CONVERGED"]]}]},
"Conformance":{"facts":{"items":"5 · shown 5 · aggregated no"},"tables":[{"name":"items","header":["#","item","unit","state"],"rows":[
["1","brief-before-build","-","UNJUDGEABLE"],
["2","phases-walked","-","MET"],
["3","green-at-close","-","UNMET"],
["4","keepalive-reaped","-","MET"],
["5","review-exited","-","MET"]]}]},
"Anomalies":{"facts":{"anomalies":"30 · shown 0 · aggregated yes"},"tables":[{"name":"by-kind","header":["#","kind","subclass","count"],"rows":[
["1","no-progress","-","1"],
["2","out-of-band-edit","-","3"],
["3","refusal-loop","-","1"],
["4","killed-verb","-","1"],
["5","destructive-git","-","21"],
["6","idle-gap","-","1"],
["7","multi-run-session","-","2"]]}]},
"Coverage":{"facts":{"journal starts":"1 joined of 1 record-creating","unjoined starts":"0","sessions":"1 named · 1 extracted","idle gaps":"judged yes · near an owner turn 0","anomaly kinds":"judged 12 of 12"},"tables":[{"name":"sources","header":["#","source","state","lines","bad"],"rows":[
["1","run-state","present","-","-"],
["2","driver","present","292","0"],
["3","gates","present","10","0"],
["4","pushes","present","13","0"],
["5","git","present","-","-"],
["6","transcripts","present","-","-"],
["7","build-folder","present","-","-"]]}]}}}
```
