# TOOL-aPunctualDriver-6 — forked and deferred specs are named before the spec commit, and a deferred one is refused early

**Status:** CLOSED · rev-1 · 2026-12-23 · node a · Tier-2 · base 2199c446a0 · streams tooling · order 6

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-aPunctualDriver-1-agent-ledger.md](../build/2026-12-23-build-TOOL-aPunctualDriver-1-agent-ledger.md) | log | TOOL-aPunctualDriver-1 TOOL-aPunctualDriver-2 TOOL-aPunctualDriver-3 TOOL-aPunctualDriver-4 TOOL-aPunctualDriver-5 |
| [2026-12-23-build-TOOL-aPunctualDriver-2-research-card-and-deferred.md](../build/2026-12-23-build-TOOL-aPunctualDriver-2-research-card-and-deferred.md) | research | TOOL-aPunctualDriver-2 |
| [2026-12-23-build-TOOL-aPunctualDriver-6-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-aPunctualDriver-6-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-aPunctualDriver-6-red-fix-1.md](../build/2026-12-23-build-TOOL-aPunctualDriver-6-red-fix-1.md) | red-fix | — |
| [2026-12-23-build-TOOL-aPunctualDriver-6-widen-6.md](../build/2026-12-23-build-TOOL-aPunctualDriver-6-widen-6.md) | widen | — |
| [2026-12-23-build-TOOL-aPunctualDriver-6-widen-7.md](../build/2026-12-23-build-TOOL-aPunctualDriver-6-widen-7.md) | widen | — |
| [2026-12-23-prompt-TOOL-aPunctualDriver-1-brief.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-1-brief.md) | research | TOOL-aPunctualDriver-1 TOOL-aPunctualDriver-2 TOOL-aPunctualDriver-3 TOOL-aPunctualDriver-4 TOOL-aPunctualDriver-5 |
| [2026-12-23-prompt-TOOL-aPunctualDriver-2-question.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-2-question.md) | research | TOOL-aPunctualDriver-2 |
| [2026-12-23-prompt-TOOL-aPunctualDriver-6-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-6-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aPunctualDriver-6-2-builder.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-6-2-builder.md) | log | — |
| [2026-12-23-review-TOOL-aPunctualDriver-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-aPunctualDriver-1-diff-review-round1.md) | diff-review | TOOL-aPunctualDriver-1 TOOL-aPunctualDriver-2 TOOL-aPunctualDriver-3 TOOL-aPunctualDriver-4 TOOL-aPunctualDriver-5 |
| [2026-12-24-review-TOOL-aPunctualDriver-1-diff-review-round2.md](../reviews/2026-12-24-review-TOOL-aPunctualDriver-1-diff-review-round2.md) | diff-review | TOOL-aPunctualDriver-1 TOOL-aPunctualDriver-2 TOOL-aPunctualDriver-3 TOOL-aPunctualDriver-4 TOOL-aPunctualDriver-5 |

<!-- /gen:spec-records -->

## 1. Goal

`--check-specs` calls a forked or a deferred spec clean, and `--dispatch` records a pass for a deferred unit whose writes the
write gate then denies. After this unit the first verb names both kinds, and the second refuses a deferred spec at once.

## 2. Scope (IN)

- **S1** — `--check-specs` prints one line for each named unit whose spec grades FORKED, and one for each whose status reads
  DEFERRED. Its exit does not change. Observed by AC1.
- **S2** — The line that says no spec carries a refusal is printed only where neither kind was named. Observed by AC1.
- **S3** — `--dispatch` refuses a spec that reads DEFERRED right after `check_unit_spec`, before any slow check and before it
  writes anything. Observed by AC2.
- **S4** — The verbs guide and the help pages name the new lines, and say that a deferred unit is set back to INPROGRESS
  before it is dispatched again. Observed by AC3.

## 3. Non-goals (OUT)

- An exit 1 from `--check-specs` for either kind. The spec committer reads a non-zero exit as "do not commit", and both kinds
  may be committed.
- A change to the hold on a FORKED unit, which `--dispatch` has already.
- A test of the `rescope · item defer` row. The write gate denies on the spec's status alone.
- A change to `check_unit_deferred`, the order gate or the open-pass reader.
- The rest of `TOOL-aCountedHours-20`. This unit closes no part of that ask.

### Edges

none

## 4. Design

### Current code

| Fact | Where |
|---|---|
| It refuses MISSING, THIN and a malformed order verb, and leaves the plan state in `_cu_state` and the spec's path in `_cu_spec` | `tools/unattended/unattended.sh#check_unit_spec` |
| The plan state reads the sections and never the status, so one spec can be FORKED and DEFERRED | `tools/unattended/unattended.sh#plan_state` |
| `SPEC_ST` holds each loaded spec's status, untracked specs included where the caller passes them | `tools/unattended/unattended.sh#load_spec_facts` |
| The `--check-specs` verb is this function. It has no function of its own name | `tools/unattended/unattended.sh#check_dispatch_specs` |
| `--dispatch` starts the spec-token checker long after `check_unit_spec`, and no check between them stops a deferred unit | `tools/unattended/unattended.sh#verb_dispatch` |
| A Tier-2 unit admits product writes at INPROGRESS alone | `tools/hooks/scratch-guard.js#checkBuildable` |
| The committer runs `--check-specs` and stops on a non-zero exit | `tools/workflows/instructions.toml` |

### `--check-specs`

In the loop of `check_dispatch_specs`, a unit that `check_unit_spec` passed is asked two questions from memory. A yes prints a
line on stdout, and both may be yes:

```text
unattended: --check-specs <slug> — <unit> grades FORKED, so --dispatch holds it until each open fork in its section 8 is resolved: <spec>
unattended: --check-specs <slug> — <unit> reads DEFERRED, so --dispatch refuses it until its spec is set back to INPROGRESS: <spec>
```

A unit that is refused gets its refusal and no such line. The closing clean line is skipped where any line was printed. The
exit stays 0 where nothing was refused, and 1 where something was.

### `--dispatch`

Right after `_d_spec=$_cu_spec`, and so before the hold on a FORKED unit, which can write a park row, `verb_dispatch` tests
`SPEC_ST[$_d_spec]`. On `DEFERRED` it makes one refusal under check 49 and returns 1:

```text
--dispatch declares a build pass for a unit whose spec reads DEFERRED, so it is set aside and the write gate would deny its builder; set the spec back to INPROGRESS, then dispatch again: <unit> (<spec>)
```

The unit and its spec come last, because `check-arms.py` reads a refusal's text up to its first value.

The driver holds 351 refusal sites under a ceiling of 352 (PINNED 2026-12-23). This refusal takes the last one, so
`REFUSAL_CEILINGS` does not move.

### An arm that expects the old answer

The arm of TOOL-aSwiftRefusal-3 in `tools/unattended/unattended.test.sh` dispatches `ARCH-tRun-1` at DEFERRED and expects
success. It shows that a dispatch after the defer row takes the unit's keys again. It now sets that spec to INPROGRESS before
the call and back to DEFERRED after it, so the arms below it read the state they read today.

### The texts

- The `--check-specs` entry of the verbs guide names the two lines and their exit. Its `--dispatch` entry names the refusal.
- The guide's advice to defer one of two passes that wait on each other, and then to "dispatch the first again", gains the
  status change. So do the two places in `help/parallel-passes.md` that speak of dispatching a deferred unit again.
- `help/roles.md` says under "Check a spec before it is committed" that the verb also names both kinds.

### Files touched (estimate)

- `tools/unattended/unattended.sh`
- `tools/unattended/unattended.test.sh`
- `tools/unattended/VERBS.template.md` and `memory/guides/UNATTENDED-VERBS.md`
- `help/roles.md`
- `help/parallel-passes.md`
- `memory/project/shell-role.txt` — the driver's line count, with its widening record

### Alternatives rejected

The record `2026-12-23-build-TOOL-aPunctualDriver-2-research-card-and-deferred` tested or read each one.

- Refuse both kinds in `--check-specs`, or inside `check_unit_spec`, which it shares. The committer would not commit.
- Refuse only where `check_unit_deferred` holds. A DEFERRED spec with no defer row would still reach its builder.

## 5. Production-readiness checklist

- security — No new write path. The refusal narrows what `--dispatch` admits.
- perf / scale — Two comparisons in memory. A deferred unit no longer pays for the spec-token check.
- error / empty / loading states — A spec with no readable status is not DEFERRED, and goes on as today.
- observability — One line for each kind and unit, and one refusal that names the way out.
- risks — A run that dispatched a deferred unit directly is now refused. 5 of 88 past dispatches after a defer row had a
  DEFERRED spec (PINNED 2026-12-23). The refusal names the one edit that they need.
- testing — Probes over a scratch repository, and arms in the driver's suite.
- migration — N/A: no stored shape changes.
- user docs — `help/roles.md`, `help/parallel-passes.md` and the verbs guide.

## 6. Acceptance criteria

The probes run in a scratch repository under `%TEMP%` with a short path. It holds a live run and four specs: a clean one, one
with an open fork, one that reads DEFERRED, and one that is both.

- **AC1** — When `unattended.sh --check-specs <slug> <unit>...` runs over all four, it exits 0. It prints a FORKED line for the
  second and the fourth, a DEFERRED line for the third and the fourth, and no `none carries a refusal` line. Over the clean
  spec alone it prints that line and nothing else. With a THIN spec added it exits 1, prints the refusal, and still names
  the others.
  Red when: a kind is not named, the clean line stands beside a named one, or a named kind changes the exit.
- **AC2** — When `unattended.sh --dispatch <slug> --pass <deferred unit> --writes <path>` runs, with a defer row and without
  one, it exits 1 with the check 49 text above. The run-state file's hash is as before, and an `xtrace` shows no
  `init_spec_token_check`. The spec that is both kinds gets this refusal and no park row. Set to INPROGRESS, the third spec
  is dispatched.
  Red when: the test sits below the hold on a FORKED unit, or asks for the defer row.
- **AC3** — When `grep -n "DEFERRED"` reads both verbs guides and `help/roles.md`, each names the new line. The guides'
  `--dispatch` entry names the refusal, and `help/parallel-passes.md` names INPROGRESS where it speaks of dispatching a
  deferred unit again.
  Red when: a text still says to dispatch a deferred unit again with no status change, or a guide differs from its template.

## 7. Gates

The bar runs once, at the close. No pass runs a suite.

`memory hygiene` · `lexicon naming predicates` · `unattended kit gate` · `unattended skill wiring` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `recall floor` · `recall floor arms` · `scratch-guard self-test` · `tier2-review self-test` · `portability (shell lines only shrink)` · `docs`

New arm: tools/unattended/unattended.test.sh · covers AC1 · two untracked fixture specs beside the clean one of the `--check-specs` arms, one FORKED and one DEFERRED; staged by the driver at the base, which prints the clean line over both · the assertion floor up by the arm's assertions
New arm: tools/unattended/unattended.test.sh · covers AC2 · a dispatch of the DEFERRED fixture, the refusal text asserted; staged by the driver at the base, which declares it. The arm of TOOL-aSwiftRefusal-3 gains its two status edits · the assertion floor up by the arm's assertions

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft.

## 10. Reuse audit

- No reuse scout ran for this unit. No existing seam fits a new reader, and none is needed: both facts are in memory already.
  The unit extends `tools/unattended/unattended.sh#check_dispatch_specs` and `tools/unattended/unattended.sh#verb_dispatch`,
  and mints no name.
- Recall terms used: `check-specs DEFERRED FORKED dispatch refusal check_unit_spec plan_state defer row spec-token checker
  spec commit`. The hits that bear on it are TOOL-aTrimmedWait-1, which built `--check-specs`, and TOOL-aSwiftRefusal-3,
  whose arm changes.
