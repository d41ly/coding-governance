# Run record

**Serves:** log TOOL-dOwnedPocket-1..2
**Caused-by:** TOOL-dOwnedPocket-1

Rendered from the run model by the runlog kit's `record` command. Every value below is drawn from a closed schema, so no line carries free text. Re-render it rather than edit it.

## Summary

- run-state: memory/builds/dOwnedPocket/RUN.md
- run: 1 of 1
- start: b96f47dc825f4135d02a48bd26200181c5bf27c7
- phase: LANDING
- terminal: no
- window: 2026-12-21T23:38:40Z to 2026-12-22T07:02:42Z
- window opened by: git
- window closed by: last-activity
- duration: 26642s · DERIVED from the window
- own commits: 0
- last own commit: -
- merged: -
- units served: 2
- sources present: 7 of 7
- owner turns: launch 1 · pre-run 0 · in-window 0 · post-close 0
- usage main: requests 401 · in 802 · out 222659 · cache-read 102340316 · cache-write 863222
- usage agent: requests 306 · in 622 · out 302119 · cache-read 31219023 · cache-write 1035892
- usage workflow: requests 87 · in 176 · out 75038 · cache-read 3156745 · cache-write 588260
- attributed calls: 653 of 814
- values withheld: 0
- commitment: sha256 c79c12b79d797a4f2b6d303305f2259a5ca12a312d126c7ebc0f7d0165e604b6 · lines 420

## Timeline

- events: 8 · shown 8 · elided 0
- withheld rows: verb 194 · push 14 · push-refused 0 · gate 4 · compact 3 · limit 0 · idle 0 · workflow 1

| UTC | source | event | value | phase | rc | more |
|---|---|---|---|---|---|---|
| 2026-12-21T23:38:40Z | run-state | phase | f2236caf4556 | RUNNING | - | - |
| 2026-12-22T00:12:07Z | run-state | phase | 1c84be33f7c8 | SPECCING | - | - |
| 2026-12-22T00:14:09Z | run-state | dispatch | TOOL-dOwnedPocket-1 | - | - | - |
| 2026-12-22T00:14:25Z | run-state | brief | TOOL-dOwnedPocket-1 | - | - | - |
| 2026-12-22T01:09:17Z | run-state | dispatch | TOOL-dOwnedPocket-2 | - | - | - |
| 2026-12-22T01:09:18Z | run-state | brief | TOOL-dOwnedPocket-2 | - | - | - |
| 2026-12-22T01:42:17Z | run-state | phase | 06954ee8f03e | VERIFYING | - | - |
| 2026-12-22T07:02:42Z | run-state | phase | 06954ee8f03e | LANDING | - | - |

## Units

- units: 2 · shown 2 · aggregated no
- acts: 0 · shown 0

| order | unit | status | commits | dispatched | briefed | built |
|---|---|---|---|---|---|---|
| 1 | TOOL-dOwnedPocket-1 | CLOSED | 0 | 1 | 1 | - |
| 2 | TOOL-dOwnedPocket-2 | CLOSED | 0 | 1 | 1 | - |

## Decisions

- entries: 0 · shown 0 · aggregated no
- trailer near-misses: 0
- decision-log rows the owner's: 0
- spec marks: owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 0
- excluded rows: proposal 0 · rescope 1 · dispatch 2 · review 1 · brief 2 · hold 0 · resume 0 · refusal 0 · fix-pass 0 · fix-of 0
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
| 11 | spec-mark | 0 |
| 12 | decision-log | 0 |
| 13 | ledger | 0 |

| # | UTC | verdict | blockers | exit |
|---|---|---|---|---|
| 1 | 2026-12-22T00:49:41Z | CLEAN WITH FIXES | 0 | CONVERGED |

## Conformance

- items: 5 · shown 5 · aggregated no

| # | item | unit | state |
|---|---|---|---|
| 1 | brief-before-build | - | UNJUDGEABLE |
| 2 | phases-walked | - | UNMET |
| 3 | green-at-close | - | UNMET |
| 4 | keepalive-reaped | - | MET |
| 5 | review-exited | - | MET |

## Anomalies

- anomalies: 14 · shown 14 · aggregated no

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
| 10 | destructive-git | - |
| 11 | destructive-git | - |
| 12 | destructive-git | - |
| 13 | multi-run-session | - |
| 14 | multi-run-session | - |

## Coverage

- journal starts: 1 joined of 1 record-creating
- unjoined starts: 0
- sessions: 1 named · 1 extracted
- idle gaps: judged yes · near an owner turn 0
- anomaly kinds: judged 12 of 12

| # | source | state | lines | bad |
|---|---|---|---|---|
| 1 | run-state | present | - | - |
| 2 | driver | present | 388 | 0 |
| 3 | gates | present | 4 | 0 |
| 4 | pushes | present | 14 | 0 |
| 5 | git | present | - | - |
| 6 | transcripts | present | - | - |
| 7 | build-folder | present | - | - |

## Data

```json
{"schema":1,"sections":{
"Summary":{"facts":{"run-state":"memory/builds/dOwnedPocket/RUN.md","run":"1 of 1","start":"b96f47dc825f4135d02a48bd26200181c5bf27c7","phase":"LANDING","terminal":"no","window":"2026-12-21T23:38:40Z to 2026-12-22T07:02:42Z","window opened by":"git","window closed by":"last-activity","duration":"26642s · DERIVED from the window","own commits":"0","last own commit":"-","merged":"-","units served":"2","sources present":"7 of 7","owner turns":"launch 1 · pre-run 0 · in-window 0 · post-close 0","usage main":"requests 401 · in 802 · out 222659 · cache-read 102340316 · cache-write 863222","usage agent":"requests 306 · in 622 · out 302119 · cache-read 31219023 · cache-write 1035892","usage workflow":"requests 87 · in 176 · out 75038 · cache-read 3156745 · cache-write 588260","attributed calls":"653 of 814","values withheld":"0","commitment":"sha256 c79c12b79d797a4f2b6d303305f2259a5ca12a312d126c7ebc0f7d0165e604b6 · lines 420"},"tables":[]},
"Timeline":{"facts":{"events":"8 · shown 8 · elided 0","withheld rows":"verb 194 · push 14 · push-refused 0 · gate 4 · compact 3 · limit 0 · idle 0 · workflow 1"},"tables":[{"name":"events","header":["UTC","source","event","value","phase","rc","more"],"rows":[
["2026-12-21T23:38:40Z","run-state","phase","f2236caf4556","RUNNING","-","-"],
["2026-12-22T00:12:07Z","run-state","phase","1c84be33f7c8","SPECCING","-","-"],
["2026-12-22T00:14:09Z","run-state","dispatch","TOOL-dOwnedPocket-1","-","-","-"],
["2026-12-22T00:14:25Z","run-state","brief","TOOL-dOwnedPocket-1","-","-","-"],
["2026-12-22T01:09:17Z","run-state","dispatch","TOOL-dOwnedPocket-2","-","-","-"],
["2026-12-22T01:09:18Z","run-state","brief","TOOL-dOwnedPocket-2","-","-","-"],
["2026-12-22T01:42:17Z","run-state","phase","06954ee8f03e","VERIFYING","-","-"],
["2026-12-22T07:02:42Z","run-state","phase","06954ee8f03e","LANDING","-","-"]]}]},
"Units":{"facts":{"units":"2 · shown 2 · aggregated no","acts":"0 · shown 0"},"tables":[{"name":"units","header":["order","unit","status","commits","dispatched","briefed","built"],"rows":[
["1","TOOL-dOwnedPocket-1","CLOSED","0","1","1","-"],
["2","TOOL-dOwnedPocket-2","CLOSED","0","1","1","-"]]}]},
"Decisions":{"facts":{"entries":"0 · shown 0 · aggregated no","trailer near-misses":"0","decision-log rows the owner's":"0","spec marks":"owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 0","excluded rows":"proposal 0 · rescope 1 · dispatch 2 · review 1 · brief 2 · hold 0 · resume 0 · refusal 0 · fix-pass 0 · fix-of 0","review rounds":"1 · shown 1 · aggregated no"},"tables":[{"name":"by-source","header":["#","source","entries"],"rows":[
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
["1","2026-12-22T00:49:41Z","CLEAN WITH FIXES","0","CONVERGED"]]}]},
"Conformance":{"facts":{"items":"5 · shown 5 · aggregated no"},"tables":[{"name":"items","header":["#","item","unit","state"],"rows":[
["1","brief-before-build","-","UNJUDGEABLE"],
["2","phases-walked","-","UNMET"],
["3","green-at-close","-","UNMET"],
["4","keepalive-reaped","-","MET"],
["5","review-exited","-","MET"]]}]},
"Anomalies":{"facts":{"anomalies":"14 · shown 14 · aggregated no"},"tables":[{"name":"anomalies","header":["#","kind","subclass"],"rows":[
["1","no-progress","-"],
["2","out-of-band-edit","-"],
["3","out-of-band-edit","-"],
["4","out-of-band-edit","-"],
["5","out-of-band-edit","-"],
["6","refusal-loop","-"],
["7","killed-verb","-"],
["8","destructive-git","-"],
["9","destructive-git","-"],
["10","destructive-git","-"],
["11","destructive-git","-"],
["12","destructive-git","-"],
["13","multi-run-session","-"],
["14","multi-run-session","-"]]}]},
"Coverage":{"facts":{"journal starts":"1 joined of 1 record-creating","unjoined starts":"0","sessions":"1 named · 1 extracted","idle gaps":"judged yes · near an owner turn 0","anomaly kinds":"judged 12 of 12"},"tables":[{"name":"sources","header":["#","source","state","lines","bad"],"rows":[
["1","run-state","present","-","-"],
["2","driver","present","388","0"],
["3","gates","present","4","0"],
["4","pushes","present","14","0"],
["5","git","present","-","-"],
["6","transcripts","present","-","-"],
["7","build-folder","present","-","-"]]}]}}}
```
