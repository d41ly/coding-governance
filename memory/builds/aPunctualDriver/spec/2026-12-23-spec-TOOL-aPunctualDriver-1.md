# TOOL-aPunctualDriver-1 — a wake renews its own due claim and ends the turn

**Status:** CLOSED · rev-2 · 2026-12-23 · node a · Tier-2 · base 2199c446a0 · streams tooling · order 1 · closes TOOL-aCountedHours-8

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-aPunctualDriver-1-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-aPunctualDriver-1-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-aPunctualDriver-1-agent-ledger.md](../build/2026-12-23-build-TOOL-aPunctualDriver-1-agent-ledger.md) | log | TOOL-aPunctualDriver-2 TOOL-aPunctualDriver-3 TOOL-aPunctualDriver-4 TOOL-aPunctualDriver-5 TOOL-aPunctualDriver-6 |
| [2026-12-23-build-TOOL-aPunctualDriver-1-deviation-1.md](../build/2026-12-23-build-TOOL-aPunctualDriver-1-deviation-1.md) | deviation | — |
| [2026-12-23-build-TOOL-aPunctualDriver-1-research-wake-and-main.md](../build/2026-12-23-build-TOOL-aPunctualDriver-1-research-wake-and-main.md) | research | TOOL-aPunctualDriver-3 |
| [2026-12-23-build-TOOL-aPunctualDriver-1-widen-1.md](../build/2026-12-23-build-TOOL-aPunctualDriver-1-widen-1.md) | widen | — |
| [2026-12-23-prompt-TOOL-aPunctualDriver-1-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-1-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aPunctualDriver-1-2-researcher.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-1-2-researcher.md) | log | — |
| [2026-12-23-prompt-TOOL-aPunctualDriver-1-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-1-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aPunctualDriver-1-4-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-1-4-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aPunctualDriver-1-5-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-1-5-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aPunctualDriver-1-6-builder.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-1-6-builder.md) | log | — |
| [2026-12-23-prompt-TOOL-aPunctualDriver-1-7-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-1-7-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aPunctualDriver-1-8-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-1-8-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aPunctualDriver-1-9-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-1-9-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aPunctualDriver-1-brief.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-1-brief.md) | research | TOOL-aPunctualDriver-2 TOOL-aPunctualDriver-3 TOOL-aPunctualDriver-4 TOOL-aPunctualDriver-5 TOOL-aPunctualDriver-6 |
| [2026-12-23-prompt-TOOL-aPunctualDriver-1-fold.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-1-fold.md) | research | TOOL-aPunctualDriver-2 TOOL-aPunctualDriver-3 TOOL-aPunctualDriver-4 TOOL-aPunctualDriver-5 |
| [2026-12-23-prompt-TOOL-aPunctualDriver-1-question.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-1-question.md) | research | TOOL-aPunctualDriver-3 |
| [2026-12-23-review-TOOL-aPunctualDriver-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-aPunctualDriver-1-diff-review-round1.md) | diff-review | TOOL-aPunctualDriver-2 TOOL-aPunctualDriver-3 TOOL-aPunctualDriver-4 TOOL-aPunctualDriver-5 TOOL-aPunctualDriver-6 |
| [2026-12-24-review-TOOL-aPunctualDriver-1-diff-review-round2.md](../reviews/2026-12-24-review-TOOL-aPunctualDriver-1-diff-review-round2.md) | diff-review | TOOL-aPunctualDriver-2 TOOL-aPunctualDriver-3 TOOL-aPunctualDriver-4 TOOL-aPunctualDriver-5 TOOL-aPunctualDriver-6 |

<!-- /gen:spec-records -->

## 1. Goal

A healthy run's claim falls due every few ticks. The tick then reads `FULL` and pays for a whole `--resume` and `--audit`,
only to write one ref. After this unit `--wake` renews that claim itself, and the turn ends.

## 2. Scope (IN)

- **S1** — Where a due claim is the only reason left, `print_wake` calls `write_claim_beat` as its last act. It reads
  `HEALTHY` only on the beat's own `renewed` line. Observed by AC1.
- **S2** — Any other reason is found first and printed, and then nothing is pushed. Observed by AC2.
- **S3** — A renewal that does not land, and another session's claim, both read `FULL · claim`. Observed by AC3.
- **S4** — The texts that describe the wake say that it renews the claim, and give the new order of reasons.
  Observed by AC4.

## 3. Non-goals (OUT)

- Any change to `write_claim_beat`, `check_claim_writable`, the claim's quarter-bound or the wake's printed line.
- A second claim writer, or a split of the beat that saves its second claim read.
- Emptying `prior-session`. A landed `--beat` leaves it as it is, and so does this one.
- A new refusal. The driver has one refusal site left under its ceiling, and unit 6 takes it. This unit adds none.
- The Skill and the protocol. Neither says that the wake writes nothing, so neither changes.

### Edges

none

## 4. Design

### Current code

| Fact | Where |
|---|---|
| The claim is asked before the orphans, the tree clocks and the tasks. A due claim sets the reason and skips the rest | `tools/unattended/unattended.sh#print_wake` |
| In `holder` mode the answer is 0 for a claim to write, 2 for one not due, and 1 for one another session holds | `tools/unattended/unattended.sh#check_claim_writable` |
| The beat writes only over no claim or the run's own, prints exactly one line, and exits 0 when it skips | `tools/unattended/unattended.sh#write_claim_beat` |
| The arm for the reason `claim` stages an absent claim over a remote that answers | `tools/unattended/unattended.test.sh#check_wake_full` |

### The change

`print_wake` reads the status of its `check_claim_writable` call in three ways:

| Status | Today | After |
|---|---|---|
| 2 | go on | go on |
| 0 | reason `claim` | note that a write is due, and go on |
| any other | reason `claim` | reason `claim` |

The orphan, clock, tree and task tests then run as they do today. After them, where no reason holds and a write is due, the
wake runs `write_claim_beat "$slug"` in a command substitution with its stderr discarded. A line that starts
`unattended: beat — <slug> · renewed ` leaves the reason empty. Any other output, an empty one included, sets the reason
`claim`. The exit status is not read, because a skip exits 0.

The substitution is a subshell. So the beat's exported door name and its claim globals do not reach the wake, and the wake
still prints one line. The cause of a skip is not printed there. The `--resume` that follows reads the claim again and
names it.

In `holder` mode status 0 also covers a claim of the same session under another keepalive, and a stale one. The beat
declines both, so they read `FULL · claim`, and the resume takes them as it does today.

The printed reason changes in one case. A due claim beside a stalled task read `claim`, and now reads `task stalled`.

### Files touched (estimate)

- `tools/unattended/unattended.sh` — `print_wake` and the comment above it
- `tools/unattended/unattended.test.sh`
- `tools/unattended/VERBS.template.md` and `memory/guides/UNATTENDED-VERBS.md` — the `--wake` row
- `tools/unattended/STOPS.template.md` and `memory/guides/UNATTENDED-STOPS.md` — section 7, which names the tick's `--beat`
- `help/idle-wake.md`
- `memory/project/shell-role.txt` — the driver's line count, with its widening record

### Alternatives rejected

The record `2026-12-23-build-TOOL-aPunctualDriver-1-research-wake-and-main` ran or read each one.

- Renew where the claim is asked today. The push would come before the stall is known.
- Call `write_claim` directly. The renewed record would lose the node lines, which the beat alone sets.
- Ignore a due claim. Nothing would renew it, and it would age to stale.

## 5. Production-readiness checklist

- security — The write passes the beat's own host, liveness and holder tests, and the ref door. No new grant.
- perf / scale — A tick with a due claim costs one beat, about 14 s (PINNED 2026-12-23, node a), in place of a full resume.
  Every other tick costs what it did.
- error / empty / loading states — A skip, a refused push and a beat that prints nothing all read `FULL · claim`.
- observability — The renewal is on the claim ref's history. The wake's line does not name it.
- risks — A run whose session is alive and does nothing keeps its claim. The tree and task tests run first for that reason.
- testing — Probes over scratch repositories, and arms in the driver's suite.
- migration — N/A: no stored shape changes.
- user docs — `help/idle-wake.md`.

## 6. Acceptance criteria

The probes run over a scratch repository under `%TEMP%` with a short path, a bare remote and `RUN_CLAIMS` on. The fixture
holds a live run and one registered task with a fresh heartbeat. Its claim is due: absent, or older than a quarter of a low
`RESUME_STALE_BOUND`. In the probes and in both arms of section 7 the fixture also binds its session through the binding
store, and runs as a user the fleet names. Without a binding the record door refuses the claim write, and a correct wake
reads `FULL · claim`.

- **AC1** — When `unattended.sh --wake <slug> --keepalive-id <id>` runs over the fixture, it prints one line, `HEALTHY`, and
  exits 0. `git ls-remote` on the bare remote shows that the claim ref moved. The run-state file's hash and
  `git status --porcelain` are as before. A second wake at once also reads `HEALTHY`, and the ref stays.
  Red when: a due claim still reads `FULL`, or the wake writes a claim that is not due.
- **AC2** — When the same `--wake` runs with the task's heartbeat past `TASK_STALL_BOUND`, it prints `FULL · task stalled`.
  With both tree clocks past `UNIT_STALL_BOUND` it prints `FULL · tree idle`. The claim ref does not move in either.
  Red when: the beat runs before the last test, or a stalled run reads `HEALTHY`.
- **AC3** — When `--wake` runs and the remote's `pre-receive` hook refuses the push, it prints `FULL · claim` and exits 0. It
  prints the same where another session holds the claim, and that ref does not move. With `RUN_CLAIMS` off it prints
  `HEALTHY` and pushes nothing.
  Red when: the wake reads the beat's exit status in place of its `renewed` line.
- **AC4** — When `grep -n "renew"` reads the comment above `print_wake`, the `--wake` row of both verbs guides, section 7 of
  both stops guides and `help/idle-wake.md`, each says that the wake renews a due claim. The verbs guide and the help page
  put a claim not renewed last among the reasons. The text `It writes nothing; the claim read` is gone from the driver.
  Red when: one text keeps the old statement, or a guide differs from its template.

## 7. Gates

The bar runs once, at the close. No pass runs a suite.

`memory hygiene` · `lexicon naming predicates` · `recall floor` · `recall floor arms` · `scratch-guard self-test` · `tier2-review self-test` · `unattended kit gate` · `unattended skill wiring` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `portability (shell lines only shrink)` · `docs`

New arm: tools/unattended/unattended.test.sh · covers AC1 AC2 · a due claim beside a fresh task, then beside a stalled one, the claim ref read on the fixture's bare origin each time; staged by the driver at the base · the assertion floor up by the arms' assertions
New arm: tools/unattended/unattended.test.sh · covers AC3 · the existing `claim` arm of `check_wake_full` moved onto an origin whose hook refuses the push, since a beat now creates the absent claim it staged; staged by a wake that trusts the beat's exit status · none

## 8. Open questions

- **F1 — does the wake print why a renewal failed?** (a) No, the following `--resume` names it. (b) Yes, as a second line.
  RESOLVED (agent, 2026-12-23, delegated): (a). The verb's contract is one line, and three texts state it.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft.
- rev-2 · 2026-12-23 · §6 · folds one deviation record, with no design change:
  `2026-12-23-build-TOOL-aPunctualDriver-1-deviation-1` (the fixture binds its session and runs as a fleet user).

## 10. Reuse audit

- No reuse scout ran for this unit, and no existing seam fits a renewal decided inside the wake: `print_wake` writes nothing
  today. The unit joins two functions that exist, `tools/unattended/unattended.sh#print_wake` and
  `tools/unattended/unattended.sh#write_claim_beat`, and mints no name.
- Recall terms used: `wake claim beat renew due HEALTHY FULL keepalive lease tick`. The hits that bear on it are
  TOOL-aLightenedLoop-2, which built the wake, and TOOL-aGraftedHelix-1, which built the claim.
