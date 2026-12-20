# Run record

**Serves:** log TOOL-dEarlyVerdict-1..8 TOOL-dEarlyVerdict-10
**Caused-by:** TOOL-dEarlyVerdict-1

Rendered from the run model by the runlog kit's `record` command. Every value below is drawn from a closed schema, so no line carries free text. Re-render it rather than edit it.

## Summary

- run-state: memory/builds/dEarlyVerdict/RUN.md
- run: 1 of 1
- start: 306138f581f612fcc95ee53ff4a943d35674260c
- phase: VERIFYING
- terminal: no
- window: 2026-12-14T14:54:45Z to 2026-12-20T01:55:02Z
- window opened by: git
- window closed by: last-activity
- duration: 471617s · DERIVED from the window
- own commits: 0
- last own commit: -
- merged: -
- units served: 9
- sources present: 7 of 7
- owner turns: launch 1 · pre-run 0 · in-window 4 · post-close 0
- usage main: requests 755 · in 1510 · out 445357 · cache-read 216853544 · cache-write 2222520
- usage agent: requests 494 · in 1016 · out 500175 · cache-read 104045089 · cache-write 1593451
- usage workflow: requests 1148 · in 2318 · out 737583 · cache-read 147397091 · cache-write 3205319
- attributed calls: 1962 of 2494
- values withheld: 0
- commitment: sha256 d1d883e38d8efbd05b495cb9adfad6e5cea3b350a0d61bdbf034783acb34a5d2 · lines 857

## Timeline

- events: 36 · shown 36 · elided 0
- withheld rows: verb 372 · push 51 · push-refused 0 · gate 12 · compact 5 · limit 178 · idle 26 · workflow 12

| UTC | source | event | value | phase | rc | more |
|---|---|---|---|---|---|---|
| 2026-12-14T14:54:45Z | run-state | phase | 527e0c25c343 | RUNNING | - | - |
| 2026-12-14T15:01:46Z | run-state | dispatch | TOOL-dEarlyVerdict-1 | - | - | - |
| 2026-12-14T15:02:17Z | run-state | brief | TOOL-dEarlyVerdict-1 | - | - | - |
| 2026-12-14T15:20:14Z | run-state | dispatch | TOOL-dEarlyVerdict-1 | - | - | - |
| 2026-12-14T15:29:14Z | run-state | dispatch | TOOL-dEarlyVerdict-1 | - | - | - |
| 2026-12-14T15:59:11Z | run-state | dispatch | TOOL-dEarlyVerdict-2 | - | - | - |
| 2026-12-14T15:59:40Z | run-state | brief | TOOL-dEarlyVerdict-2 | - | - | - |
| 2026-12-14T16:13:32Z | run-state | dispatch | TOOL-dEarlyVerdict-2 | - | - | - |
| 2026-12-14T16:21:57Z | run-state | dispatch | TOOL-dEarlyVerdict-2 | - | - | - |
| 2026-12-14T16:50:19Z | run-state | dispatch | TOOL-dEarlyVerdict-3 | - | - | - |
| 2026-12-14T16:50:59Z | run-state | brief | TOOL-dEarlyVerdict-3 | - | - | - |
| 2026-12-14T17:02:04Z | run-state | dispatch | TOOL-dEarlyVerdict-3 | - | - | - |
| 2026-12-14T17:27:22Z | run-state | dispatch | TOOL-dEarlyVerdict-4 | - | - | - |
| 2026-12-14T17:27:48Z | run-state | brief | TOOL-dEarlyVerdict-4 | - | - | - |
| 2026-12-14T17:31:37Z | run-state | dispatch | TOOL-dEarlyVerdict-4 | - | - | - |
| 2026-12-14T17:41:13Z | run-state | dispatch | TOOL-dEarlyVerdict-4 | - | - | - |
| 2026-12-14T18:00:06Z | run-state | dispatch | TOOL-dEarlyVerdict-5 | - | - | - |
| 2026-12-14T18:00:39Z | run-state | brief | TOOL-dEarlyVerdict-5 | - | - | - |
| 2026-12-14T18:10:28Z | run-state | dispatch | TOOL-dEarlyVerdict-5 | - | - | - |
| 2026-12-14T18:17:53Z | run-state | dispatch | TOOL-dEarlyVerdict-5 | - | - | - |
| 2026-12-14T18:36:31Z | run-state | dispatch | TOOL-dEarlyVerdict-6 | - | - | - |
| 2026-12-14T18:37:17Z | run-state | brief | TOOL-dEarlyVerdict-6 | - | - | - |
| 2026-12-14T18:52:41Z | run-state | dispatch | TOOL-dEarlyVerdict-6 | - | - | - |
| 2026-12-14T19:01:04Z | run-state | dispatch | TOOL-dEarlyVerdict-6 | - | - | - |
| 2026-12-14T19:31:08Z | run-state | dispatch | TOOL-dEarlyVerdict-7 | - | - | - |
| 2026-12-14T19:32:17Z | run-state | brief | TOOL-dEarlyVerdict-7 | - | - | - |
| 2026-12-14T19:49:38Z | run-state | dispatch | TOOL-dEarlyVerdict-7 | - | - | - |
| 2026-12-14T20:23:40Z | run-state | dispatch | TOOL-dEarlyVerdict-8 | - | - | - |
| 2026-12-14T20:25:08Z | run-state | brief | TOOL-dEarlyVerdict-8 | - | - | - |
| 2026-12-14T20:26:05Z | run-state | dispatch | TOOL-dEarlyVerdict-8 | - | - | - |
| 2026-12-14T20:38:36Z | run-state | dispatch | TOOL-dEarlyVerdict-8 | - | - | - |
| 2026-12-14T20:53:25Z | run-state | dispatch | TOOL-dEarlyVerdict-8 | - | - | - |
| 2026-12-14T22:33:42Z | run-state | dispatch | TOOL-dEarlyVerdict-10 | - | - | - |
| 2026-12-14T22:34:36Z | run-state | brief | TOOL-dEarlyVerdict-10 | - | - | - |
| 2026-12-19T08:53:45Z | run-state | dispatch | TOOL-dEarlyVerdict-10 | - | - | - |
| 2026-12-19T11:24:30Z | run-state | phase | d9c510faf22a | VERIFYING | - | - |

## Units

- units: 9 · shown 9 · aggregated no

| order | unit | status | commits | dispatched | briefed | built |
|---|---|---|---|---|---|---|
| 1 | TOOL-dEarlyVerdict-1 | CLOSED | 0 | 3 | 1 | - |
| 2 | TOOL-dEarlyVerdict-2 | CLOSED | 0 | 3 | 1 | - |
| 3 | TOOL-dEarlyVerdict-3 | CLOSED | 0 | 2 | 1 | - |
| 4 | TOOL-dEarlyVerdict-4 | CLOSED | 0 | 3 | 1 | - |
| 5 | TOOL-dEarlyVerdict-5 | CLOSED | 0 | 3 | 1 | - |
| 6 | TOOL-dEarlyVerdict-6 | CLOSED | 0 | 3 | 1 | - |
| 7 | TOOL-dEarlyVerdict-7 | CLOSED | 0 | 2 | 1 | - |
| 8 | TOOL-dEarlyVerdict-8 | CLOSED | 0 | 4 | 1 | - |
| 10 | TOOL-dEarlyVerdict-10 | CLOSED | 0 | 2 | 1 | - |

## Decisions

- entries: 7 · shown 7 · aggregated no
- trailer near-misses: 0
- decision-log rows the owner's: 0
- spec marks: owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 3
- excluded rows: proposal 0 · rescope 1 · dispatch 25 · review 1 · brief 9 · hold 0 · resume 1 · refusal 0 · fix-pass 0 · fix-of 0
- review rounds: 1 · shown 1 · aggregated no

| # | source | entries |
|---|---|---|
| 1 | decision | 4 |
| 2 | abort | 0 |
| 3 | override | 0 |
| 4 | waiver | 0 |
| 5 | handoff | 0 |
| 6 | rescope-retire | 0 |
| 7 | rescope-supersede | 0 |
| 8 | rescope-defer | 0 |
| 9 | review | 0 |
| 10 | trailer | 0 |
| 11 | spec-mark | 3 |
| 12 | decision-log | 0 |
| 13 | ledger | 0 |

| # | source | ref | verdict |
|---|---|---|---|
| 1 | decision | memory/builds/dEarlyVerdict/RUN.md:122 | - |
| 2 | decision | memory/builds/dEarlyVerdict/RUN.md:129 | - |
| 3 | decision | memory/builds/dEarlyVerdict/RUN.md:131 | - |
| 4 | decision | memory/builds/dEarlyVerdict/RUN.md:133 | - |
| 5 | spec-mark | memory/builds/dEarlyVerdict/spec/2026-12-14-spec-TOOL-dEarlyVerdict-3.md | - |
| 6 | spec-mark | memory/builds/dEarlyVerdict/spec/2026-12-14-spec-TOOL-dEarlyVerdict-5.md | - |
| 7 | spec-mark | memory/builds/dEarlyVerdict/spec/2026-12-14-spec-TOOL-dEarlyVerdict-6.md | - |

| # | UTC | verdict | blockers | exit |
|---|---|---|---|---|
| 1 | 2026-12-14T21:40:09Z | CLEAN WITH FIXES | 0 | CONVERGED |

## Conformance

- items: 5 · shown 5 · aggregated no

| # | item | unit | state |
|---|---|---|---|
| 1 | brief-before-build | - | UNJUDGEABLE |
| 2 | phases-walked | - | UNJUDGEABLE |
| 3 | green-at-close | - | UNJUDGEABLE |
| 4 | keepalive-reaped | - | MET |
| 5 | review-exited | - | MET |

## Anomalies

- anomalies: 46 · shown 0 · aggregated yes

| # | kind | subclass | count |
|---|---|---|---|
| 1 | no-progress | - | 1 |
| 2 | out-of-band-edit | - | 2 |
| 3 | killed-verb | - | 4 |
| 4 | destructive-git | - | 11 |
| 5 | idle-gap | - | 26 |
| 6 | multi-run-session | - | 2 |

## Coverage

- journal starts: 1 joined of 1 record-creating
- unjoined starts: 0
- sessions: 1 named · 1 extracted
- idle gaps: judged yes · near an owner turn 4
- anomaly kinds: judged 12 of 12

| # | source | state | lines | bad |
|---|---|---|---|---|
| 1 | run-state | present | - | - |
| 2 | driver | present | 743 | 0 |
| 3 | gates | present | 12 | 0 |
| 4 | pushes | present | 51 | 0 |
| 5 | git | present | - | - |
| 6 | transcripts | present | - | - |
| 7 | build-folder | present | - | - |

## Data

```json
{"schema":1,"sections":{
"Summary":{"facts":{"run-state":"memory/builds/dEarlyVerdict/RUN.md","run":"1 of 1","start":"306138f581f612fcc95ee53ff4a943d35674260c","phase":"VERIFYING","terminal":"no","window":"2026-12-14T14:54:45Z to 2026-12-20T01:55:02Z","window opened by":"git","window closed by":"last-activity","duration":"471617s · DERIVED from the window","own commits":"0","last own commit":"-","merged":"-","units served":"9","sources present":"7 of 7","owner turns":"launch 1 · pre-run 0 · in-window 4 · post-close 0","usage main":"requests 755 · in 1510 · out 445357 · cache-read 216853544 · cache-write 2222520","usage agent":"requests 494 · in 1016 · out 500175 · cache-read 104045089 · cache-write 1593451","usage workflow":"requests 1148 · in 2318 · out 737583 · cache-read 147397091 · cache-write 3205319","attributed calls":"1962 of 2494","values withheld":"0","commitment":"sha256 d1d883e38d8efbd05b495cb9adfad6e5cea3b350a0d61bdbf034783acb34a5d2 · lines 857"},"tables":[]},
"Timeline":{"facts":{"events":"36 · shown 36 · elided 0","withheld rows":"verb 372 · push 51 · push-refused 0 · gate 12 · compact 5 · limit 178 · idle 26 · workflow 12"},"tables":[{"name":"events","header":["UTC","source","event","value","phase","rc","more"],"rows":[
["2026-12-14T14:54:45Z","run-state","phase","527e0c25c343","RUNNING","-","-"],
["2026-12-14T15:01:46Z","run-state","dispatch","TOOL-dEarlyVerdict-1","-","-","-"],
["2026-12-14T15:02:17Z","run-state","brief","TOOL-dEarlyVerdict-1","-","-","-"],
["2026-12-14T15:20:14Z","run-state","dispatch","TOOL-dEarlyVerdict-1","-","-","-"],
["2026-12-14T15:29:14Z","run-state","dispatch","TOOL-dEarlyVerdict-1","-","-","-"],
["2026-12-14T15:59:11Z","run-state","dispatch","TOOL-dEarlyVerdict-2","-","-","-"],
["2026-12-14T15:59:40Z","run-state","brief","TOOL-dEarlyVerdict-2","-","-","-"],
["2026-12-14T16:13:32Z","run-state","dispatch","TOOL-dEarlyVerdict-2","-","-","-"],
["2026-12-14T16:21:57Z","run-state","dispatch","TOOL-dEarlyVerdict-2","-","-","-"],
["2026-12-14T16:50:19Z","run-state","dispatch","TOOL-dEarlyVerdict-3","-","-","-"],
["2026-12-14T16:50:59Z","run-state","brief","TOOL-dEarlyVerdict-3","-","-","-"],
["2026-12-14T17:02:04Z","run-state","dispatch","TOOL-dEarlyVerdict-3","-","-","-"],
["2026-12-14T17:27:22Z","run-state","dispatch","TOOL-dEarlyVerdict-4","-","-","-"],
["2026-12-14T17:27:48Z","run-state","brief","TOOL-dEarlyVerdict-4","-","-","-"],
["2026-12-14T17:31:37Z","run-state","dispatch","TOOL-dEarlyVerdict-4","-","-","-"],
["2026-12-14T17:41:13Z","run-state","dispatch","TOOL-dEarlyVerdict-4","-","-","-"],
["2026-12-14T18:00:06Z","run-state","dispatch","TOOL-dEarlyVerdict-5","-","-","-"],
["2026-12-14T18:00:39Z","run-state","brief","TOOL-dEarlyVerdict-5","-","-","-"],
["2026-12-14T18:10:28Z","run-state","dispatch","TOOL-dEarlyVerdict-5","-","-","-"],
["2026-12-14T18:17:53Z","run-state","dispatch","TOOL-dEarlyVerdict-5","-","-","-"],
["2026-12-14T18:36:31Z","run-state","dispatch","TOOL-dEarlyVerdict-6","-","-","-"],
["2026-12-14T18:37:17Z","run-state","brief","TOOL-dEarlyVerdict-6","-","-","-"],
["2026-12-14T18:52:41Z","run-state","dispatch","TOOL-dEarlyVerdict-6","-","-","-"],
["2026-12-14T19:01:04Z","run-state","dispatch","TOOL-dEarlyVerdict-6","-","-","-"],
["2026-12-14T19:31:08Z","run-state","dispatch","TOOL-dEarlyVerdict-7","-","-","-"],
["2026-12-14T19:32:17Z","run-state","brief","TOOL-dEarlyVerdict-7","-","-","-"],
["2026-12-14T19:49:38Z","run-state","dispatch","TOOL-dEarlyVerdict-7","-","-","-"],
["2026-12-14T20:23:40Z","run-state","dispatch","TOOL-dEarlyVerdict-8","-","-","-"],
["2026-12-14T20:25:08Z","run-state","brief","TOOL-dEarlyVerdict-8","-","-","-"],
["2026-12-14T20:26:05Z","run-state","dispatch","TOOL-dEarlyVerdict-8","-","-","-"],
["2026-12-14T20:38:36Z","run-state","dispatch","TOOL-dEarlyVerdict-8","-","-","-"],
["2026-12-14T20:53:25Z","run-state","dispatch","TOOL-dEarlyVerdict-8","-","-","-"],
["2026-12-14T22:33:42Z","run-state","dispatch","TOOL-dEarlyVerdict-10","-","-","-"],
["2026-12-14T22:34:36Z","run-state","brief","TOOL-dEarlyVerdict-10","-","-","-"],
["2026-12-19T08:53:45Z","run-state","dispatch","TOOL-dEarlyVerdict-10","-","-","-"],
["2026-12-19T11:24:30Z","run-state","phase","d9c510faf22a","VERIFYING","-","-"]]}]},
"Units":{"facts":{"units":"9 · shown 9 · aggregated no"},"tables":[{"name":"units","header":["order","unit","status","commits","dispatched","briefed","built"],"rows":[
["1","TOOL-dEarlyVerdict-1","CLOSED","0","3","1","-"],
["2","TOOL-dEarlyVerdict-2","CLOSED","0","3","1","-"],
["3","TOOL-dEarlyVerdict-3","CLOSED","0","2","1","-"],
["4","TOOL-dEarlyVerdict-4","CLOSED","0","3","1","-"],
["5","TOOL-dEarlyVerdict-5","CLOSED","0","3","1","-"],
["6","TOOL-dEarlyVerdict-6","CLOSED","0","3","1","-"],
["7","TOOL-dEarlyVerdict-7","CLOSED","0","2","1","-"],
["8","TOOL-dEarlyVerdict-8","CLOSED","0","4","1","-"],
["10","TOOL-dEarlyVerdict-10","CLOSED","0","2","1","-"]]}]},
"Decisions":{"facts":{"entries":"7 · shown 7 · aggregated no","trailer near-misses":"0","decision-log rows the owner's":"0","spec marks":"owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 3","excluded rows":"proposal 0 · rescope 1 · dispatch 25 · review 1 · brief 9 · hold 0 · resume 1 · refusal 0 · fix-pass 0 · fix-of 0","review rounds":"1 · shown 1 · aggregated no"},"tables":[{"name":"by-source","header":["#","source","entries"],"rows":[
["1","decision","4"],
["2","abort","0"],
["3","override","0"],
["4","waiver","0"],
["5","handoff","0"],
["6","rescope-retire","0"],
["7","rescope-supersede","0"],
["8","rescope-defer","0"],
["9","review","0"],
["10","trailer","0"],
["11","spec-mark","3"],
["12","decision-log","0"],
["13","ledger","0"]]},
{"name":"entries","header":["#","source","ref","verdict"],"rows":[
["1","decision","memory/builds/dEarlyVerdict/RUN.md:122","-"],
["2","decision","memory/builds/dEarlyVerdict/RUN.md:129","-"],
["3","decision","memory/builds/dEarlyVerdict/RUN.md:131","-"],
["4","decision","memory/builds/dEarlyVerdict/RUN.md:133","-"],
["5","spec-mark","memory/builds/dEarlyVerdict/spec/2026-12-14-spec-TOOL-dEarlyVerdict-3.md","-"],
["6","spec-mark","memory/builds/dEarlyVerdict/spec/2026-12-14-spec-TOOL-dEarlyVerdict-5.md","-"],
["7","spec-mark","memory/builds/dEarlyVerdict/spec/2026-12-14-spec-TOOL-dEarlyVerdict-6.md","-"]]},
{"name":"rounds","header":["#","UTC","verdict","blockers","exit"],"rows":[
["1","2026-12-14T21:40:09Z","CLEAN WITH FIXES","0","CONVERGED"]]}]},
"Conformance":{"facts":{"items":"5 · shown 5 · aggregated no"},"tables":[{"name":"items","header":["#","item","unit","state"],"rows":[
["1","brief-before-build","-","UNJUDGEABLE"],
["2","phases-walked","-","UNJUDGEABLE"],
["3","green-at-close","-","UNJUDGEABLE"],
["4","keepalive-reaped","-","MET"],
["5","review-exited","-","MET"]]}]},
"Anomalies":{"facts":{"anomalies":"46 · shown 0 · aggregated yes"},"tables":[{"name":"by-kind","header":["#","kind","subclass","count"],"rows":[
["1","no-progress","-","1"],
["2","out-of-band-edit","-","2"],
["3","killed-verb","-","4"],
["4","destructive-git","-","11"],
["5","idle-gap","-","26"],
["6","multi-run-session","-","2"]]}]},
"Coverage":{"facts":{"journal starts":"1 joined of 1 record-creating","unjoined starts":"0","sessions":"1 named · 1 extracted","idle gaps":"judged yes · near an owner turn 4","anomaly kinds":"judged 12 of 12"},"tables":[{"name":"sources","header":["#","source","state","lines","bad"],"rows":[
["1","run-state","present","-","-"],
["2","driver","present","743","0"],
["3","gates","present","12","0"],
["4","pushes","present","51","0"],
["5","git","present","-","-"],
["6","transcripts","present","-","-"],
["7","build-folder","present","-","-"]]}]}}}
```
