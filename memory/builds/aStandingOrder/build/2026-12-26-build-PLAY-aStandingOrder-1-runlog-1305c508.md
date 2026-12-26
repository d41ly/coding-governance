# Run record

**Serves:** log PLAY-aStandingOrder-1 PLAY-aStandingOrder-5
**Caused-by:** PLAY-aStandingOrder-1

Rendered from the run model by the runlog kit's `record` command. Every value below is drawn from a closed schema, so no line carries free text. Re-render it rather than edit it.

## Summary

- run-state: memory/builds/aStandingOrder/RUN.md
- run: 1 of 1
- start: 1305c508ae394cf6d891cf5a545b0dd99acbec2f
- phase: ABORTED
- terminal: yes
- window: 2026-12-26T01:48:37Z to 2026-12-26T04:10:07Z
- window opened by: git
- window closed by: terminal-pending
- duration: 8490s · DERIVED from the window
- own commits: 0
- last own commit: -
- merged: -
- units served: 2
- sources present: 7 of 7
- owner turns: launch 1 · pre-run 0 · in-window 0 · post-close 0
- usage main: requests 99 · in 218 · out 136839 · cache-read 72820602 · cache-write 333057
- usage agent: requests 42 · in 92 · out 55238 · cache-read 5817087 · cache-write 926324
- usage workflow: requests 254 · in 508 · out 454594 · cache-read 17537580 · cache-write 4222632
- attributed calls: 453 of 756
- values withheld: 0
- commitment: sha256 28514c111de89eaa8b8c0553dc10a7f6aa48a1c497b183ac6cc23185fce9d3ba · lines 110

## Timeline

- events: 8 · shown 8 · elided 0
- withheld rows: verb 47 · push 8 · push-refused 0 · gate 0 · compact 0 · limit 0 · idle 0 · workflow 3

| UTC | source | event | value | phase | rc | more |
|---|---|---|---|---|---|---|
| 2026-12-26T01:48:37Z | run-state | phase | 01c06ed7caaf | RUNNING | - | - |
| 2026-12-26T02:17:23Z | run-state | brief | PLAY-aStandingOrder-1 | - | - | - |
| 2026-12-26T02:17:39Z | run-state | phase | 9ad4d6aee27c | BUILDING | - | - |
| 2026-12-26T02:22:49Z | run-state | dispatch | PLAY-aStandingOrder-1 | - | - | - |
| 2026-12-26T03:03:04Z | run-state | dispatch | PLAY-aStandingOrder-1 | - | - | - |
| 2026-12-26T03:35:39Z | run-state | brief | PLAY-aStandingOrder-5 | - | - | - |
| 2026-12-26T03:39:16Z | run-state | dispatch | PLAY-aStandingOrder-5 | - | - | - |
| 2026-12-26T04:10:07Z | run-state | phase | 5db1863cbe85 | VERIFYING | - | - |

## Units

- units: 2 · shown 2 · aggregated no
- acts: 0 · shown 0

| order | unit | status | commits | dispatched | briefed | built |
|---|---|---|---|---|---|---|
| 1 | PLAY-aStandingOrder-1 | CLOSED | 0 | 2 | 1 | - |
| 2 | PLAY-aStandingOrder-5 | CLOSED | 0 | 1 | 1 | - |

## Decisions

- entries: 1 · shown 1 · aggregated no
- trailer near-misses: 0
- decision-log rows the owner's: 0
- spec marks: owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 0
- excluded rows: proposal 0 · rescope 1 · dispatch 3 · review 3 · brief 2 · hold 0 · resume 0 · refusal 0 · fix-pass 3 · fix-of 0
- review rounds: 3 · shown 3 · aggregated no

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
| 1 | abort | memory/builds/aStandingOrder/RUN.md:65 | - |

| # | UTC | verdict | blockers | exit |
|---|---|---|---|---|
| 1 | 2026-12-26T03:06:52Z | CLEAN WITH FIXES | 0 | - |
| 2 | 2026-12-26T03:28:51Z | CLEAN WITH FIXES | 0 | - |
| 3 | 2026-12-26T03:57:41Z | CLEAN WITH FIXES | 0 | CONVERGED |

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

- anomalies: 7 · shown 7 · aggregated no

| # | kind | subclass |
|---|---|---|
| 1 | out-of-band-edit | - |
| 2 | killed-verb | - |
| 3 | destructive-git | - |
| 4 | destructive-git | - |
| 5 | multi-run-session | - |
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
| 2 | driver | present | 94 | 1 |
| 3 | gates | present | 0 | 0 |
| 4 | pushes | present | 8 | 0 |
| 5 | git | present | - | - |
| 6 | transcripts | present | - | - |
| 7 | build-folder | present | - | - |

## Data

```json
{"schema":1,"sections":{
"Summary":{"facts":{"run-state":"memory/builds/aStandingOrder/RUN.md","run":"1 of 1","start":"1305c508ae394cf6d891cf5a545b0dd99acbec2f","phase":"ABORTED","terminal":"yes","window":"2026-12-26T01:48:37Z to 2026-12-26T04:10:07Z","window opened by":"git","window closed by":"terminal-pending","duration":"8490s · DERIVED from the window","own commits":"0","last own commit":"-","merged":"-","units served":"2","sources present":"7 of 7","owner turns":"launch 1 · pre-run 0 · in-window 0 · post-close 0","usage main":"requests 99 · in 218 · out 136839 · cache-read 72820602 · cache-write 333057","usage agent":"requests 42 · in 92 · out 55238 · cache-read 5817087 · cache-write 926324","usage workflow":"requests 254 · in 508 · out 454594 · cache-read 17537580 · cache-write 4222632","attributed calls":"453 of 756","values withheld":"0","commitment":"sha256 28514c111de89eaa8b8c0553dc10a7f6aa48a1c497b183ac6cc23185fce9d3ba · lines 110"},"tables":[]},
"Timeline":{"facts":{"events":"8 · shown 8 · elided 0","withheld rows":"verb 47 · push 8 · push-refused 0 · gate 0 · compact 0 · limit 0 · idle 0 · workflow 3"},"tables":[{"name":"events","header":["UTC","source","event","value","phase","rc","more"],"rows":[
["2026-12-26T01:48:37Z","run-state","phase","01c06ed7caaf","RUNNING","-","-"],
["2026-12-26T02:17:23Z","run-state","brief","PLAY-aStandingOrder-1","-","-","-"],
["2026-12-26T02:17:39Z","run-state","phase","9ad4d6aee27c","BUILDING","-","-"],
["2026-12-26T02:22:49Z","run-state","dispatch","PLAY-aStandingOrder-1","-","-","-"],
["2026-12-26T03:03:04Z","run-state","dispatch","PLAY-aStandingOrder-1","-","-","-"],
["2026-12-26T03:35:39Z","run-state","brief","PLAY-aStandingOrder-5","-","-","-"],
["2026-12-26T03:39:16Z","run-state","dispatch","PLAY-aStandingOrder-5","-","-","-"],
["2026-12-26T04:10:07Z","run-state","phase","5db1863cbe85","VERIFYING","-","-"]]}]},
"Units":{"facts":{"units":"2 · shown 2 · aggregated no","acts":"0 · shown 0"},"tables":[{"name":"units","header":["order","unit","status","commits","dispatched","briefed","built"],"rows":[
["1","PLAY-aStandingOrder-1","CLOSED","0","2","1","-"],
["2","PLAY-aStandingOrder-5","CLOSED","0","1","1","-"]]}]},
"Decisions":{"facts":{"entries":"1 · shown 1 · aggregated no","trailer near-misses":"0","decision-log rows the owner's":"0","spec marks":"owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 0","excluded rows":"proposal 0 · rescope 1 · dispatch 3 · review 3 · brief 2 · hold 0 · resume 0 · refusal 0 · fix-pass 3 · fix-of 0","review rounds":"3 · shown 3 · aggregated no"},"tables":[{"name":"by-source","header":["#","source","entries"],"rows":[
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
["1","abort","memory/builds/aStandingOrder/RUN.md:65","-"]]},
{"name":"rounds","header":["#","UTC","verdict","blockers","exit"],"rows":[
["1","2026-12-26T03:06:52Z","CLEAN WITH FIXES","0","-"],
["2","2026-12-26T03:28:51Z","CLEAN WITH FIXES","0","-"],
["3","2026-12-26T03:57:41Z","CLEAN WITH FIXES","0","CONVERGED"]]}]},
"Conformance":{"facts":{"items":"5 · shown 5 · aggregated no"},"tables":[{"name":"items","header":["#","item","unit","state"],"rows":[
["1","brief-before-build","-","UNJUDGEABLE"],
["2","phases-walked","-","MET"],
["3","green-at-close","-","UNJUDGEABLE"],
["4","keepalive-reaped","-","MET"],
["5","review-exited","-","MET"]]}]},
"Anomalies":{"facts":{"anomalies":"7 · shown 7 · aggregated no"},"tables":[{"name":"anomalies","header":["#","kind","subclass"],"rows":[
["1","out-of-band-edit","-"],
["2","killed-verb","-"],
["3","destructive-git","-"],
["4","destructive-git","-"],
["5","multi-run-session","-"],
["6","multi-run-session","-"],
["7","multi-run-session","-"]]}]},
"Coverage":{"facts":{"journal starts":"1 joined of 1 record-creating","unjoined starts":"0","sessions":"1 named · 1 extracted","idle gaps":"judged yes · near an owner turn 0","anomaly kinds":"judged 12 of 12"},"tables":[{"name":"sources","header":["#","source","state","lines","bad"],"rows":[
["1","run-state","present","-","-"],
["2","driver","present","94","1"],
["3","gates","present","0","0"],
["4","pushes","present","8","0"],
["5","git","present","-","-"],
["6","transcripts","present","-","-"],
["7","build-folder","present","-","-"]]}]}}}
```
