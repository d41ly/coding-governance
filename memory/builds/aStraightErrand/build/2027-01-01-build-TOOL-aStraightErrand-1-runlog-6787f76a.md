# Run record

**Serves:** log TOOL-aStraightErrand-1..3 TOOL-aStraightErrand-8
**Caused-by:** TOOL-aStraightErrand-1

Rendered from the run model by the runlog kit's `record` command. Every value below is drawn from a closed schema, so no line carries free text. Re-render it rather than edit it.

## Summary

- run-state: memory/builds/aStraightErrand/RUN.md
- run: 1 of 1
- start: 6787f76af44ea9e02be5917a48d626084ea58f5a
- phase: LANDING
- terminal: no
- window: 2026-12-26T00:59:09Z to 2027-01-01T13:52:40Z
- window opened by: git
- window closed by: last-activity
- duration: 564811s · DERIVED from the window
- own commits: 0
- last own commit: -
- merged: -
- units served: 4
- sources present: 7 of 7
- owner turns: launch 1 · pre-run 0 · in-window 7 · post-close 0
- usage main: requests 445 · in 1014 · out 320210 · cache-read 213682096 · cache-write 3106859
- usage agent: requests 1156 · in 2350 · out 1116748 · cache-read 104428827 · cache-write 6576610
- usage workflow: requests 128 · in 256 · out 223777 · cache-read 7034903 · cache-write 2144437
- attributed calls: 678 of 2471
- values withheld: 0
- commitment: sha256 28761a5e7ef8cd21e255e5ea5457e74902dfe5e22aceb05be3b289068aefefbd · lines 243

## Timeline

- events: 17 · shown 17 · elided 0
- withheld rows: verb 98 · push 22 · push-refused 0 · gate 3 · compact 4 · limit 0 · idle 23 · workflow 2

| UTC | source | event | value | phase | rc | more |
|---|---|---|---|---|---|---|
| 2026-12-26T00:59:09Z | run-state | phase | 23fb5e46cb4a | RUNNING | - | - |
| 2026-12-26T02:14:00Z | run-state | phase | c822b0b0d9e2 | TESTING | - | - |
| 2026-12-26T04:26:20Z | run-state | brief | TOOL-aStraightErrand-3 | - | - | - |
| 2026-12-26T04:28:44Z | run-state | phase | 6b953d25288a | BUILDING | - | - |
| 2026-12-26T04:31:04Z | run-state | dispatch | TOOL-aStraightErrand-3 | - | - | - |
| 2026-12-26T04:43:03Z | run-state | brief | TOOL-aStraightErrand-1 | - | - | - |
| 2026-12-26T04:47:02Z | run-state | dispatch | TOOL-aStraightErrand-1 | - | - | - |
| 2026-12-26T05:32:34Z | run-state | dispatch | TOOL-aStraightErrand-2 | - | - | - |
| 2026-12-26T05:32:38Z | run-state | brief | TOOL-aStraightErrand-2 | - | - | - |
| 2026-12-26T06:16:35Z | run-state | dispatch | TOOL-aStraightErrand-8 | - | - | - |
| 2026-12-26T06:21:05Z | run-state | brief | TOOL-aStraightErrand-8 | - | - | - |
| 2026-12-26T06:38:51Z | run-state | dispatch | TOOL-aStraightErrand-1 | - | - | - |
| 2026-12-26T08:07:37Z | run-state | dispatch | TOOL-aStraightErrand-1 | - | - | - |
| 2026-12-26T08:46:15Z | run-state | phase | cbe19f834601 | VERIFYING | - | - |
| 2026-12-26T11:13:08Z | run-state | phase | bc4996c9352f | HELD | - | - |
| 2027-01-01T11:17:56Z | run-state | phase | 3925cfe26565 | VERIFYING | - | - |
| 2027-01-01T13:52:40Z | run-state | phase | d06f0c90215b | LANDING | - | - |

## Units

- units: 4 · shown 4 · aggregated no
- acts: 0 · shown 0

| order | unit | status | commits | dispatched | briefed | built |
|---|---|---|---|---|---|---|
| 1 | TOOL-aStraightErrand-3 | CLOSED | 0 | 1 | 1 | - |
| 2 | TOOL-aStraightErrand-1 | CLOSED | 0 | 3 | 1 | - |
| 3 | TOOL-aStraightErrand-2 | CLOSED | 0 | 1 | 1 | - |
| 4 | TOOL-aStraightErrand-8 | CLOSED | 0 | 1 | 1 | - |

## Decisions

- entries: 7 · shown 7 · aggregated no
- trailer near-misses: 0
- decision-log rows the owner's: 0
- spec marks: owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 4
- excluded rows: proposal 0 · rescope 3 · dispatch 6 · review 2 · brief 4 · hold 1 · resume 1 · refusal 0 · fix-pass 0 · fix-of 0
- review rounds: 2 · shown 2 · aggregated no

| # | source | entries |
|---|---|---|
| 1 | decision | 2 |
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
| 1 | decision | memory/builds/aStraightErrand/RUN.md:81 | - |
| 2 | decision | memory/builds/aStraightErrand/RUN.md:83 | - |
| 3 | handoff | memory/builds/aStraightErrand/RUN.md:85 | - |
| 4 | spec-mark | memory/builds/aStraightErrand/spec/2026-12-26-spec-TOOL-aStraightErrand-1.md | - |
| 5 | spec-mark | memory/builds/aStraightErrand/spec/2026-12-26-spec-TOOL-aStraightErrand-1.md | - |
| 6 | spec-mark | memory/builds/aStraightErrand/spec/2026-12-26-spec-TOOL-aStraightErrand-1.md | - |
| 7 | spec-mark | memory/builds/aStraightErrand/spec/2026-12-26-spec-TOOL-aStraightErrand-2.md | - |

| # | UTC | verdict | blockers | exit |
|---|---|---|---|---|
| 1 | 2026-12-26T06:11:41Z | BLOCKED | 1 | - |
| 2 | 2026-12-26T08:38:13Z | CLEAN WITH FIXES | 0 | CONVERGED |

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

- anomalies: 46 · shown 0 · aggregated yes

| # | kind | subclass | count |
|---|---|---|---|
| 1 | no-progress | - | 1 |
| 2 | out-of-band-edit | - | 6 |
| 3 | refusal-loop | - | 1 |
| 4 | killed-verb | - | 5 |
| 5 | destructive-git | - | 7 |
| 6 | idle-gap | - | 23 |
| 7 | multi-run-session | - | 3 |

## Coverage

- journal starts: 1 joined of 1 record-creating
- unjoined starts: 0
- sessions: 1 named · 1 extracted
- idle gaps: judged yes · near an owner turn 6
- anomaly kinds: judged 12 of 12

| # | source | state | lines | bad |
|---|---|---|---|---|
| 1 | run-state | present | - | - |
| 2 | driver | present | 196 | 1 |
| 3 | gates | present | 3 | 0 |
| 4 | pushes | present | 22 | 0 |
| 5 | git | present | - | - |
| 6 | transcripts | present | - | - |
| 7 | build-folder | present | - | - |

## Data

```json
{"schema":1,"sections":{
"Summary":{"facts":{"run-state":"memory/builds/aStraightErrand/RUN.md","run":"1 of 1","start":"6787f76af44ea9e02be5917a48d626084ea58f5a","phase":"LANDING","terminal":"no","window":"2026-12-26T00:59:09Z to 2027-01-01T13:52:40Z","window opened by":"git","window closed by":"last-activity","duration":"564811s · DERIVED from the window","own commits":"0","last own commit":"-","merged":"-","units served":"4","sources present":"7 of 7","owner turns":"launch 1 · pre-run 0 · in-window 7 · post-close 0","usage main":"requests 445 · in 1014 · out 320210 · cache-read 213682096 · cache-write 3106859","usage agent":"requests 1156 · in 2350 · out 1116748 · cache-read 104428827 · cache-write 6576610","usage workflow":"requests 128 · in 256 · out 223777 · cache-read 7034903 · cache-write 2144437","attributed calls":"678 of 2471","values withheld":"0","commitment":"sha256 28761a5e7ef8cd21e255e5ea5457e74902dfe5e22aceb05be3b289068aefefbd · lines 243"},"tables":[]},
"Timeline":{"facts":{"events":"17 · shown 17 · elided 0","withheld rows":"verb 98 · push 22 · push-refused 0 · gate 3 · compact 4 · limit 0 · idle 23 · workflow 2"},"tables":[{"name":"events","header":["UTC","source","event","value","phase","rc","more"],"rows":[
["2026-12-26T00:59:09Z","run-state","phase","23fb5e46cb4a","RUNNING","-","-"],
["2026-12-26T02:14:00Z","run-state","phase","c822b0b0d9e2","TESTING","-","-"],
["2026-12-26T04:26:20Z","run-state","brief","TOOL-aStraightErrand-3","-","-","-"],
["2026-12-26T04:28:44Z","run-state","phase","6b953d25288a","BUILDING","-","-"],
["2026-12-26T04:31:04Z","run-state","dispatch","TOOL-aStraightErrand-3","-","-","-"],
["2026-12-26T04:43:03Z","run-state","brief","TOOL-aStraightErrand-1","-","-","-"],
["2026-12-26T04:47:02Z","run-state","dispatch","TOOL-aStraightErrand-1","-","-","-"],
["2026-12-26T05:32:34Z","run-state","dispatch","TOOL-aStraightErrand-2","-","-","-"],
["2026-12-26T05:32:38Z","run-state","brief","TOOL-aStraightErrand-2","-","-","-"],
["2026-12-26T06:16:35Z","run-state","dispatch","TOOL-aStraightErrand-8","-","-","-"],
["2026-12-26T06:21:05Z","run-state","brief","TOOL-aStraightErrand-8","-","-","-"],
["2026-12-26T06:38:51Z","run-state","dispatch","TOOL-aStraightErrand-1","-","-","-"],
["2026-12-26T08:07:37Z","run-state","dispatch","TOOL-aStraightErrand-1","-","-","-"],
["2026-12-26T08:46:15Z","run-state","phase","cbe19f834601","VERIFYING","-","-"],
["2026-12-26T11:13:08Z","run-state","phase","bc4996c9352f","HELD","-","-"],
["2027-01-01T11:17:56Z","run-state","phase","3925cfe26565","VERIFYING","-","-"],
["2027-01-01T13:52:40Z","run-state","phase","d06f0c90215b","LANDING","-","-"]]}]},
"Units":{"facts":{"units":"4 · shown 4 · aggregated no","acts":"0 · shown 0"},"tables":[{"name":"units","header":["order","unit","status","commits","dispatched","briefed","built"],"rows":[
["1","TOOL-aStraightErrand-3","CLOSED","0","1","1","-"],
["2","TOOL-aStraightErrand-1","CLOSED","0","3","1","-"],
["3","TOOL-aStraightErrand-2","CLOSED","0","1","1","-"],
["4","TOOL-aStraightErrand-8","CLOSED","0","1","1","-"]]}]},
"Decisions":{"facts":{"entries":"7 · shown 7 · aggregated no","trailer near-misses":"0","decision-log rows the owner's":"0","spec marks":"owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 4","excluded rows":"proposal 0 · rescope 3 · dispatch 6 · review 2 · brief 4 · hold 1 · resume 1 · refusal 0 · fix-pass 0 · fix-of 0","review rounds":"2 · shown 2 · aggregated no"},"tables":[{"name":"by-source","header":["#","source","entries"],"rows":[
["1","decision","2"],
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
["1","decision","memory/builds/aStraightErrand/RUN.md:81","-"],
["2","decision","memory/builds/aStraightErrand/RUN.md:83","-"],
["3","handoff","memory/builds/aStraightErrand/RUN.md:85","-"],
["4","spec-mark","memory/builds/aStraightErrand/spec/2026-12-26-spec-TOOL-aStraightErrand-1.md","-"],
["5","spec-mark","memory/builds/aStraightErrand/spec/2026-12-26-spec-TOOL-aStraightErrand-1.md","-"],
["6","spec-mark","memory/builds/aStraightErrand/spec/2026-12-26-spec-TOOL-aStraightErrand-1.md","-"],
["7","spec-mark","memory/builds/aStraightErrand/spec/2026-12-26-spec-TOOL-aStraightErrand-2.md","-"]]},
{"name":"rounds","header":["#","UTC","verdict","blockers","exit"],"rows":[
["1","2026-12-26T06:11:41Z","BLOCKED","1","-"],
["2","2026-12-26T08:38:13Z","CLEAN WITH FIXES","0","CONVERGED"]]}]},
"Conformance":{"facts":{"items":"5 · shown 5 · aggregated no"},"tables":[{"name":"items","header":["#","item","unit","state"],"rows":[
["1","brief-before-build","-","UNJUDGEABLE"],
["2","phases-walked","-","MET"],
["3","green-at-close","-","MET"],
["4","keepalive-reaped","-","MET"],
["5","review-exited","-","MET"]]}]},
"Anomalies":{"facts":{"anomalies":"46 · shown 0 · aggregated yes"},"tables":[{"name":"by-kind","header":["#","kind","subclass","count"],"rows":[
["1","no-progress","-","1"],
["2","out-of-band-edit","-","6"],
["3","refusal-loop","-","1"],
["4","killed-verb","-","5"],
["5","destructive-git","-","7"],
["6","idle-gap","-","23"],
["7","multi-run-session","-","3"]]}]},
"Coverage":{"facts":{"journal starts":"1 joined of 1 record-creating","unjoined starts":"0","sessions":"1 named · 1 extracted","idle gaps":"judged yes · near an owner turn 6","anomaly kinds":"judged 12 of 12"},"tables":[{"name":"sources","header":["#","source","state","lines","bad"],"rows":[
["1","run-state","present","-","-"],
["2","driver","present","196","1"],
["3","gates","present","3","0"],
["4","pushes","present","22","0"],
["5","git","present","-","-"],
["6","transcripts","present","-","-"],
["7","build-folder","present","-","-"]]}]}}}
```
