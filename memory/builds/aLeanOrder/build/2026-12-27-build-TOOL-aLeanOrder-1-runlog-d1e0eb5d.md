# Run record

**Serves:** log TOOL-aLeanOrder-1
**Caused-by:** TOOL-aLeanOrder-1

Rendered from the run model by the runlog kit's `record` command. Every value below is drawn from a closed schema, so no line carries free text. Re-render it rather than edit it.

## Summary

- run-state: memory/builds/aLeanOrder/RUN.md
- run: 1 of 1
- start: d1e0eb5d597aa90904e9f7ac4d180b67d40d7112
- phase: LANDING
- terminal: no
- window: 2026-12-26T16:37:54Z to 2026-12-28T18:29:58Z
- window opened by: git
- window closed by: last-activity
- duration: 179524s · DERIVED from the window
- own commits: 0
- last own commit: -
- merged: -
- units served: 1
- sources present: 7 of 7
- owner turns: launch 1 · pre-run 0 · in-window 1 · post-close 0
- usage main: requests 797 · in 1636 · out 573100 · cache-read 454285482 · cache-write 3822954
- usage agent: requests 2843 · in 5894 · out 3202661 · cache-read 324951993 · cache-write 21339548
- usage workflow: requests 179 · in 358 · out 241808 · cache-read 9158335 · cache-write 2561777
- attributed calls: 2332 of 5469
- values withheld: 0
- commitment: sha256 daf9e56903b99149cee89977e49fa62a386e2dcf185c3f84cc04c241a10aad04 · lines 192

## Timeline

- events: 14 · shown 14 · elided 0
- withheld rows: verb 80 · push 17 · push-refused 0 · gate 3 · compact 3 · limit 0 · idle 13 · workflow 3

| UTC | source | event | value | phase | rc | more |
|---|---|---|---|---|---|---|
| 2026-12-26T16:37:54Z | run-state | phase | ecb1e197e719 | RUNNING | - | - |
| 2026-12-26T16:57:36Z | run-state | phase | d1e0eb5d597a | RESEARCHING | - | - |
| 2026-12-27T05:08:32Z | run-state | brief | TOOL-aLeanOrder-1 | - | - | - |
| 2026-12-27T05:24:22Z | run-state | dispatch | TOOL-aLeanOrder-1 | - | - | - |
| 2026-12-27T07:42:26Z | run-state | phase | 142e1760dbc3 | BUILDING | - | - |
| 2026-12-27T08:06:57Z | run-state | dispatch | TOOL-aLeanOrder-1 | - | - | - |
| 2026-12-27T08:48:57Z | run-state | dispatch | TOOL-aLeanOrder-1 | - | - | - |
| 2026-12-27T09:36:46Z | run-state | dispatch | TOOL-aLeanOrder-1 | - | - | - |
| 2026-12-27T10:22:08Z | run-state | dispatch | TOOL-aLeanOrder-1 | - | - | - |
| 2026-12-27T10:46:42Z | run-state | dispatch | TOOL-aLeanOrder-1 | - | - | - |
| 2026-12-27T11:13:22Z | run-state | phase | 73686a6c30bf | VERIFYING | - | - |
| 2026-12-27T14:30:16Z | run-state | phase | 8cb1098f2de0 | HELD | - | - |
| 2026-12-28T17:20:50Z | run-state | phase | c6277b60f354 | VERIFYING | - | - |
| 2026-12-28T18:29:58Z | run-state | phase | 0325a714c1f6 | LANDING | - | - |

## Units

- units: 1 · shown 1 · aggregated no
- acts: 0 · shown 0

| order | unit | status | commits | dispatched | briefed | built |
|---|---|---|---|---|---|---|
| 1 | TOOL-aLeanOrder-1 | CLOSED | 0 | 6 | 1 | - |

## Decisions

- entries: 6 · shown 6 · aggregated no
- trailer near-misses: 0
- decision-log rows the owner's: 0
- spec marks: owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 4
- excluded rows: proposal 0 · rescope 0 · dispatch 6 · review 2 · brief 1 · hold 1 · resume 1 · refusal 0 · fix-pass 0 · fix-of 0
- review rounds: 2 · shown 2 · aggregated no

| # | source | entries |
|---|---|---|
| 1 | decision | 1 |
| 2 | abort | 0 |
| 3 | override | 0 |
| 4 | waiver | 0 |
| 5 | handoff | 1 |
| 6 | rescope-retire | 0 |
| 7 | rescope-supersede | 0 |
| 8 | rescope-defer | 0 |
| 9 | review | 0 |
| 10 | trailer | 0 |
| 11 | spec-mark | 4 |
| 12 | decision-log | 0 |
| 13 | ledger | 0 |

| # | source | ref | verdict |
|---|---|---|---|
| 1 | decision | memory/builds/aLeanOrder/RUN.md:71 | - |
| 2 | handoff | memory/builds/aLeanOrder/RUN.md:73 | - |
| 3 | spec-mark | memory/builds/aLeanOrder/spec/2026-12-27-spec-TOOL-aLeanOrder-1.md | - |
| 4 | spec-mark | memory/builds/aLeanOrder/spec/2026-12-27-spec-TOOL-aLeanOrder-1.md | - |
| 5 | spec-mark | memory/builds/aLeanOrder/spec/2026-12-27-spec-TOOL-aLeanOrder-1.md | - |
| 6 | spec-mark | memory/builds/aLeanOrder/spec/2026-12-27-spec-TOOL-aLeanOrder-1.md | - |

| # | UTC | verdict | blockers | exit |
|---|---|---|---|---|
| 1 | 2026-12-27T10:45:10Z | CLEAN WITH FIXES | 0 | - |
| 2 | 2026-12-27T11:06:00Z | CLEAN WITH FIXES | 0 | CONVERGED |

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

- anomalies: 64 · shown 0 · aggregated yes

| # | kind | subclass | count |
|---|---|---|---|
| 1 | no-progress | - | 1 |
| 2 | out-of-band-edit | - | 2 |
| 3 | refusal-loop | - | 1 |
| 4 | killed-verb | - | 10 |
| 5 | red-behind-zero | - | 1 |
| 6 | destructive-git | - | 34 |
| 7 | idle-gap | - | 13 |
| 8 | multi-run-session | - | 2 |

## Coverage

- journal starts: 1 joined of 1 record-creating
- unjoined starts: 0
- sessions: 1 named · 1 extracted
- idle gaps: judged yes · near an owner turn 0
- anomaly kinds: judged 12 of 12

| # | source | state | lines | bad |
|---|---|---|---|---|
| 1 | run-state | present | - | - |
| 2 | driver | present | 155 | 1 |
| 3 | gates | present | 3 | 0 |
| 4 | pushes | present | 17 | 0 |
| 5 | git | present | - | - |
| 6 | transcripts | present | - | - |
| 7 | build-folder | present | - | - |

## Data

```json
{"schema":1,"sections":{
"Summary":{"facts":{"run-state":"memory/builds/aLeanOrder/RUN.md","run":"1 of 1","start":"d1e0eb5d597aa90904e9f7ac4d180b67d40d7112","phase":"LANDING","terminal":"no","window":"2026-12-26T16:37:54Z to 2026-12-28T18:29:58Z","window opened by":"git","window closed by":"last-activity","duration":"179524s · DERIVED from the window","own commits":"0","last own commit":"-","merged":"-","units served":"1","sources present":"7 of 7","owner turns":"launch 1 · pre-run 0 · in-window 1 · post-close 0","usage main":"requests 797 · in 1636 · out 573100 · cache-read 454285482 · cache-write 3822954","usage agent":"requests 2843 · in 5894 · out 3202661 · cache-read 324951993 · cache-write 21339548","usage workflow":"requests 179 · in 358 · out 241808 · cache-read 9158335 · cache-write 2561777","attributed calls":"2332 of 5469","values withheld":"0","commitment":"sha256 daf9e56903b99149cee89977e49fa62a386e2dcf185c3f84cc04c241a10aad04 · lines 192"},"tables":[]},
"Timeline":{"facts":{"events":"14 · shown 14 · elided 0","withheld rows":"verb 80 · push 17 · push-refused 0 · gate 3 · compact 3 · limit 0 · idle 13 · workflow 3"},"tables":[{"name":"events","header":["UTC","source","event","value","phase","rc","more"],"rows":[
["2026-12-26T16:37:54Z","run-state","phase","ecb1e197e719","RUNNING","-","-"],
["2026-12-26T16:57:36Z","run-state","phase","d1e0eb5d597a","RESEARCHING","-","-"],
["2026-12-27T05:08:32Z","run-state","brief","TOOL-aLeanOrder-1","-","-","-"],
["2026-12-27T05:24:22Z","run-state","dispatch","TOOL-aLeanOrder-1","-","-","-"],
["2026-12-27T07:42:26Z","run-state","phase","142e1760dbc3","BUILDING","-","-"],
["2026-12-27T08:06:57Z","run-state","dispatch","TOOL-aLeanOrder-1","-","-","-"],
["2026-12-27T08:48:57Z","run-state","dispatch","TOOL-aLeanOrder-1","-","-","-"],
["2026-12-27T09:36:46Z","run-state","dispatch","TOOL-aLeanOrder-1","-","-","-"],
["2026-12-27T10:22:08Z","run-state","dispatch","TOOL-aLeanOrder-1","-","-","-"],
["2026-12-27T10:46:42Z","run-state","dispatch","TOOL-aLeanOrder-1","-","-","-"],
["2026-12-27T11:13:22Z","run-state","phase","73686a6c30bf","VERIFYING","-","-"],
["2026-12-27T14:30:16Z","run-state","phase","8cb1098f2de0","HELD","-","-"],
["2026-12-28T17:20:50Z","run-state","phase","c6277b60f354","VERIFYING","-","-"],
["2026-12-28T18:29:58Z","run-state","phase","0325a714c1f6","LANDING","-","-"]]}]},
"Units":{"facts":{"units":"1 · shown 1 · aggregated no","acts":"0 · shown 0"},"tables":[{"name":"units","header":["order","unit","status","commits","dispatched","briefed","built"],"rows":[
["1","TOOL-aLeanOrder-1","CLOSED","0","6","1","-"]]}]},
"Decisions":{"facts":{"entries":"6 · shown 6 · aggregated no","trailer near-misses":"0","decision-log rows the owner's":"0","spec marks":"owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 4","excluded rows":"proposal 0 · rescope 0 · dispatch 6 · review 2 · brief 1 · hold 1 · resume 1 · refusal 0 · fix-pass 0 · fix-of 0","review rounds":"2 · shown 2 · aggregated no"},"tables":[{"name":"by-source","header":["#","source","entries"],"rows":[
["1","decision","1"],
["2","abort","0"],
["3","override","0"],
["4","waiver","0"],
["5","handoff","1"],
["6","rescope-retire","0"],
["7","rescope-supersede","0"],
["8","rescope-defer","0"],
["9","review","0"],
["10","trailer","0"],
["11","spec-mark","4"],
["12","decision-log","0"],
["13","ledger","0"]]},
{"name":"entries","header":["#","source","ref","verdict"],"rows":[
["1","decision","memory/builds/aLeanOrder/RUN.md:71","-"],
["2","handoff","memory/builds/aLeanOrder/RUN.md:73","-"],
["3","spec-mark","memory/builds/aLeanOrder/spec/2026-12-27-spec-TOOL-aLeanOrder-1.md","-"],
["4","spec-mark","memory/builds/aLeanOrder/spec/2026-12-27-spec-TOOL-aLeanOrder-1.md","-"],
["5","spec-mark","memory/builds/aLeanOrder/spec/2026-12-27-spec-TOOL-aLeanOrder-1.md","-"],
["6","spec-mark","memory/builds/aLeanOrder/spec/2026-12-27-spec-TOOL-aLeanOrder-1.md","-"]]},
{"name":"rounds","header":["#","UTC","verdict","blockers","exit"],"rows":[
["1","2026-12-27T10:45:10Z","CLEAN WITH FIXES","0","-"],
["2","2026-12-27T11:06:00Z","CLEAN WITH FIXES","0","CONVERGED"]]}]},
"Conformance":{"facts":{"items":"5 · shown 5 · aggregated no"},"tables":[{"name":"items","header":["#","item","unit","state"],"rows":[
["1","brief-before-build","-","UNJUDGEABLE"],
["2","phases-walked","-","MET"],
["3","green-at-close","-","MET"],
["4","keepalive-reaped","-","MET"],
["5","review-exited","-","MET"]]}]},
"Anomalies":{"facts":{"anomalies":"64 · shown 0 · aggregated yes"},"tables":[{"name":"by-kind","header":["#","kind","subclass","count"],"rows":[
["1","no-progress","-","1"],
["2","out-of-band-edit","-","2"],
["3","refusal-loop","-","1"],
["4","killed-verb","-","10"],
["5","red-behind-zero","-","1"],
["6","destructive-git","-","34"],
["7","idle-gap","-","13"],
["8","multi-run-session","-","2"]]}]},
"Coverage":{"facts":{"journal starts":"1 joined of 1 record-creating","unjoined starts":"0","sessions":"1 named · 1 extracted","idle gaps":"judged yes · near an owner turn 0","anomaly kinds":"judged 12 of 12"},"tables":[{"name":"sources","header":["#","source","state","lines","bad"],"rows":[
["1","run-state","present","-","-"],
["2","driver","present","155","1"],
["3","gates","present","3","0"],
["4","pushes","present","17","0"],
["5","git","present","-","-"],
["6","transcripts","present","-","-"],
["7","build-folder","present","-","-"]]}]}}}
```
