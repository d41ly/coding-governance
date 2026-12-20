# Run record

**Serves:** log TOOL-dEarlyRed-1..10 TOOL-dEarlyRed-12..13
**Caused-by:** TOOL-dEarlyRed-1

Rendered from the run model by the runlog kit's `record` command. Every value below is drawn from a closed schema, so no line carries free text. Re-render it rather than edit it.

## Summary

- run-state: memory/builds/dEarlyRed/RUN.md
- run: 1 of 1
- start: 915d49c9576a32a9c3b9790ff61b362ad13004e2
- phase: LANDING
- terminal: no
- window: 2026-12-14T14:14:46Z to 2026-12-20T01:13:41Z
- window opened by: git
- window closed by: last-activity
- duration: 471535s · DERIVED from the window
- own commits: 0
- last own commit: -
- merged: -
- units served: 12
- sources present: 7 of 7
- owner turns: launch 1 · pre-run 0 · in-window 2 · post-close 0
- usage main: requests 846 · in 1692 · out 508327 · cache-read 255857230 · cache-write 3284859
- usage agent: requests 66 · in 136 · out 93401 · cache-read 4352005 · cache-write 651192
- usage workflow: requests 1809 · in 3634 · out 1369144 · cache-read 255875819 · cache-write 5216672
- attributed calls: 1962 of 2908
- values withheld: 0
- commitment: sha256 e98386db295692cc25c5300dbef8907557d7ff465b90a58501a1bd9617fe960e · lines 631

## Timeline

- events: 42 · shown 42 · elided 0
- withheld rows: verb 287 · push 24 · push-refused 0 · gate 9 · compact 5 · limit 175 · idle 6 · workflow 20

| UTC | source | event | value | phase | rc | more |
|---|---|---|---|---|---|---|
| 2026-12-14T14:14:46Z | run-state | phase | 0ce348c940c6 | RUNNING | - | - |
| 2026-12-14T14:59:51Z | run-state | brief | TOOL-dEarlyRed-4 | - | - | - |
| 2026-12-14T14:59:53Z | run-state | brief | TOOL-dEarlyRed-6 | - | - | - |
| 2026-12-14T15:02:07Z | run-state | dispatch | TOOL-dEarlyRed-4 | - | - | - |
| 2026-12-14T15:02:31Z | run-state | brief | TOOL-dEarlyRed-2 | - | - | - |
| 2026-12-14T15:04:24Z | run-state | dispatch | TOOL-dEarlyRed-2 | - | - | - |
| 2026-12-14T15:06:01Z | run-state | dispatch | TOOL-dEarlyRed-6 | - | - | - |
| 2026-12-14T15:07:15Z | run-state | phase | 12d10b811f50 | BUILDING | - | - |
| 2026-12-14T15:17:35Z | run-state | dispatch | TOOL-dEarlyRed-2 | - | - | - |
| 2026-12-14T15:29:01Z | run-state | dispatch | TOOL-dEarlyRed-6 | - | - | - |
| 2026-12-14T15:36:59Z | run-state | dispatch | TOOL-dEarlyRed-4 | - | - | - |
| 2026-12-14T15:47:05Z | run-state | dispatch | TOOL-dEarlyRed-4 | - | - | - |
| 2026-12-14T15:58:59Z | run-state | dispatch | TOOL-dEarlyRed-2 | - | - | - |
| 2026-12-14T16:16:58Z | run-state | brief | TOOL-dEarlyRed-1 | - | - | - |
| 2026-12-14T16:17:01Z | run-state | brief | TOOL-dEarlyRed-7 | - | - | - |
| 2026-12-14T16:19:50Z | run-state | dispatch | TOOL-dEarlyRed-1 | - | - | - |
| 2026-12-14T16:22:13Z | run-state | dispatch | TOOL-dEarlyRed-7 | - | - | - |
| 2026-12-14T16:51:33Z | run-state | dispatch | TOOL-dEarlyRed-1 | - | - | - |
| 2026-12-14T17:19:14Z | run-state | dispatch | TOOL-dEarlyRed-7 | - | - | - |
| 2026-12-14T17:23:28Z | run-state | brief | TOOL-dEarlyRed-5 | - | - | - |
| 2026-12-14T17:27:08Z | run-state | dispatch | TOOL-dEarlyRed-5 | - | - | - |
| 2026-12-14T17:59:41Z | run-state | dispatch | TOOL-dEarlyRed-5 | - | - | - |
| 2026-12-14T18:07:51Z | run-state | dispatch | TOOL-dEarlyRed-1 | - | - | - |
| 2026-12-14T18:11:02Z | run-state | brief | TOOL-dEarlyRed-3 | - | - | - |
| 2026-12-14T18:13:48Z | run-state | dispatch | TOOL-dEarlyRed-3 | - | - | - |
| 2026-12-14T18:34:32Z | run-state | dispatch | TOOL-dEarlyRed-3 | - | - | - |
| 2026-12-14T19:37:41Z | run-state | dispatch | TOOL-dEarlyRed-8 | - | - | - |
| 2026-12-14T19:38:42Z | run-state | dispatch | TOOL-dEarlyRed-10 | - | - | - |
| 2026-12-14T19:50:36Z | run-state | dispatch | TOOL-dEarlyRed-8 | - | - | - |
| 2026-12-14T20:07:41Z | run-state | dispatch | TOOL-dEarlyRed-8 | - | - | - |
| 2026-12-14T20:19:35Z | run-state | dispatch | TOOL-dEarlyRed-9 | - | - | - |
| 2026-12-14T21:41:01Z | run-state | dispatch | TOOL-dEarlyRed-12 | - | - | - |
| 2026-12-14T21:42:17Z | run-state | dispatch | TOOL-dEarlyRed-13 | - | - | - |
| 2026-12-14T22:32:20Z | run-state | dispatch | TOOL-dEarlyRed-13 | - | - | - |
| 2026-12-14T22:39:41Z | run-state | dispatch | TOOL-dEarlyRed-12 | - | - | - |
| 2026-12-19T08:40:14Z | run-state | dispatch | TOOL-dEarlyRed-9 | - | - | - |
| 2026-12-19T08:42:47Z | run-state | dispatch | TOOL-dEarlyRed-10 | - | - | - |
| 2026-12-19T08:44:52Z | run-state | dispatch | TOOL-dEarlyRed-9 | - | - | - |
| 2026-12-19T08:49:56Z | run-state | phase | e2423ad343f9 | VERIFYING | - | - |
| 2026-12-19T09:04:23Z | run-state | phase | 942aec3b67b4 | HELD | - | - |
| 2026-12-19T18:18:43Z | run-state | phase | d17dfd585d59 | VERIFYING | - | - |
| 2026-12-20T01:13:41Z | run-state | phase | d17dfd585d59 | LANDING | - | - |

## Units

- units: 12 · shown 12 · aggregated no

| order | unit | status | commits | dispatched | briefed | built |
|---|---|---|---|---|---|---|
| 1 | TOOL-dEarlyRed-1 | CLOSED | 0 | 3 | 1 | - |
| 2 | TOOL-dEarlyRed-2 | CLOSED | 0 | 3 | 1 | - |
| 3 | TOOL-dEarlyRed-3 | CLOSED | 0 | 2 | 1 | - |
| 4 | TOOL-dEarlyRed-4 | CLOSED | 0 | 3 | 1 | - |
| 5 | TOOL-dEarlyRed-5 | CLOSED | 0 | 2 | 1 | - |
| 6 | TOOL-dEarlyRed-6 | CLOSED | 0 | 2 | 1 | - |
| 7 | TOOL-dEarlyRed-7 | CLOSED | 0 | 2 | 1 | - |
| 8 | TOOL-dEarlyRed-8 | CLOSED | 0 | 3 | 0 | - |
| 9 | TOOL-dEarlyRed-9 | CLOSED | 0 | 3 | 0 | - |
| 10 | TOOL-dEarlyRed-10 | CLOSED | 0 | 2 | 0 | - |
| 11 | TOOL-dEarlyRed-12 | CLOSED | 0 | 2 | 0 | - |
| 12 | TOOL-dEarlyRed-13 | CLOSED | 0 | 2 | 0 | - |

## Decisions

- entries: 3 · shown 3 · aggregated no
- trailer near-misses: 0
- decision-log rows the owner's: 0
- spec marks: owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 1
- excluded rows: proposal 0 · rescope 5 · dispatch 29 · review 2 · brief 7 · hold 1 · resume 1 · refusal 0 · fix-pass 0 · fix-of 0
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
| 11 | spec-mark | 1 |
| 12 | decision-log | 0 |
| 13 | ledger | 0 |

| # | source | ref | verdict |
|---|---|---|---|
| 1 | decision | memory/builds/dEarlyRed/RUN.md:152 | - |
| 2 | handoff | memory/builds/dEarlyRed/RUN.md:154 | - |
| 3 | spec-mark | memory/builds/dEarlyRed/spec/2026-12-14-spec-TOOL-dEarlyRed-2.md | - |

| # | UTC | verdict | blockers | exit |
|---|---|---|---|---|
| 1 | 2026-12-14T18:55:22Z | CLEAN WITH FIXES | 0 | - |
| 2 | 2026-12-14T21:15:19Z | CLEAN WITH FIXES | 0 | CONVERGED |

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

- anomalies: 81 · shown 0 · aggregated yes

| # | kind | subclass | count |
|---|---|---|---|
| 1 | no-progress | - | 1 |
| 2 | out-of-band-edit | - | 8 |
| 3 | refusal-loop | - | 2 |
| 4 | destructive-git | - | 62 |
| 5 | idle-gap | - | 6 |
| 6 | multi-run-session | - | 2 |

## Coverage

- journal starts: 1 joined of 1 record-creating
- unjoined starts: 0
- sessions: 1 named · 1 extracted
- idle gaps: judged yes · near an owner turn 1
- anomaly kinds: judged 12 of 12

| # | source | state | lines | bad |
|---|---|---|---|---|
| 1 | run-state | present | - | - |
| 2 | driver | present | 574 | 0 |
| 3 | gates | present | 9 | 0 |
| 4 | pushes | present | 24 | 0 |
| 5 | git | present | - | - |
| 6 | transcripts | present | - | - |
| 7 | build-folder | present | - | - |

## Data

```json
{"schema":1,"sections":{
"Summary":{"facts":{"run-state":"memory/builds/dEarlyRed/RUN.md","run":"1 of 1","start":"915d49c9576a32a9c3b9790ff61b362ad13004e2","phase":"LANDING","terminal":"no","window":"2026-12-14T14:14:46Z to 2026-12-20T01:13:41Z","window opened by":"git","window closed by":"last-activity","duration":"471535s · DERIVED from the window","own commits":"0","last own commit":"-","merged":"-","units served":"12","sources present":"7 of 7","owner turns":"launch 1 · pre-run 0 · in-window 2 · post-close 0","usage main":"requests 846 · in 1692 · out 508327 · cache-read 255857230 · cache-write 3284859","usage agent":"requests 66 · in 136 · out 93401 · cache-read 4352005 · cache-write 651192","usage workflow":"requests 1809 · in 3634 · out 1369144 · cache-read 255875819 · cache-write 5216672","attributed calls":"1962 of 2908","values withheld":"0","commitment":"sha256 e98386db295692cc25c5300dbef8907557d7ff465b90a58501a1bd9617fe960e · lines 631"},"tables":[]},
"Timeline":{"facts":{"events":"42 · shown 42 · elided 0","withheld rows":"verb 287 · push 24 · push-refused 0 · gate 9 · compact 5 · limit 175 · idle 6 · workflow 20"},"tables":[{"name":"events","header":["UTC","source","event","value","phase","rc","more"],"rows":[
["2026-12-14T14:14:46Z","run-state","phase","0ce348c940c6","RUNNING","-","-"],
["2026-12-14T14:59:51Z","run-state","brief","TOOL-dEarlyRed-4","-","-","-"],
["2026-12-14T14:59:53Z","run-state","brief","TOOL-dEarlyRed-6","-","-","-"],
["2026-12-14T15:02:07Z","run-state","dispatch","TOOL-dEarlyRed-4","-","-","-"],
["2026-12-14T15:02:31Z","run-state","brief","TOOL-dEarlyRed-2","-","-","-"],
["2026-12-14T15:04:24Z","run-state","dispatch","TOOL-dEarlyRed-2","-","-","-"],
["2026-12-14T15:06:01Z","run-state","dispatch","TOOL-dEarlyRed-6","-","-","-"],
["2026-12-14T15:07:15Z","run-state","phase","12d10b811f50","BUILDING","-","-"],
["2026-12-14T15:17:35Z","run-state","dispatch","TOOL-dEarlyRed-2","-","-","-"],
["2026-12-14T15:29:01Z","run-state","dispatch","TOOL-dEarlyRed-6","-","-","-"],
["2026-12-14T15:36:59Z","run-state","dispatch","TOOL-dEarlyRed-4","-","-","-"],
["2026-12-14T15:47:05Z","run-state","dispatch","TOOL-dEarlyRed-4","-","-","-"],
["2026-12-14T15:58:59Z","run-state","dispatch","TOOL-dEarlyRed-2","-","-","-"],
["2026-12-14T16:16:58Z","run-state","brief","TOOL-dEarlyRed-1","-","-","-"],
["2026-12-14T16:17:01Z","run-state","brief","TOOL-dEarlyRed-7","-","-","-"],
["2026-12-14T16:19:50Z","run-state","dispatch","TOOL-dEarlyRed-1","-","-","-"],
["2026-12-14T16:22:13Z","run-state","dispatch","TOOL-dEarlyRed-7","-","-","-"],
["2026-12-14T16:51:33Z","run-state","dispatch","TOOL-dEarlyRed-1","-","-","-"],
["2026-12-14T17:19:14Z","run-state","dispatch","TOOL-dEarlyRed-7","-","-","-"],
["2026-12-14T17:23:28Z","run-state","brief","TOOL-dEarlyRed-5","-","-","-"],
["2026-12-14T17:27:08Z","run-state","dispatch","TOOL-dEarlyRed-5","-","-","-"],
["2026-12-14T17:59:41Z","run-state","dispatch","TOOL-dEarlyRed-5","-","-","-"],
["2026-12-14T18:07:51Z","run-state","dispatch","TOOL-dEarlyRed-1","-","-","-"],
["2026-12-14T18:11:02Z","run-state","brief","TOOL-dEarlyRed-3","-","-","-"],
["2026-12-14T18:13:48Z","run-state","dispatch","TOOL-dEarlyRed-3","-","-","-"],
["2026-12-14T18:34:32Z","run-state","dispatch","TOOL-dEarlyRed-3","-","-","-"],
["2026-12-14T19:37:41Z","run-state","dispatch","TOOL-dEarlyRed-8","-","-","-"],
["2026-12-14T19:38:42Z","run-state","dispatch","TOOL-dEarlyRed-10","-","-","-"],
["2026-12-14T19:50:36Z","run-state","dispatch","TOOL-dEarlyRed-8","-","-","-"],
["2026-12-14T20:07:41Z","run-state","dispatch","TOOL-dEarlyRed-8","-","-","-"],
["2026-12-14T20:19:35Z","run-state","dispatch","TOOL-dEarlyRed-9","-","-","-"],
["2026-12-14T21:41:01Z","run-state","dispatch","TOOL-dEarlyRed-12","-","-","-"],
["2026-12-14T21:42:17Z","run-state","dispatch","TOOL-dEarlyRed-13","-","-","-"],
["2026-12-14T22:32:20Z","run-state","dispatch","TOOL-dEarlyRed-13","-","-","-"],
["2026-12-14T22:39:41Z","run-state","dispatch","TOOL-dEarlyRed-12","-","-","-"],
["2026-12-19T08:40:14Z","run-state","dispatch","TOOL-dEarlyRed-9","-","-","-"],
["2026-12-19T08:42:47Z","run-state","dispatch","TOOL-dEarlyRed-10","-","-","-"],
["2026-12-19T08:44:52Z","run-state","dispatch","TOOL-dEarlyRed-9","-","-","-"],
["2026-12-19T08:49:56Z","run-state","phase","e2423ad343f9","VERIFYING","-","-"],
["2026-12-19T09:04:23Z","run-state","phase","942aec3b67b4","HELD","-","-"],
["2026-12-19T18:18:43Z","run-state","phase","d17dfd585d59","VERIFYING","-","-"],
["2026-12-20T01:13:41Z","run-state","phase","d17dfd585d59","LANDING","-","-"]]}]},
"Units":{"facts":{"units":"12 · shown 12 · aggregated no"},"tables":[{"name":"units","header":["order","unit","status","commits","dispatched","briefed","built"],"rows":[
["1","TOOL-dEarlyRed-1","CLOSED","0","3","1","-"],
["2","TOOL-dEarlyRed-2","CLOSED","0","3","1","-"],
["3","TOOL-dEarlyRed-3","CLOSED","0","2","1","-"],
["4","TOOL-dEarlyRed-4","CLOSED","0","3","1","-"],
["5","TOOL-dEarlyRed-5","CLOSED","0","2","1","-"],
["6","TOOL-dEarlyRed-6","CLOSED","0","2","1","-"],
["7","TOOL-dEarlyRed-7","CLOSED","0","2","1","-"],
["8","TOOL-dEarlyRed-8","CLOSED","0","3","0","-"],
["9","TOOL-dEarlyRed-9","CLOSED","0","3","0","-"],
["10","TOOL-dEarlyRed-10","CLOSED","0","2","0","-"],
["11","TOOL-dEarlyRed-12","CLOSED","0","2","0","-"],
["12","TOOL-dEarlyRed-13","CLOSED","0","2","0","-"]]}]},
"Decisions":{"facts":{"entries":"3 · shown 3 · aggregated no","trailer near-misses":"0","decision-log rows the owner's":"0","spec marks":"owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 1","excluded rows":"proposal 0 · rescope 5 · dispatch 29 · review 2 · brief 7 · hold 1 · resume 1 · refusal 0 · fix-pass 0 · fix-of 0","review rounds":"2 · shown 2 · aggregated no"},"tables":[{"name":"by-source","header":["#","source","entries"],"rows":[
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
["11","spec-mark","1"],
["12","decision-log","0"],
["13","ledger","0"]]},
{"name":"entries","header":["#","source","ref","verdict"],"rows":[
["1","decision","memory/builds/dEarlyRed/RUN.md:152","-"],
["2","handoff","memory/builds/dEarlyRed/RUN.md:154","-"],
["3","spec-mark","memory/builds/dEarlyRed/spec/2026-12-14-spec-TOOL-dEarlyRed-2.md","-"]]},
{"name":"rounds","header":["#","UTC","verdict","blockers","exit"],"rows":[
["1","2026-12-14T18:55:22Z","CLEAN WITH FIXES","0","-"],
["2","2026-12-14T21:15:19Z","CLEAN WITH FIXES","0","CONVERGED"]]}]},
"Conformance":{"facts":{"items":"5 · shown 5 · aggregated no"},"tables":[{"name":"items","header":["#","item","unit","state"],"rows":[
["1","brief-before-build","-","UNJUDGEABLE"],
["2","phases-walked","-","MET"],
["3","green-at-close","-","UNMET"],
["4","keepalive-reaped","-","MET"],
["5","review-exited","-","MET"]]}]},
"Anomalies":{"facts":{"anomalies":"81 · shown 0 · aggregated yes"},"tables":[{"name":"by-kind","header":["#","kind","subclass","count"],"rows":[
["1","no-progress","-","1"],
["2","out-of-band-edit","-","8"],
["3","refusal-loop","-","2"],
["4","destructive-git","-","62"],
["5","idle-gap","-","6"],
["6","multi-run-session","-","2"]]}]},
"Coverage":{"facts":{"journal starts":"1 joined of 1 record-creating","unjoined starts":"0","sessions":"1 named · 1 extracted","idle gaps":"judged yes · near an owner turn 1","anomaly kinds":"judged 12 of 12"},"tables":[{"name":"sources","header":["#","source","state","lines","bad"],"rows":[
["1","run-state","present","-","-"],
["2","driver","present","574","0"],
["3","gates","present","9","0"],
["4","pushes","present","24","0"],
["5","git","present","-","-"],
["6","transcripts","present","-","-"],
["7","build-folder","present","-","-"]]}]}}}
```
