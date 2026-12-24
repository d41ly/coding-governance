# TOOL-dSteadyBar-6 — the push-main self-test's stale arms meet the lander and the receipt as they stand

**Status:** CLOSED · rev-2 · 2026-12-24 · node d · Tier-2 · base e0f261ed · streams tooling · order 6 · closes TOOL-aBriskPreflight-13 TOOL-aPairedSlots-16 TOOL-aPrimedIndex-11

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dSteadyBar-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dSteadyBar-1-agent-ledger.md) | log | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11 TOOL-dSteadyBar-12 |
| [2026-12-23-build-TOOL-dSteadyBar-6-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dSteadyBar-6-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-dSteadyBar-6-deviation-10.md](../build/2026-12-23-build-TOOL-dSteadyBar-6-deviation-10.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyBar-6-widen-2.md](../build/2026-12-23-build-TOOL-dSteadyBar-6-widen-2.md) | widen | — |
| [2026-12-24-build-TOOL-dSteadyBar-1-reuse-scout.md](../build/2026-12-24-build-TOOL-dSteadyBar-1-reuse-scout.md) | research | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11 TOOL-dSteadyBar-12 |
| [2026-12-23-prompt-TOOL-dSteadyBar-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dSteadyBar-1-brief.md) | research | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11 |
| [2026-12-24-prompt-TOOL-dSteadyBar-6-1-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-dSteadyBar-6-1-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dSteadyBar-6-2-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-dSteadyBar-6-2-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dSteadyBar-6-fold.md](../prompts/2026-12-24-prompt-TOOL-dSteadyBar-6-fold.md) | research | — |
| [2026-12-24-review-TOOL-dSteadyBar-1-closing-diff-round1.md](../reviews/2026-12-24-review-TOOL-dSteadyBar-1-closing-diff-round1.md) | diff-review | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11 |

<!-- /gen:spec-records -->

## 1. Goal

`tools/push-main.test.sh` is red on the daily held job in arms 34, 37, 39, 40, 42, 43, 44 and 58. The lander
behaves as designed in every one of them: each arm's fixture or expectation was overtaken by a later
change. This unit mends the arms so each grades its own mechanism again.

## 2. Scope (IN)

- **S1** — Arm 34 accepts a receipt that also holds rows of retired steps. Every live step must read
  applied, and every other row must name a step the registry's succession rows retire. Observed by AC1.
- **S2** — `PREPARE_REFUSALS` gains the row for the refusal it lacks, the fold before the regeneration,
  with a fixture that plants it. Observed by AC2 and AC3.
- **S3** — Arms 39 and 40 plant a passing upgrade step, so a walk that runs is visible in a tree whose
  receipt is already committed. Observed by AC4 and AC5.
- **S4** — Arm 36's liveness line reads the planted step's row in the receipt, not the receipt's presence,
  which is true of every clone now. Observed by AC6.
- **S5** — Arm 42's planted policy reader answers the three keys the lander asks for. Observed by AC7.
- **S6** — No two arms share a fixture directory. Arm 34 and the earlier arm 42 take names of their own, and
  `setup_repo` and `build_regen_fixture` refuse a directory that exists. Observed by AC7 and AC8.
- **S7** — Arm 58 passes its unit number to `write_stale_index`. Observed by AC9.
- **S8** — One helper, `add_planted_step`, writes the planted upgrade row that five arms spell by hand.
  Observed by AC10.
- **S9** — `FLOOR_ASSERTIONS` rises from 120 to 137, its derivation in the comment above it. Observed by
  AC10.
- **S10** — Arms 43 and 44 go green with TOOL-dSteadyBar-2's edit to the fixture they run. NOT OBSERVED by
  this unit's own diff: it changes neither arm.
- **S11** — The suite is green on the daily held job at the default branch's tip, which is the accept line
  of all three asks. NOT OBSERVED by this unit: the job runs on the default branch after the owner's
  landing.

## 3. Non-goals (OUT)

- `tools/push-main.sh`. No red names a defect of the lander, and this unit edits no product code.
- The lander's unguarded `mktemp` in `read_gov_trailers`. Under arm 39's plant it prints two noise lines and
  drops the trailers with an empty reason, and the landing refuses anyway.
- `tools/run-gates/verdict_backends.py`, whose fixture leaves `presets.py` behind. That file is unit 2's.
- Renumbering the arms that share a number. Only a shared directory breaks anything.
- Any whole-suite run without the owner's typed opt-in.

### Edges

- **consumes-from** `TOOL-dSteadyBar-2` — the fixture of `verdict_backends.py` copying `presets.py`; without it
  arms 43 and 44 stay red, and no other arm does

## 4. Design

### What is red, and why

The reds were read from the held job's log of run 51049694464 at `dcfa9270`. The suite file is unchanged
between that commit and the base. Each cause below was reproduced on node d on 2026-12-23 with an
excerpt, which is the suite's own setup followed by one arm, run from the scratchpad.

| Arm | Cause | Class |
|---|---|---|
| 34 | the receipt keeps the rows of two retired steps, and the arm asks for equality with the live set | own |
| 37 | PLAY-dOrderedCharter-85 added a refusal to `write_prepared_merge`, and the table got no row | own |
| 39, twice | the arm reads an absent receipt as "the walk did not run", and the receipt is committed now | own |
| 40 | every step is applied in the committed receipt, so the retry's walk owes no commit to read | own |
| 42 | its directory is one an earlier arm filled, and its reader refuses the `verdict` key | own |
| 43, 44 | the copied `policy.py` cannot import `presets` | own, in unit 2's file |
| 58, twice | `write_stale_index` is called with no argument under `set -u` | own |

**Arm 39 is not the runner's.** Its `Not a directory` line is the arm's own plant, a `TMPDIR` naming a file.
The lander refused at the snapshot with the right text, exited 1 and left the branch alone. The two
lines that fail are `receipt=present` and `land-receipt=present`.

**Two stale assumptions about the receipt.** Gov's own `.governance/install.json` has been a tracked file since
a landing committed the first walk. A clone of this repository therefore starts with every live step
applied. An arm that infers a walk from the receipt's presence passes or fails on that alone. Arm 36 still
passes, and its line `walk-receipt=1` proves nothing.

**The shared directory.** The regeneration arm numbered 42 and the later `verdict.tree` arm numbered 42 both
use `$tmp/work42`. `git init` in a full clone is a no-op, so the second arm commits under this repository's
own pre-commit hook and its `--prepare` meets a refused, dirty tree. Arm 34 and arm AC14 share
`$tmp/work14` the same way, and AC14 passes there by luck.

### The changes

**The helper.** `add_planted_step <slug> <witness python> [<up python>]` appends one `[[upgrade]]` row to the
fixture's steps file, with `pass` as its default `up` and `down`. The five spelled copies become calls, and
arms 36, 39 and 40 add three more.

**Arm 34.** The receipt check reads `upgrade_steps.py#read_retired` beside `read_steps`. It passes when the
live ids are a non-empty subset of the applied ids, the remainder is a subset of the retired ids, and
every row of the receipt is applied.

**Arm 37.** The new row sits between `gov-first` and `regeneration`, in source order:
`fold before regeneration|step-writes-unstageable|old`. Its plant sets `core.safecrlf` to `true` in the fixture
and commits a step whose `up` writes `fx37.toml` with a CRLF line and whose witness is that file. The witness
must fail before `up` runs: a step whose witness already holds is recorded and its `up` is skipped, so
nothing is written. `.gitattributes` pins `*.toml` to LF, so `git add -A` refuses the file, `write_staged_change` answers 2 and the fold refuses with
`could not fold the upgrade steps' output`. The loop's other assertions apply unchanged.

**Arm 39.** The fixture commits a passing step, `planted-walk`, on `main` before it branches, so both the
prepare and the attended landing would record it. The receipt check becomes `unwalked` when the working
tree's receipt does not name that step. The before-image check reads untracked files under `.governance`,
because four before-images are tracked.

**Arm 36.** Its failing commit also plants `planted-walk`, and the liveness line greps the receipt at HEAD for it.

**Arm 40.** The commit that removes the failing step adds a passing one, `planted-retry`, and commits with
`-a`: the row is written after the checkout staged the file, and an uncommitted row makes the lander refuse
the dirty tree with exit 2. The retry's walk then owes a `steps: gov first` commit for the arm to read.

**Arm 42.** The planted reader answers `verdict.tree` from `FIX_VERDICT_TREE`, `verdict` as `local-hook` and
`hooks.bypass` as `allowed`, and exits 2 for any other key. The reader the arm was written against needed
only the first; `check_landing_verdict` asks for the other two before a push.

**The directories.** The regeneration arm 42 takes `work42e` and arm 34 takes `work34`, each with its remote.
Both builders print one line to stderr naming the directory and stop when it exists, so a third
collision is a named failure. `setup_repo` exits 2, as it does when it cannot enter its directory, and
`build_regen_fixture` returns 1, which every caller already turns into a failed arm.

**Arm 58.** The call becomes `write_stale_index 58`. That helper commits every tracked change itself, so the
empty commit on the next line is dropped.

**The floor.** The held log holds 126 `ok` rows and ten `FAIL` rows, one per row that should have passed.
The new row of arm 37 makes 137. The comment records that this is the first measured reading, which
the text at the pin says was owed.

**What was seen green.** Excerpts with these edits applied ran on node d on 2026-12-23. The new row of arm 37,
both lines of arm 39, arm 40 and arm 42 printed `ok`. Arm 34's receipt check read `applied=all`; its refused walk
and its retry passed in the base's own excerpt. Arms 36 and 58 had not finished when this spec was written,
so the builder observes them first.

### Inventory

| Name | Kind | Graded by |
|---|---|---|
| `add_planted_step` | shell function | `lexicon naming predicates` |

### Files touched (estimate)

- `tools/push-main.test.sh`

### Alternatives rejected

- Making the fold's row unplantable, as two rows are. A fixture exists, so a skip line would hide a
  refusal that can be graded.
- Removing the receipt from the clones. The arms would then grade a tree gov no longer has.
- A held `index.lock` as the fold's plant. The refusal's own reset and checkout then fail too, so the arm
  would read a detached HEAD it caused itself.

## 5. Production-readiness checklist

- security — N/A: a test file. Every fixture is a clone under the suite's own scratch directory.
- perf / scale — one more fixture landing, for the new row of arm 37.
- error / empty / loading states — an existing fixture directory stops its arm by name.
- observability — each repaired arm's red names the step it planted.
- risks — a node where a platform branch skips a row without setting `skipped` would miss the raised floor.
- testing — §6, by excerpts of the suite; the whole suite is owed on the owner's opt-in.
- migration — N/A: no stored shape moves.
- user docs — N/A: no user-facing behaviour changes.

## 6. Acceptance criteria

Each criterion but the last runs an excerpt: the suite's setup, the helpers its arm calls and that arm,
written under the scratchpad and run under `bash`. It is never the whole suite.

- **AC1** — When the arm 34 excerpt runs, it prints its `ok` line with `applied=all` read from the receipt.
  Red when: the check asks for equality with `read_steps`, as the base does, or a live step is missing.
  cost: past fifteen minutes on a loaded node, because each prepare regenerates the declared outputs.
- **AC2** — When `measure37` reads the lander, it prints the number of rows in `PREPARE_REFUSALS`.
  Red when: the new row is left out; the lander refuses seven ways against six rows.
  figure: seven is DERIVED by `measure37` at observation time.
- **AC3** — When the arm 37 excerpt runs its new row, it prints the `ok` line of `fold before regeneration`:
  exit 1, the branch unmoved and checked out, and a clean tree.
  Red when: `write_merge_fold`'s first call in a lander copy ignores its exit, so the prepare goes on.
- **AC4** — When the arm 39 excerpt runs, both of its `ok` lines print, with `receipt=unwalked` and
  `land-receipt=unwalked`.
  Red when: a lander copy drops the snapshot refusal and falls through to the walk. The attended half then
  reads `land-receipt=walked`. The prepare half still reads `receipt=unwalked` and reds on the absent
  refusal text alone: under the same `TMPDIR` the regeneration after the walk fails too, and its refusal,
  in `write_prepared_merge` of `tools/push-main.sh`, checks the branch out again, which takes the walked
  receipt away.
- **AC5** — When the arm 40 excerpt runs, it prints its `ok` line with `commits=` above zero.
  Red when: the retry plants no passing step; the walk owes nothing and the arm reads `commits=0`.
- **AC6** — When the arm 36 excerpt runs, it prints its `ok` line with `walk-receipt=1`.
  Red when: `planted-walk` is not planted; the receipt is present and the line stays absent.
- **AC7** — When the `verdict.tree` arm 42 excerpt runs, it prints its `ok` line with `landed-merge=1`.
  Red when: the planted reader exits 2 for `verdict`; the lander says it does not read and pushes nothing.
- **AC8** — When `setup_repo` or `build_regen_fixture` is given a directory that exists, it names that
  directory on stderr and builds nothing.
  Red when: the check is dropped; `git init` enters the earlier arm's clone.
- **AC9** — When the arm 58 excerpt runs, both of its `ok` lines print, each with a trailer paragraph for the
  prepared merge, the reconcile merge and the three later commits.
  Red when: `write_stale_index` is called with no argument; the shell stops on an unbound `$1`.
  cost: past fifteen minutes on a loaded node, for two attended landings.
- **AC10** — When `grep -c 'needs-target = false' tools/push-main.test.sh` runs, it prints 1, the helper's own
  line, and `grep '^FLOOR_ASSERTIONS='` prints 137.
  Red when: one arm keeps its own copy of the row, or the floor stays at 120.
  figure: 137 is PINNED, from the held log of 2026-12-23 plus the one row this unit adds.

## 7. Gates

`push-main self-test` · `lexicon naming predicates` · `python resolver (behaviour + inline parity + idiom ban)` · `memory hygiene`

New arm: tools/push-main.test.sh · covers AC2 AC3 · a lander copy whose first fold ignores its exit · `FLOOR_ASSERTIONS` 120 to 137

The suite is slow and held. Its run at the close is owed, and starts only on the owner's typed opt-in.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft.
- rev-2 · 2026-12-24 · §6 AC4 · under the fold record `2026-12-24-prompt-TOOL-dSteadyBar-6-fold`, folds
  `2026-12-23-build-TOOL-dSteadyBar-6-deviation-10` (editorial): AC4's red names what each half of arm 39
  reads on the lander copy. The arm is as designed, and no scope item or criterion label moves.

## 10. Reuse audit

No existing seam fits outside the suite: it ships beside its lander and carries its helpers inline. The
seams extended are inside it. They are the `PREPARE_REFUSALS` table, `write_stale_index`,
`build_regen_fixture` and `setup_repo`, plus `upgrade_steps.py#read_retired`, which already reads the
succession rows arm 34 needs. Recall returned TOOL-dSafePassage-28, whose rule that the refusal table
carries one row per branch in source order is the one S2 follows. The build has no scout record to cite.

Recall terms used: "how do the push-main gov-first arms read the committed source-mode receipt and the
planted upgrade step" --terms "push-main gov-first receipt install.json planted step snapshot
PREPARE_REFUSALS fold regeneration witness attended retry arm floor"
