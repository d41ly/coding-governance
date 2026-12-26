# PLAY-aStandingOrder-1 — why gov builds wait for the owner, the designs that would stop it tested on the same recorded stops, and the plan for the follow-up build

**Status:** CLOSED · rev-3 · 2026-12-26 · node a · Tier-2 · base 04fefcde · streams playbook · records-only

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-26-build-PLAY-aStandingOrder-1-1-acceptance-ledger.md](../build/2026-12-26-build-PLAY-aStandingOrder-1-1-acceptance-ledger.md) | log | PLAY-aStandingOrder-5 |
| [2026-12-26-build-PLAY-aStandingOrder-1-1-designs.md](../build/2026-12-26-build-PLAY-aStandingOrder-1-1-designs.md) | research | — |
| [2026-12-26-build-PLAY-aStandingOrder-1-10-landing-load.py](../build/2026-12-26-build-PLAY-aStandingOrder-1-10-landing-load.py) | log | PLAY-aStandingOrder-5 |
| [2026-12-26-build-PLAY-aStandingOrder-1-11-landing-load-output.txt](../build/2026-12-26-build-PLAY-aStandingOrder-1-11-landing-load-output.txt) | log | PLAY-aStandingOrder-5 |
| [2026-12-26-build-PLAY-aStandingOrder-1-12-owner-turns.py](../build/2026-12-26-build-PLAY-aStandingOrder-1-12-owner-turns.py) | log | PLAY-aStandingOrder-5 |
| [2026-12-26-build-PLAY-aStandingOrder-1-13-counts.sh](../build/2026-12-26-build-PLAY-aStandingOrder-1-13-counts.sh) | log | PLAY-aStandingOrder-5 |
| [2026-12-26-build-PLAY-aStandingOrder-1-14-counts-output.txt](../build/2026-12-26-build-PLAY-aStandingOrder-1-14-counts-output.txt) | log | PLAY-aStandingOrder-5 |
| [2026-12-26-build-PLAY-aStandingOrder-1-15-login-call.txt](../build/2026-12-26-build-PLAY-aStandingOrder-1-15-login-call.txt) | log | PLAY-aStandingOrder-5 |
| [2026-12-26-build-PLAY-aStandingOrder-1-16-door-probe-busy-output.txt](../build/2026-12-26-build-PLAY-aStandingOrder-1-16-door-probe-busy-output.txt) | log | PLAY-aStandingOrder-5 |
| [2026-12-26-build-PLAY-aStandingOrder-1-2-owner-turns.tsv](../build/2026-12-26-build-PLAY-aStandingOrder-1-2-owner-turns.tsv) | log | PLAY-aStandingOrder-5 |
| [2026-12-26-build-PLAY-aStandingOrder-1-3-score.py](../build/2026-12-26-build-PLAY-aStandingOrder-1-3-score.py) | log | PLAY-aStandingOrder-5 |
| [2026-12-26-build-PLAY-aStandingOrder-1-4-door-probe.sh](../build/2026-12-26-build-PLAY-aStandingOrder-1-4-door-probe.sh) | log | PLAY-aStandingOrder-5 |
| [2026-12-26-build-PLAY-aStandingOrder-1-5-driver-probe.py](../build/2026-12-26-build-PLAY-aStandingOrder-1-5-driver-probe.py) | log | PLAY-aStandingOrder-5 |
| [2026-12-26-build-PLAY-aStandingOrder-1-6-report.md](../build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md) | research | — |
| [2026-12-26-build-PLAY-aStandingOrder-1-7-score-output.txt](../build/2026-12-26-build-PLAY-aStandingOrder-1-7-score-output.txt) | log | PLAY-aStandingOrder-5 |
| [2026-12-26-build-PLAY-aStandingOrder-1-8-door-probe-output.txt](../build/2026-12-26-build-PLAY-aStandingOrder-1-8-door-probe-output.txt) | log | PLAY-aStandingOrder-5 |
| [2026-12-26-build-PLAY-aStandingOrder-1-9-driver-probe-output.txt](../build/2026-12-26-build-PLAY-aStandingOrder-1-9-driver-probe-output.txt) | log | PLAY-aStandingOrder-5 |
| [2026-12-26-build-PLAY-aStandingOrder-1-agent-ledger.md](../build/2026-12-26-build-PLAY-aStandingOrder-1-agent-ledger.md) | log | PLAY-aStandingOrder-5 |
| [2026-12-26-build-PLAY-aStandingOrder-1-flake-1.md](../build/2026-12-26-build-PLAY-aStandingOrder-1-flake-1.md) | flake | — |
| [2026-12-26-build-PLAY-aStandingOrder-1-flake-2.md](../build/2026-12-26-build-PLAY-aStandingOrder-1-flake-2.md) | flake | — |
| [2026-12-26-build-PLAY-aStandingOrder-1-leg-tail-1.md](../build/2026-12-26-build-PLAY-aStandingOrder-1-leg-tail-1.md) | leg-tail | — |
| [2026-12-26-build-PLAY-aStandingOrder-1-leg-tail-2.md](../build/2026-12-26-build-PLAY-aStandingOrder-1-leg-tail-2.md) | leg-tail | — |
| [2026-12-26-build-PLAY-aStandingOrder-1-leg-tail-3.md](../build/2026-12-26-build-PLAY-aStandingOrder-1-leg-tail-3.md) | leg-tail | — |
| [2026-12-26-build-PLAY-aStandingOrder-1-leg-tail-4.md](../build/2026-12-26-build-PLAY-aStandingOrder-1-leg-tail-4.md) | leg-tail | — |
| [2026-12-26-build-PLAY-aStandingOrder-1-leg-tail-5.md](../build/2026-12-26-build-PLAY-aStandingOrder-1-leg-tail-5.md) | leg-tail | — |
| [2026-12-26-build-PLAY-aStandingOrder-1-leg-tail-6.md](../build/2026-12-26-build-PLAY-aStandingOrder-1-leg-tail-6.md) | leg-tail | — |
| [2026-12-26-build-PLAY-aStandingOrder-1-leg-tail-7.md](../build/2026-12-26-build-PLAY-aStandingOrder-1-leg-tail-7.md) | leg-tail | — |
| [2026-12-26-build-PLAY-aStandingOrder-1-role-metrics.tsv](../build/2026-12-26-build-PLAY-aStandingOrder-1-role-metrics.tsv) | log | PLAY-aStandingOrder-5 |
| [2026-12-26-build-PLAY-aStandingOrder-1-runlog-1305c508.md](../build/2026-12-26-build-PLAY-aStandingOrder-1-runlog-1305c508.md) | log | PLAY-aStandingOrder-5 |
| [2026-12-26-build-PLAY-aStandingOrder-1-widen-1.md](../build/2026-12-26-build-PLAY-aStandingOrder-1-widen-1.md) | widen | — |
| [2026-12-26-prompt-PLAY-aStandingOrder-1-1-prompt-writer.md](../prompts/2026-12-26-prompt-PLAY-aStandingOrder-1-1-prompt-writer.md) | log | — |
| [2026-12-26-prompt-PLAY-aStandingOrder-1-2-orienter.md](../prompts/2026-12-26-prompt-PLAY-aStandingOrder-1-2-orienter.md) | log | — |
| [2026-12-26-prompt-PLAY-aStandingOrder-1-3-prompt-writer.md](../prompts/2026-12-26-prompt-PLAY-aStandingOrder-1-3-prompt-writer.md) | log | — |
| [2026-12-26-prompt-PLAY-aStandingOrder-1-4-spec-writer.md](../prompts/2026-12-26-prompt-PLAY-aStandingOrder-1-4-spec-writer.md) | log | — |
| [2026-12-26-prompt-PLAY-aStandingOrder-1-brief.md](../prompts/2026-12-26-prompt-PLAY-aStandingOrder-1-brief.md) | research | — |
| [2026-12-26-review-PLAY-aStandingOrder-1-diff-review-round1.md](../reviews/2026-12-26-review-PLAY-aStandingOrder-1-diff-review-round1.md) | diff-review | — |
| [2026-12-26-review-PLAY-aStandingOrder-1-diff-review-round2.md](../reviews/2026-12-26-review-PLAY-aStandingOrder-1-diff-review-round2.md) | diff-review | — |
| [2026-12-26-review-PLAY-aStandingOrder-1-diff-review-round3.md](../reviews/2026-12-26-review-PLAY-aStandingOrder-1-diff-review-round3.md) | diff-review | PLAY-aStandingOrder-5 |

<!-- /gen:spec-records -->

## 1. Goal

Say which mechanism each recorded owner turn came from, and whether an unbuilt part of dClosedLoop is the
cause. Then choose one design from several tested on the same stops, and write the plan of the follow-up
build. This unit writes records and builds no fix.

## 2. Scope (IN)

The deliverables are the files `<n>` of `memory/builds/aStandingOrder/build/`, each named
`2026-12-26-build-PLAY-aStandingOrder-1-<n>-<what>`. Section 4 lists them.

- **S1** — The owner's turns: one row per turn of node a from 15 December 2026 in a gov build session,
  classed by what the session was waiting for (file 2). The extractor that found the turns and measured
  the waits is kept beside it (file 12). Observed by AC1.
- **S2** — The dClosedLoop map: one row per unit that carries unattended-by-default, with its status and
  whether it runs on node a (file 6, section 3). Observed by AC2.
- **S3** — The designs, each with its mechanism and its losing condition (file 1), scored over the turns of
  S1 (files 3 and 7) and probed where a score cannot decide a losing condition (files 4, 5, 8 and 9).
  Observed by AC3.
- **S4** — The plan of the follow-up build, from the design that wins (file 6). Observed by AC4.
- **S5** — No write outside this build's folder and the generated indexes. Observed by AC5.
- **S6** — Each figure of the report names the file or the command that produced it. NOT OBSERVED: no
  command tells a sourced figure from an unsourced one, so a reader checks it.

## 3. Non-goals (OUT)

- Any fix. No kit, hook, gate leg, Skill, charter line, policy key, scheduled task or login changes.
- Any change to the status, scope or spec of a dClosedLoop chain build.
- Opening the follow-up build, or writing its specs. The owner chooses the design first.
- Reading node d's transcripts. Node d's builds are read from their committed records alone.

### Edges

- **hands-off** external — the follow-up build, opened from the plan by the owner's choice of design

## 4. Design

### Data model

| File | Holds | State when this spec was written |
|---|---|---|
| 1 `designs.md` | the designs, their measures and their losing conditions | committed at `01c06ed7ca` |
| 2 `owner-turns.tsv` | time, session, opened as run or attended, minutes waited, class, the owner's words, and `last-message-asked-for`, what the session's last message asked | committed at `01c06ed7ca`, the last column added at rev-2 |
| 3 `score.py`, 7 its output | per design, the turns and idle hours its mechanism answers | written |
| 4 `door-probe.sh`, 8 its output | five past builds, preflighted by that day's driver as opened and through the door; the two guards asked with and without a run record | written; file 8 was printed by the earlier form of file 4, which asked with no background task |
| 5 `driver-probe.py`, 9 its output | each lock between `run.py` and one act | written |
| 6 `report.md` | the diagnosis, the map, the trial, the choice and the plan | draft |
| 10 `landing-load.py`, 11 its output | how long whole gate runs take here and how often they pass | written |
| 12 `owner-turns.py` | the extractor of file 2 | to add |
| 13 `counts.sh`, 14 its output | the report's figures that no other file prints, read at the revision its required argument names | added at rev-2 |
| 15 `login-call.txt` | two observations made by hand: a live call that met an expired login, and a dry run of the tick stopped with nothing printed | added at rev-2 |
| 16 `door-probe-busy-output.txt` | file 4 rerun on aSharedAnswer alone, the turn end asked again with a background task in the payload | added at rev-2, listed at rev-3 |

### File 12

It reads the transcripts of node a's gov sessions and lists each turn the owner typed or answered in a
dialog, with the minutes since the session's last output. It leaves out a session's first message, the
app's notices and this session's own turns. Given file 2, it joins the two on time and session and
prints how many rows of file 2 it found, how many of those are off by more than a minute, how many have no
class, and how many turns inside the window of file 2 that file lacks, by project folder. It prints none of the owner's words.

A trial of that join found all 152 rows (PINNED 2026-12-26), each with the same wait. It listed
14 further turns inside the window of file 2 (PINNED 2026-12-26), all from sessions of the main checkout. The report says why those
are left out.

### What the class and the score are worth

The class is one reader's judgement, made by hand. A turn is classed by what the session's last message
asked for, and the last column of file 2 keeps that ask. File 3 holds the whole model in one table,
`ANSWERS`. Each entry pairs a class with the mechanism of the design that answers it, and the script exits
1 on an entry with none. Design D holds no entry, because its two units open no run.

A stop that awaited the owner's word while a check stood red is a class of its own, `landing-and-red`. A
design that supplies the word answers half of such a stop, so those turns are printed apart, as "in part".

Each verdict cites the losing condition and its evidence, never the score alone. Hours include nights.
They rank and are no saving.

### The map's rows

The population is each chain unit whose title or goal states the default, the mechanism that applies it,
or the retirement of the attended route. These at least:

- `PLAY-dOrderedCharter-23`, the sentence in the charter
- `KICK-dKeptSession-17` and `TOOL-dWellOiledMachine-3`, the attendance policy and the owner's request to attend
- `TOOL-dWellOiledMachine-25` and `TOOL-dWellOiledMachine-28`, the supervisor and the kit it takes over
- `PLAY-dConvergedCharter-12` and `PLAY-dConvergedCharter-17`, the two Skills retired
- `PLAY-dConvergedCharter-16` and `TOOL-dRankedPlan-8`, whose deferred specs edit
  `skills/session-kickoff/SKILL.md`, the front door that hands a build to the attended route

A row names the unit's id, never its build alone, and copies the status its spec header reads. "Runs on
node a" is a separate column, because a CLOSED unit can be inert here.

### Files touched (estimate)

`memory/builds/aStandingOrder/` · `memory/LIVE.md` · `memory/ledger/2026-12.md` · `memory/backlog/PLAY.md`

### Alternatives rejected

- **Score the designs on imagined stops.** Every design would fit the cases its author thought of.
- **Try a design by building it.** The owner asked for no fix, so a probe runs in a scratch clone.

## 5. Production-readiness checklist

- security: the instruments read local transcripts and scratch clones and send nothing out. File 12 prints
  no owner words. The door probe's clone has a scratch folder as its only remote.
- perf / scale: N/A — one reader, run by hand. The door probe takes about a minute for each preflight.
- error / empty / loading states: an extractor that finds no transcript exits non-zero, so an empty read is
  never taken for a match.
- observability: each instrument's output is kept beside it, and the report cites both by number.
- risks: the hand classing may be wrong in one class. File 3 prints the designs again with half of the
  attended landing stops struck out, then with half of the attended next-step ones. Section 4 of the report
  says whether their order holds, and cites that output.
- testing: no suite. Each instrument is run and its output compared, as section 6 says.
- migration: N/A — no data and no format changes.
- user docs: N/A — nothing user-facing changes, so no page under `help/` moves.

## 6. Acceptance criteria

`B` stands for `memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1`.

- **AC1** — When `python B-12-owner-turns.py B-2-owner-turns.tsv` runs on node a, every row of file 2 is found
  in the transcripts with no wait off by more than a minute, each row carries a class, and every turn left out is
  counted by project folder with its reason in the report.
  Red when: a row of file 2 matches no transcript turn, a class cell is empty, a stop has no last-message
  ask, or a build session's turn is missing from file 2.
  - fixture: node a's transcripts, which the app deletes with age. A run on another node reads nothing.
  - figure: DERIVED, by the run. Turns after the last row of file 2 are outside the window.
- **AC2** — When section 3 of `B-6-report.md` is read, each unit of section 4 "The map's rows" has a row whose
  status equals the token that `grep -m1 '^\*\*Status:\*\*' <its spec>` prints, and whose node column names
  what was looked at, such as `schtasks /query /tn gov-resume-tick`.
  Red when: a unit is missing, a build stands in place of its unit, or a status differs from the spec header.
- **AC3** — When `python B-3-score.py` runs, it prints what `B-7-score-output.txt` holds, at least four designs
  over the same stops. `git diff --exit-code 01c06ed7ca -- B-1-designs.md` prints nothing, so no losing
  condition moved after that commit. The report gives each design of file 1 a verdict against its losing
  condition, with the file that shows it.
  Red when: the output differs, file 1 has changed, or a design has no verdict.
- **AC4** — When the plan in `B-6-report.md` is read, each unit has a place in the order, the files it changes
  and the case seen red first. The plan lists the owner's acts and, under its own heading, what it does not
  fix. `git cat-file -e HEAD:<path>` exits 0 for each existing path it names.
  Red when: a unit lacks one of these, no text says what the plan leaves unfixed, or a named path does not
  resolve.
- **AC5** — When `git diff --stat 01c06ed7ca` and `git status --porcelain` run before main is merged into this
  branch, they name only paths under `memory/builds/aStandingOrder/` and three generated files:
  `memory/LIVE.md`, `memory/ledger/2026-12.md`, and `memory/backlog/PLAY.md`, the view of this build's
  `BACKLOG.md`.
  Red when: any other path is named.

## 7. Gates

`memory hygiene` · `record-kinds` · `writing practice (records and units)` · `spec tokens (a spec's own names resolve)` · `recall floor` · `recall floor arms`

No arm is added or moved. The two recall legs are named because their guard covers every path under
`memory/`. The merge bar runs once, at the push.

## 8. Open questions

none — the choice among the designs is this unit's result, and the owner's to accept or refuse.

## 9. Revision log

- rev-1 · 2026-12-26 · initial draft.
- rev-2 · 2026-12-26 · §4 · folded `2026-12-26-review-PLAY-aStandingOrder-1-diff-review-round1`: the class
  and the score restated, with design D unanswered and `landing-and-red` in part; files 13 to 16 added;
  two deferred units added to the map's rows.
- rev-3 · 2026-12-26 · §4 · §5 · AC1 · AC5 · folded items M8, M10 and L4 of
  `2026-12-26-review-PLAY-aStandingOrder-1-diff-review-round2`: file 16 and the last column of file 2 listed,
  file 8 marked as the earlier probe's; the risk line names the test file 3 prints; AC1 reds on a stop with no
  ask; `memory/backlog/PLAY.md` allowed; the rev-2 line corrected to name file 16.

## 10. Reuse audit

No existing seam fits the scoring. No scout record names this unit. The recall query below returned prior
findings and no instrument that classes owner turns by cause. The parts that were reused:

- `tools/runlog/extract.py` lists owner turns but keeps none of their words, and it counts app notices as
  owner turns (`TOOL-dFurnishedOrders-74`). So file 12 reads the transcripts itself.
- `tools/unattended/unattended.sh`, `tools/runtime/stop-guard.js` and `tools/runtime/gate-guard.js` are run as
  they stand by the door probe, and `tools/runtime/act.py` by the driver probe. Nothing is copied from them.
- `TOOL-aBriskPreflight-9` and the closed build dSettledFork are prior records of owner stops.

Recall terms used: owner-turn attended unattended-by-default mandate stop-guard gate-guard run-record preflight keepalive resume-tick supervisor landing owner-deadline park
