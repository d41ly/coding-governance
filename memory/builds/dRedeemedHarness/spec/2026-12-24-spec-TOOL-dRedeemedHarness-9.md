# TOOL-dRedeemedHarness-9 — a fixture spec meant READY carries a resolved section 8, from one writer, so `--dispatch` reaches the refusal its arm names

**Status:** CLOSED · rev-2 · 2026-12-25 · node d · Tier-2 · base ecaffd7a · streams tooling · order 8 · advances TOOL-dCalibratedLens-54 TOOL-dTrueNorth-106 TOOL-aBriskPreflight-17 TOOL-aPairedSlots-20 TOOL-aPrimedIndex-15

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-25-build-TOOL-dRedeemedHarness-1-agent-ledger.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-1-agent-ledger.md) | log | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11 |
| [2026-12-25-build-TOOL-dRedeemedHarness-1-reuse-scout.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-1-reuse-scout.md) | research | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11 |
| [2026-12-25-build-TOOL-dRedeemedHarness-1-runlog-b6580b5c.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-1-runlog-b6580b5c.md) | log | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11 |
| [2026-12-25-build-TOOL-dRedeemedHarness-9-acceptance-ledger.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-9-acceptance-ledger.md) | journal | — |
| [2026-12-25-build-TOOL-dRedeemedHarness-9-deviation-22.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-9-deviation-22.md) | deviation | — |
| [2026-12-25-build-TOOL-dRedeemedHarness-9-deviation-23.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-9-deviation-23.md) | deviation | — |
| [2026-12-25-build-TOOL-dRedeemedHarness-9-deviation-24.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-9-deviation-24.md) | deviation | — |
| [2026-12-25-build-TOOL-dRedeemedHarness-9-widen-6.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-9-widen-6.md) | widen | — |
| [2026-12-24-prompt-TOOL-dRedeemedHarness-1-spec-brief.md](../prompts/2026-12-24-prompt-TOOL-dRedeemedHarness-1-spec-brief.md) | research | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11 |
| [2026-12-25-prompt-TOOL-dRedeemedHarness-7-fold.md](../prompts/2026-12-25-prompt-TOOL-dRedeemedHarness-7-fold.md) | research | TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11 |
| [2026-12-25-review-TOOL-dRedeemedHarness-1-diff-review-round1.md](../reviews/2026-12-25-review-TOOL-dRedeemedHarness-1-diff-review-round1.md) | diff-review | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11 |

<!-- /gen:spec-records -->

## 1. Goal

`plan_state` grades a spec with an empty or absent section 8 FORKED, and `--dispatch` holds a FORKED
unit. Nine fixture specs of the driver suite meant READY carry no section 8, so their dispatch arms stop at
that one hold. `build_specced_tree` carried none either until the merge of the default branch at 719f94720d
brought one into its body. This unit writes every such spec through one function whose body is READY.

## 2. Scope (IN)

All of it is in `tools/unattended/unattended.test.sh`.

- **S1** — A prologue function `write_ready_spec <path> <unit id> [header tail]` writes the smallest spec
  that grades READY: a SPECCED header, sections 2, 6 and 7, and a section 8 reading `none`. Observed by
  AC1.
- **S2** — `build_specced_tree` writes its four specs through it, a move of its body and no repair. Observed
  by AC2.
- **S3** — The nine other sites that print the same body without a section 8 call it instead. §4 "The
  sites" lists them. Observed by AC3 and AC4.

## 3. Non-goals (OUT)

- No change to `plan_state`, to `--dispatch` or to its FORKED hold. `TOOL-dBoundRoles-11` shipped them,
  and the fork-hold arms grade them.
- No section 8 added to a fixture whose subject is its state: the THIN, plan-state and fork-hold arms.
- No rewrite of the sites that already carry a section 8 reading `none`. They are READY today.
- No section 8 for the fixtures no arm dispatches. `dispspec`, the THIN close arm, the in-place landing
  fixture and the `tMend` fixture stay as they are.
- The shards' other causes. Partial kit copies are `TOOL-dRedeemedHarness-1`'s, the gates-green arms
  `TOOL-dRedeemedHarness-10`'s, and the moved texts `TOOL-dRedeemedHarness-7`'s.

### Edges

- **hands-off** external — the asks this unit advances close when driver shards 1, 4 and 7 are green on
  the daily held job at the default branch's tip. That run comes after the landing, and each shard has
  other causes as well.

## 4. Design

### Evidence

The daily held run 51577803004 prints the FORKED hold in shards 1, 4 and 7 and in no other suite's log.
Shard 4 prints it as the answer to 70 of its failed assertions, a count PINNED from that log.

A probe on 2026-12-24 dispatched two units of a scratch build with the shipped driver.

| Section 8 | Unit 1, a new path | Unit 2, the same path | Unit 2, an absolute path |
|---|---|---|---|
| absent | the FORKED hold | the FORKED hold | the FORKED hold |
| heading, no body | the FORKED hold | the FORKED hold | the FORKED hold |
| `none` | `dispatch declared` | the sibling-overlap refusal | the absolute-path refusal |

With the pass declared, `--check-commit` then refused a stray staged path, and a subject with no `Pass:`
trailer. Those two are the shape of the shard's commit-check failures, which had no open pass to grade.

`tools/unattended/unattended.sh#plan_state` decides it: a section 8 with no item is READY only where its
first line opens with `none` or `n/a`, and an absent section has no first line.

### The function

`write_ready_spec` sits directly above `build_specced_tree` in the prologue, so every shard has it. It
writes the bytes `build_specced_tree` prints today, section 8 included, with the third argument, when
given, appended to the status header after ` · `. It writes the file only. The caller makes the
directory, stages and commits, because each site does those three differently.

### The sites

| Site | Arm that dispatches |
|---|---|
| the run-record arm after `bcopen` | the first dispatch, shard 1 |
| the rework-budget arm, `TOOL-dDeclaredLoop-30` | the budget's refused second dispatch |
| the two `--exhausted --by` arms, `TOOL-dWellOiledMachine-990` | none; the same body, meant READY |
| the review-convergence arm with a budget of one | none; the same body, meant READY |
| the never-greening fix-pass arm | the refusal of a unit whose loop ended |
| the spent-budget arm that follows it | none; the same body, meant READY |
| the unborn-repository arm, outside the work tree | the unresolved-HEAD refusal, once the run-state file it writes also opens with its Run facts heading |
| the arm of an ask held on a mandated ask, on `ARCH-tAskA-1` | the held-ask refusal and its green control, shard 7 |

Without that heading no reader finds the unborn arm's `base:` line, so the chain check, 118, refused its
dispatch before the grade was read, with or without a section 8.

The held-ask site passes `streams architecture · closes EXMP-aFoo-3` as its header tail. The sites no
arm dispatches move too, so no copy of the unready body is left to be taken for a READY one.

### Inventory

`write_ready_spec`, a shell function, graded by the lexicon's shell-function cell: `write` is a verb the
suite's other fixture writers use.

### Files touched (estimate)

`tools/unattended/unattended.test.sh` · `memory/project/shell-role.txt` ·
`memory/builds/dRedeemedHarness/build/2026-12-25-build-TOOL-dRedeemedHarness-9-widen-6.md`

Each shell file is held at its recorded count of code lines, and the new function takes three where one
continuation line left, so the widen record raises the suite's row from 19280 to 19282 (PINNED 2026-12-25).

### Alternatives rejected

| Alternative | Why not |
|---|---|
| Add the section to each `printf` in place | Ten more copies of one body, and the next grade `plan_state` gains reds them all again |
| Exempt an absent section 8 from the hold | It would admit a real spec nobody checked for forks |
| A fork cutoff in the fixture's conf | The FORKED grade of an absent section does not read the cutoff |

## 5. Production-readiness checklist

- security — N/A — a test fixture; no write path or refusal changes.
- perf / scale — a builtin `printf` as before; the unblocked arms do the work they were written to do.
- error / empty / loading states — a path whose directory is missing prints the shell's own error, as the
  sites do today.
- observability — an arm that meets the hold again prints its text, so the cause stays legible.
- risks — an arm this unit unblocks can show a further cause; the daily run is what shows it.
- testing — the probes of §6 at the pass, and driver shards 1, 4 and 7 on the daily held job.
- migration — N/A — no stored state changes.
- user docs — N/A — no page under `help/` describes the suite.

## 6. Acceptance criteria

- **AC1** — When `write_ready_spec` and the driver's `plan_state` are lifted into a scratch shell and the
  written file is graded, `plan_state` prints `READY`; with a header tail given, the status line ends
  with that tail.
  Red when: the body lacks section 8, where it prints `FORKED`.
- **AC2** — When a scratch run whose build holds the lifted `build_specced_tree`'s specs is dispatched
  with `--dispatch tRun --pass ARCH-tRun-1` and one `--writes` path, it prints `dispatch declared`, and
  the same path for `ARCH-tRun-2` prints the sibling-overlap refusal.
  Red when: a spec lacks section 8, where both print the FORKED hold.
  fixture: a repository built under the short temporary path with the suite's conf and README shapes.
- **AC3** — When `grep -cE '^[[:space:]]*write_ready_spec '` reads the driver suite, it prints 10: the
  call in `build_specced_tree` and one at each of the nine sites.
  Red when: a site keeps its own body.
- **AC4** — When `grep -nE '## 7\. Gates.{0,12}- g.n. '` reads the driver suite, it prints nothing, so no
  fixture body ends at section 7 with the `- g` bullet. At this pass's base, fd261969ba, it found eight.
  Red when: a copy of the unready body remains.

## 7. Gates

Driver shards 1, 4 and 7 are owed their run. It runs on the daily held job, or at the close where the
owner's typed opt-in covers it. No pass runs them. No arm is added or moved: each one named here is red
at the base, which is its failing case.

`driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `lexicon naming predicates` · `memory hygiene`

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-24 · initial draft.
- rev-2 · 2026-12-25 · §1 · §2 S2 · §4 The function, The sites, Files touched (estimate) · §6 AC4 · folds
  `2026-12-25-build-TOOL-dRedeemedHarness-9-deviation-22`,
  `2026-12-25-build-TOOL-dRedeemedHarness-9-deviation-23` and
  `2026-12-25-build-TOOL-dRedeemedHarness-9-deviation-24`: the shared fixture's body carried a section 8
  before the pass, the unborn-repository arm's record needed its Run facts heading, and the suite's shell-role
  row is widened. No status, criterion label or criterion number moves.

## 10. Reuse audit

Probe result: the seam is `build_specced_tree` in the driver suite, whose comment says it seeds a READY
spec for each unit the dispatch arms declare. Its body moves into `write_ready_spec`, and the function
calls it. No existing seam fits the single-file case: `write_cs_spec` writes a spec for the
`--check-specs` arms with an authored scope and edges body, and `write_rc_tree` writes a whole roster.
`TOOL-dBoundRoles-11` is the unit that made the hold, and its own arms already carry a section 8.

Recall terms used: plan_state FORKED dispatch hold fork record section 8 fixture READY spec
build_specced_tree M2 grade
