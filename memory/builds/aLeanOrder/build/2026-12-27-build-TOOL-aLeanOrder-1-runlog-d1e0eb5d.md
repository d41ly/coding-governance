# Run record

**Serves:** log TOOL-aLeanOrder-1
**Caused-by:** TOOL-aLeanOrder-1

Rendered from the run model by the runlog kit's `record` command. Every value below is drawn from a closed schema, so no line carries free text. Re-render it rather than edit it.

## Summary

- run-state: memory/builds/aLeanOrder/RUN.md
- run: 1 of 1
- start: d1e0eb5d597aa90904e9f7ac4d180b67d40d7112
- phase: VERIFYING
- terminal: no
- window: 2026-12-26T16:37:54Z to 2026-12-27T11:13:22Z
- window opened by: git
- window closed by: last-activity
- duration: 66928s · DERIVED from the window
- own commits: 0
- last own commit: -
- merged: -
- units served: 1
- sources present: 7 of 7
- owner turns: launch 1 · pre-run 0 · in-window 1 · post-close 0
- usage main: requests 679 · in 1370 · out 506323 · cache-read 395094263 · cache-write 2152725
- usage agent: requests 2820 · in 5838 · out 3185913 · cache-read 310871869 · cache-write 20676469
- usage workflow: requests 179 · in 358 · out 241808 · cache-read 9158335 · cache-write 2561777
- attributed calls: 2296 of 5297
- values withheld: 0
- commitment: sha256 0f28b9d8b3bcd15f46c370c599d9cea9d75bcaadddabdbafb8c35c41f4a7124b · lines 115

## Timeline

- events: 11 · shown 11 · elided 0
- withheld rows: verb 47 · push 13 · push-refused 0 · gate 0 · compact 2 · limit 0 · idle 0 · workflow 3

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

## Units

- units: 1 · shown 1 · aggregated no
- acts: 0 · shown 0

| order | unit | status | commits | dispatched | briefed | built |
|---|---|---|---|---|---|---|
| 1 | TOOL-aLeanOrder-1 | CLOSED | 0 | 6 | 1 | - |

## Decisions

- entries: 5 · shown 5 · aggregated no
- trailer near-misses: 0
- decision-log rows the owner's: 0
- spec marks: owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 4
- excluded rows: proposal 0 · rescope 0 · dispatch 6 · review 2 · brief 1 · hold 0 · resume 0 · refusal 0 · fix-pass 0 · fix-of 0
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
| 11 | spec-mark | 4 |
| 12 | decision-log | 0 |
| 13 | ledger | 0 |

| # | source | ref | verdict |
|---|---|---|---|
| 1 | decision | memory/builds/aLeanOrder/RUN.md:59 | - |
| 2 | spec-mark | memory/builds/aLeanOrder/spec/2026-12-27-spec-TOOL-aLeanOrder-1.md | - |
| 3 | spec-mark | memory/builds/aLeanOrder/spec/2026-12-27-spec-TOOL-aLeanOrder-1.md | - |
| 4 | spec-mark | memory/builds/aLeanOrder/spec/2026-12-27-spec-TOOL-aLeanOrder-1.md | - |
| 5 | spec-mark | memory/builds/aLeanOrder/spec/2026-12-27-spec-TOOL-aLeanOrder-1.md | - |

| # | UTC | verdict | blockers | exit |
|---|---|---|---|---|
| 1 | 2026-12-27T10:45:10Z | CLEAN WITH FIXES | 0 | - |
| 2 | 2026-12-27T11:06:00Z | CLEAN WITH FIXES | 0 | CONVERGED |

## Conformance

- items: 5 · shown 5 · aggregated no

| # | item | unit | state |
|---|---|---|---|
| 1 | brief-before-build | - | UNJUDGEABLE |
| 2 | phases-walked | - | UNJUDGEABLE |
| 3 | green-at-close | - | UNJUDGEABLE |
| 4 | keepalive-reaped | - | UNJUDGEABLE |
| 5 | review-exited | - | MET |

## Anomalies

- anomalies: 41 · shown 0 · aggregated yes

| # | kind | subclass | count |
|---|---|---|---|
| 1 | no-progress | - | 1 |
| 2 | refusal-loop | - | 1 |
| 3 | killed-verb | - | 5 |
| 4 | destructive-git | - | 32 |
| 5 | multi-run-session | - | 2 |

## Coverage

- journal starts: 1 joined of 1 record-creating
- unjoined starts: 0
- sessions: 1 named · 1 extracted
- idle gaps: judged yes · near an owner turn 0
- anomaly kinds: judged 12 of 12

| # | source | state | lines | bad |
|---|---|---|---|---|
| 1 | run-state | present | - | - |
| 2 | driver | present | 89 | 1 |
| 3 | gates | present | 0 | 0 |
| 4 | pushes | present | 13 | 0 |
| 5 | git | present | - | - |
| 6 | transcripts | present | - | - |
| 7 | build-folder | present | - | - |

## Data

```json
{"schema":1,"sections":{
"Summary":{"facts":{"run-state":"memory/builds/aLeanOrder/RUN.md","run":"1 of 1","start":"d1e0eb5d597aa90904e9f7ac4d180b67d40d7112","phase":"VERIFYING","terminal":"no","window":"2026-12-26T16:37:54Z to 2026-12-27T11:13:22Z","window opened by":"git","window closed by":"last-activity","duration":"66928s · DERIVED from the window","own commits":"0","last own commit":"-","merged":"-","units served":"1","sources present":"7 of 7","owner turns":"launch 1 · pre-run 0 · in-window 1 · post-close 0","usage main":"requests 679 · in 1370 · out 506323 · cache-read 395094263 · cache-write 2152725","usage agent":"requests 2820 · in 5838 · out 3185913 · cache-read 310871869 · cache-write 20676469","usage workflow":"requests 179 · in 358 · out 241808 · cache-read 9158335 · cache-write 2561777","attributed calls":"2296 of 5297","values withheld":"0","commitment":"sha256 0f28b9d8b3bcd15f46c370c599d9cea9d75bcaadddabdbafb8c35c41f4a7124b · lines 115"},"tables":[]},
"Timeline":{"facts":{"events":"11 · shown 11 · elided 0","withheld rows":"verb 47 · push 13 · push-refused 0 · gate 0 · compact 2 · limit 0 · idle 0 · workflow 3"},"tables":[{"name":"events","header":["UTC","source","event","value","phase","rc","more"],"rows":[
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
["2026-12-27T11:13:22Z","run-state","phase","73686a6c30bf","VERIFYING","-","-"]]}]},
"Units":{"facts":{"units":"1 · shown 1 · aggregated no","acts":"0 · shown 0"},"tables":[{"name":"units","header":["order","unit","status","commits","dispatched","briefed","built"],"rows":[
["1","TOOL-aLeanOrder-1","CLOSED","0","6","1","-"]]}]},
"Decisions":{"facts":{"entries":"5 · shown 5 · aggregated no","trailer near-misses":"0","decision-log rows the owner's":"0","spec marks":"owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 4","excluded rows":"proposal 0 · rescope 0 · dispatch 6 · review 2 · brief 1 · hold 0 · resume 0 · refusal 0 · fix-pass 0 · fix-of 0","review rounds":"2 · shown 2 · aggregated no"},"tables":[{"name":"by-source","header":["#","source","entries"],"rows":[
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
["11","spec-mark","4"],
["12","decision-log","0"],
["13","ledger","0"]]},
{"name":"entries","header":["#","source","ref","verdict"],"rows":[
["1","decision","memory/builds/aLeanOrder/RUN.md:59","-"],
["2","spec-mark","memory/builds/aLeanOrder/spec/2026-12-27-spec-TOOL-aLeanOrder-1.md","-"],
["3","spec-mark","memory/builds/aLeanOrder/spec/2026-12-27-spec-TOOL-aLeanOrder-1.md","-"],
["4","spec-mark","memory/builds/aLeanOrder/spec/2026-12-27-spec-TOOL-aLeanOrder-1.md","-"],
["5","spec-mark","memory/builds/aLeanOrder/spec/2026-12-27-spec-TOOL-aLeanOrder-1.md","-"]]},
{"name":"rounds","header":["#","UTC","verdict","blockers","exit"],"rows":[
["1","2026-12-27T10:45:10Z","CLEAN WITH FIXES","0","-"],
["2","2026-12-27T11:06:00Z","CLEAN WITH FIXES","0","CONVERGED"]]}]},
"Conformance":{"facts":{"items":"5 · shown 5 · aggregated no"},"tables":[{"name":"items","header":["#","item","unit","state"],"rows":[
["1","brief-before-build","-","UNJUDGEABLE"],
["2","phases-walked","-","UNJUDGEABLE"],
["3","green-at-close","-","UNJUDGEABLE"],
["4","keepalive-reaped","-","UNJUDGEABLE"],
["5","review-exited","-","MET"]]}]},
"Anomalies":{"facts":{"anomalies":"41 · shown 0 · aggregated yes"},"tables":[{"name":"by-kind","header":["#","kind","subclass","count"],"rows":[
["1","no-progress","-","1"],
["2","refusal-loop","-","1"],
["3","killed-verb","-","5"],
["4","destructive-git","-","32"],
["5","multi-run-session","-","2"]]}]},
"Coverage":{"facts":{"journal starts":"1 joined of 1 record-creating","unjoined starts":"0","sessions":"1 named · 1 extracted","idle gaps":"judged yes · near an owner turn 0","anomaly kinds":"judged 12 of 12"},"tables":[{"name":"sources","header":["#","source","state","lines","bad"],"rows":[
["1","run-state","present","-","-"],
["2","driver","present","89","1"],
["3","gates","present","0","0"],
["4","pushes","present","13","0"],
["5","git","present","-","-"],
["6","transcripts","present","-","-"],
["7","build-folder","present","-","-"]]}]}}}
```
