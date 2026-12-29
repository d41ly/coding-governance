# Run record

**Serves:** log TOOL-aParaphrasedWitness-1
**Caused-by:** TOOL-aParaphrasedWitness-1

Rendered from the run model by the runlog kit's `record` command. Every value below is drawn from a closed schema, so no line carries free text. Re-render it rather than edit it.

## Summary

- run-state: memory/builds/aParaphrasedWitness/RUN.md
- run: 1 of 1
- start: 123eaad473481c1b7ddf6300e28173a2e27cca2f
- phase: LANDING
- terminal: no
- window: 2026-12-29T14:39:29Z to 2026-12-29T19:57:13Z
- window opened by: git
- window closed by: last-activity
- duration: 19064s · DERIVED from the window
- own commits: 0
- last own commit: -
- merged: -
- units served: 1
- sources present: 7 of 7
- owner turns: launch 1 · pre-run 7 · in-window 0 · post-close 0
- usage main: requests 154 · in 390 · out 117769 · cache-read 87827876 · cache-write 393505
- usage agent: requests 73 · in 148 · out 107862 · cache-read 4435049 · cache-write 945244
- usage workflow: requests 305 · in 614 · out 529272 · cache-read 26401008 · cache-write 4062825
- attributed calls: 242 of 781
- values withheld: 0
- commitment: sha256 295a43f286e84bcc5e252c4512d22559ecffd15fa0d6cfbf867d3c26a036e2db · lines 220

## Timeline

- events: 13 · shown 13 · elided 0
- withheld rows: verb 96 · push 13 · push-refused 0 · gate 2 · compact 0 · limit 0 · idle 0 · workflow 8

| UTC | source | event | value | phase | rc | more |
|---|---|---|---|---|---|---|
| 2026-12-29T14:39:29Z | run-state | phase | ffd7631fd53b | RUNNING | - | - |
| 2026-12-29T14:53:19Z | run-state | phase | 123eaad47348 | SPECCING | - | - |
| 2026-12-29T15:14:12Z | run-state | dispatch | TOOL-aParaphrasedWitness-1 | - | - | - |
| 2026-12-29T15:14:33Z | run-state | brief | TOOL-aParaphrasedWitness-1 | - | - | - |
| 2026-12-29T15:15:25Z | run-state | phase | 6d7cd47c8fcd | BUILDING | - | - |
| 2026-12-29T16:04:15Z | run-state | dispatch | TOOL-aParaphrasedWitness-1 | - | - | - |
| 2026-12-29T16:04:18Z | run-state | brief | TOOL-aParaphrasedWitness-1 | - | - | - |
| 2026-12-29T16:53:01Z | run-state | dispatch | TOOL-aParaphrasedWitness-1 | - | - | - |
| 2026-12-29T16:53:04Z | run-state | brief | TOOL-aParaphrasedWitness-1 | - | - | - |
| 2026-12-29T17:32:47Z | run-state | dispatch | TOOL-aParaphrasedWitness-1 | - | - | - |
| 2026-12-29T17:32:50Z | run-state | brief | TOOL-aParaphrasedWitness-1 | - | - | - |
| 2026-12-29T18:25:08Z | run-state | phase | 8f346409fe2b | VERIFYING | - | - |
| 2026-12-29T19:57:13Z | run-state | phase | 8f346409fe2b | LANDING | - | - |

## Units

- units: 1 · shown 1 · aggregated no
- acts: 0 · shown 0

| order | unit | status | commits | dispatched | briefed | built |
|---|---|---|---|---|---|---|
| 1 | TOOL-aParaphrasedWitness-1 | CLOSED | 0 | 4 | 4 | - |

## Decisions

- entries: 0 · shown 0 · aggregated no
- trailer near-misses: 0
- decision-log rows the owner's: 0
- spec marks: owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 0
- excluded rows: proposal 0 · rescope 0 · dispatch 4 · review 2 · brief 4 · hold 0 · resume 0 · refusal 0 · fix-pass 1 · fix-of 0
- review rounds: 2 · shown 2 · aggregated no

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
| 1 | 2026-12-29T16:38:02Z | CLEAN WITH FIXES | 0 | - |
| 2 | 2026-12-29T17:58:07Z | CLEAN WITH FIXES | 0 | CONVERGED |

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

- anomalies: 13 · shown 13 · aggregated no

| # | kind | subclass |
|---|---|---|
| 1 | no-progress | - |
| 2 | out-of-band-edit | - |
| 3 | destructive-git | - |
| 4 | destructive-git | - |
| 5 | destructive-git | - |
| 6 | destructive-git | - |
| 7 | destructive-git | - |
| 8 | destructive-git | - |
| 9 | multi-run-session | - |
| 10 | multi-run-session | - |
| 11 | multi-run-session | - |
| 12 | multi-run-session | - |
| 13 | multi-run-session | - |

## Coverage

- journal starts: 1 joined of 1 record-creating
- unjoined starts: 0
- sessions: 1 named · 1 extracted
- idle gaps: judged yes · near an owner turn 0
- anomaly kinds: judged 12 of 12

| # | source | state | lines | bad |
|---|---|---|---|---|
| 1 | run-state | present | - | - |
| 2 | driver | present | 192 | 1 |
| 3 | gates | present | 2 | 0 |
| 4 | pushes | present | 13 | 0 |
| 5 | git | present | - | - |
| 6 | transcripts | present | - | - |
| 7 | build-folder | present | - | - |

## Data

```json
{"schema":1,"sections":{
"Summary":{"facts":{"run-state":"memory/builds/aParaphrasedWitness/RUN.md","run":"1 of 1","start":"123eaad473481c1b7ddf6300e28173a2e27cca2f","phase":"LANDING","terminal":"no","window":"2026-12-29T14:39:29Z to 2026-12-29T19:57:13Z","window opened by":"git","window closed by":"last-activity","duration":"19064s · DERIVED from the window","own commits":"0","last own commit":"-","merged":"-","units served":"1","sources present":"7 of 7","owner turns":"launch 1 · pre-run 7 · in-window 0 · post-close 0","usage main":"requests 154 · in 390 · out 117769 · cache-read 87827876 · cache-write 393505","usage agent":"requests 73 · in 148 · out 107862 · cache-read 4435049 · cache-write 945244","usage workflow":"requests 305 · in 614 · out 529272 · cache-read 26401008 · cache-write 4062825","attributed calls":"242 of 781","values withheld":"0","commitment":"sha256 295a43f286e84bcc5e252c4512d22559ecffd15fa0d6cfbf867d3c26a036e2db · lines 220"},"tables":[]},
"Timeline":{"facts":{"events":"13 · shown 13 · elided 0","withheld rows":"verb 96 · push 13 · push-refused 0 · gate 2 · compact 0 · limit 0 · idle 0 · workflow 8"},"tables":[{"name":"events","header":["UTC","source","event","value","phase","rc","more"],"rows":[
["2026-12-29T14:39:29Z","run-state","phase","ffd7631fd53b","RUNNING","-","-"],
["2026-12-29T14:53:19Z","run-state","phase","123eaad47348","SPECCING","-","-"],
["2026-12-29T15:14:12Z","run-state","dispatch","TOOL-aParaphrasedWitness-1","-","-","-"],
["2026-12-29T15:14:33Z","run-state","brief","TOOL-aParaphrasedWitness-1","-","-","-"],
["2026-12-29T15:15:25Z","run-state","phase","6d7cd47c8fcd","BUILDING","-","-"],
["2026-12-29T16:04:15Z","run-state","dispatch","TOOL-aParaphrasedWitness-1","-","-","-"],
["2026-12-29T16:04:18Z","run-state","brief","TOOL-aParaphrasedWitness-1","-","-","-"],
["2026-12-29T16:53:01Z","run-state","dispatch","TOOL-aParaphrasedWitness-1","-","-","-"],
["2026-12-29T16:53:04Z","run-state","brief","TOOL-aParaphrasedWitness-1","-","-","-"],
["2026-12-29T17:32:47Z","run-state","dispatch","TOOL-aParaphrasedWitness-1","-","-","-"],
["2026-12-29T17:32:50Z","run-state","brief","TOOL-aParaphrasedWitness-1","-","-","-"],
["2026-12-29T18:25:08Z","run-state","phase","8f346409fe2b","VERIFYING","-","-"],
["2026-12-29T19:57:13Z","run-state","phase","8f346409fe2b","LANDING","-","-"]]}]},
"Units":{"facts":{"units":"1 · shown 1 · aggregated no","acts":"0 · shown 0"},"tables":[{"name":"units","header":["order","unit","status","commits","dispatched","briefed","built"],"rows":[
["1","TOOL-aParaphrasedWitness-1","CLOSED","0","4","4","-"]]}]},
"Decisions":{"facts":{"entries":"0 · shown 0 · aggregated no","trailer near-misses":"0","decision-log rows the owner's":"0","spec marks":"owner-before 0 · owner-inside 0 · agent-before 0 · agent-inside 0","excluded rows":"proposal 0 · rescope 0 · dispatch 4 · review 2 · brief 4 · hold 0 · resume 0 · refusal 0 · fix-pass 1 · fix-of 0","review rounds":"2 · shown 2 · aggregated no"},"tables":[{"name":"by-source","header":["#","source","entries"],"rows":[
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
["1","2026-12-29T16:38:02Z","CLEAN WITH FIXES","0","-"],
["2","2026-12-29T17:58:07Z","CLEAN WITH FIXES","0","CONVERGED"]]}]},
"Conformance":{"facts":{"items":"5 · shown 5 · aggregated no"},"tables":[{"name":"items","header":["#","item","unit","state"],"rows":[
["1","brief-before-build","-","UNJUDGEABLE"],
["2","phases-walked","-","MET"],
["3","green-at-close","-","MET"],
["4","keepalive-reaped","-","MET"],
["5","review-exited","-","MET"]]}]},
"Anomalies":{"facts":{"anomalies":"13 · shown 13 · aggregated no"},"tables":[{"name":"anomalies","header":["#","kind","subclass"],"rows":[
["1","no-progress","-"],
["2","out-of-band-edit","-"],
["3","destructive-git","-"],
["4","destructive-git","-"],
["5","destructive-git","-"],
["6","destructive-git","-"],
["7","destructive-git","-"],
["8","destructive-git","-"],
["9","multi-run-session","-"],
["10","multi-run-session","-"],
["11","multi-run-session","-"],
["12","multi-run-session","-"],
["13","multi-run-session","-"]]}]},
"Coverage":{"facts":{"journal starts":"1 joined of 1 record-creating","unjoined starts":"0","sessions":"1 named · 1 extracted","idle gaps":"judged yes · near an owner turn 0","anomaly kinds":"judged 12 of 12"},"tables":[{"name":"sources","header":["#","source","state","lines","bad"],"rows":[
["1","run-state","present","-","-"],
["2","driver","present","192","1"],
["3","gates","present","2","0"],
["4","pushes","present","13","0"],
["5","git","present","-","-"],
["6","transcripts","present","-","-"],
["7","build-folder","present","-","-"]]}]}}}
```
