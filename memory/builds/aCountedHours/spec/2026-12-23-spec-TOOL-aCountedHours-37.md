# TOOL-aCountedHours-37 — the pass legs check a finished unit in a copy of its own, and the next unit starts beside them

**Status:** CLOSED · rev-2 · 2026-12-23 · node a · Tier-2 · base dcfa9270 · streams tooling · order 9 · closes TOOL-aCountedHours-37 TOOL-aCountedHours-3

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-22-build-TOOL-aCountedHours-36-research-concept-tests.md](../build/2026-12-22-build-TOOL-aCountedHours-36-research-concept-tests.md) | research | TOOL-aCountedHours-36 TOOL-aCountedHours-38 TOOL-aCountedHours-39 |
| [2026-12-23-build-TOOL-aCountedHours-37-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-aCountedHours-37-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-aCountedHours-37-deviation-25.md](../build/2026-12-23-build-TOOL-aCountedHours-37-deviation-25.md) | deviation | — |
| [2026-12-23-build-TOOL-aCountedHours-37-deviation-26.md](../build/2026-12-23-build-TOOL-aCountedHours-37-deviation-26.md) | deviation | — |
| [2026-12-23-build-TOOL-aCountedHours-37-deviation-43.md](../build/2026-12-23-build-TOOL-aCountedHours-37-deviation-43.md) | deviation | — |
| [2026-12-23-build-TOOL-aCountedHours-37-deviation-44.md](../build/2026-12-23-build-TOOL-aCountedHours-37-deviation-44.md) | deviation | — |
| [2026-12-23-build-TOOL-aCountedHours-37-deviation-45.md](../build/2026-12-23-build-TOOL-aCountedHours-37-deviation-45.md) | deviation | — |
| [2026-12-23-build-TOOL-aCountedHours-37-red-fix-9.md](../build/2026-12-23-build-TOOL-aCountedHours-37-red-fix-9.md) | red-fix | — |
| [2026-12-23-build-TOOL-aCountedHours-37-widen-10.md](../build/2026-12-23-build-TOOL-aCountedHours-37-widen-10.md) | widen | — |
| [2026-12-23-build-TOOL-aCountedHours-37-widen-15.md](../build/2026-12-23-build-TOOL-aCountedHours-37-widen-15.md) | widen | — |
| [2026-12-23-build-TOOL-aCountedHours-37-widen-19.md](../build/2026-12-23-build-TOOL-aCountedHours-37-widen-19.md) | widen | — |
| [2026-12-23-prompt-TOOL-aCountedHours-36-brief.md](../prompts/2026-12-23-prompt-TOOL-aCountedHours-36-brief.md) | research | TOOL-aCountedHours-36 TOOL-aCountedHours-38 TOOL-aCountedHours-39 |
| [2026-12-23-prompt-TOOL-aCountedHours-37-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aCountedHours-37-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aCountedHours-37-2-builder.md](../prompts/2026-12-23-prompt-TOOL-aCountedHours-37-2-builder.md) | log | — |
| [2026-12-23-prompt-TOOL-aCountedHours-37-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aCountedHours-37-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aCountedHours-37-4-builder.md](../prompts/2026-12-23-prompt-TOOL-aCountedHours-37-4-builder.md) | log | — |
| [2026-12-23-prompt-TOOL-aCountedHours-37-5-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aCountedHours-37-5-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aCountedHours-37-6-builder.md](../prompts/2026-12-23-prompt-TOOL-aCountedHours-37-6-builder.md) | log | — |
| [2026-12-23-prompt-TOOL-aCountedHours-39-fold.md](../prompts/2026-12-23-prompt-TOOL-aCountedHours-39-fold.md) | research | TOOL-aCountedHours-30 TOOL-aCountedHours-36 TOOL-aCountedHours-38 TOOL-aCountedHours-39 |
| [2026-12-23-review-TOOL-aCountedHours-36-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-aCountedHours-36-diff-review-round1.md) | diff-review | TOOL-aCountedHours-36 TOOL-aCountedHours-38 TOOL-aCountedHours-39 |
| [2026-12-23-review-TOOL-aCountedHours-36-diff-review-round2.md](../reviews/2026-12-23-review-TOOL-aCountedHours-36-diff-review-round2.md) | diff-review | TOOL-aCountedHours-36 TOOL-aCountedHours-38 TOOL-aCountedHours-39 |
| [2026-12-23-review-TOOL-aCountedHours-36-diff-review-round3.md](../reviews/2026-12-23-review-TOOL-aCountedHours-36-diff-review-round3.md) | diff-review | TOOL-aCountedHours-36 TOOL-aCountedHours-38 TOOL-aCountedHours-39 |

<!-- /gen:spec-records -->

## 1. Goal

A build waits for the quick checks after each unit. It has to, since a check run in the build's own tree reads the next
unit's half-written work. This unit runs the checks in a copy of the finished commit and brings a red back to the build.
Then the texts stop telling the build to wait.

## 2. Scope (IN)

- **S1** — `pass-legs.sh` takes an optional `--at <rev>` after `--base <rev>`. It then runs the legs in a detached
  worktree at that commit. Without it nothing changes. Observed by AC1, AC5 and AC6.
- **S2** — The copy's run record and the red rows of its gate ledger come back to the caller's git dir, and a later green
  there closes the red it follows. Observed by AC2 and AC3.
- **S3** — No copy is left after a green, a red or an interrupted run. The next such run clears a copy whose own run was
  killed outright. Observed by AC4.
- **S4** — `nextAction` of `unattended-unit.js` starts the check in the background over the pass commit, and gives one
  rule for a pass built in the run's tree and one built in a worktree of its own. Observed by AC7.
- **S5** — Protocol section 12, `doc.build-method#m6-passes-commits-parallelism`, the verbs guide and the build Skill
  state that rule at their templates and their live copies. Observed by AC8.
- **S6** — `help/pass-legs.md` and the run-gates README describe `--at`. The usage row declares the flag.
  Observed by AC8 and AC9.

## 3. Non-goals (OUT)

- A refusal that holds a dependent unit back. It is an instruction. Section 4 says why.
- A new policy key. `pass.fast-legs` set to `off` still means that no check runs, and then no copy is made.
- The full bar, the lander, and any run without `--at`.
- Which two units may start at once. That is the hand-off below.
- `tools/runtime/` and `tools/loop/`, which launch what they launch today.
- A changed budget or limit for the pass legs. Making the copy is outside the time they measure.

### Edges

- **hands-off** `TOOL-aCountedHours-39` — a pass worktree is merged back without waiting for its legs, which the start of
  two units rests on.

## 4. Design

### Current code

| Fact | Where |
|---|---|
| One argument form, `--base <rev>`. Anything else exits 2 | `tools/run-gates/pass-legs.sh` |
| The policy switch is asked before anything starts | `tools/run-gates/pass-legs.sh` |
| The record is `gate-pass-legs.txt` in the caller's git dir | `tools/run-gates/pass-legs.sh` |
| A worktree cut under the git common dir and removed by a trap, twice already | `tools/run-gates/lib-attribute.sh#add_scratch_worktree` |
| A red is open at `HEAD` and at an unlanded ancestor, read from the writing tree's own ledger | `tools/hooks/scratch-guard.js#readOpenReds` |
| A red fix is seen green only in the leg's row of that same ledger | `tools/memory-tree/build_records.py#derive_rerun` |
| The ledger holds one row for each leg, with the checked commit as its ninth field | `tools/run-gates/run-gates.sh` |
| The return orders the check before the next dispatch, or before the merge back | `tools/workflows/unattended-unit.js` |

### The run with `--at`

`bash <kit>/pass-legs.sh --base <rev> --at <rev>`. The order of the two is fixed, and any other form is the usage exit 2.
A value that is empty or opens with `-` is refused as `--base`'s is. After the policy switch, the script does this:

1. It resolves the commit. One that does not resolve is named, with exit 2 and nothing run. Then it reads the commit's
   tree, and a commit with no `pass-legs.sh` at the caller's kit path is refused the same way. Git answers that from the
   commit alone, so the refusal sweeps no copy and makes none.
2. It removes the copies of dead runs: each `<common dir>/gate-pass.<pid>` whose owner line is this run's own and whose
   process no longer runs. The owner line stands in the copy's git dir and names the shell install, the machine and the
   user. It is asked before the process id, because `kill -0` also fails for a live process this shell cannot see. A copy
   with another owner line, or with none, stays and is named.
3. It makes its own copy at `<common dir>/gate-pass.<own pid>`, through `add_scratch_worktree`, and writes the owner line.
   A failure is named, with exit 2. Two shell installs can hand out one process id, so another run's copy can stand at that
   path already. Then the run names it, exits 2 before its trap is set, and leaves it.
4. In the copy it starts the copy's own `pass-legs.sh --base <resolved base>`, with `GATE_LEGS` unset. So the legs, the
   manifest and the kits are all those of the checked commit.
5. It brings the records back, removes the copy and exits with the child's code.

The child's output is passed through and never captured. The caller's tree is not read after step 1.

### What comes back

One python call, as section 8 of the script does it today, writes to the caller's git dir by a temporary name and a rename:

- **The record.** `gate-pass-legs.txt` is copied whole. Its `head` is the checked commit.
- **The run directory** the record's `run_id` names, so the full output of a red leg outlives the copy. The post-merge
  runner does the same with its own.
- **The ledger rows** of this run, by this table. "Ours" is the caller's row for the same leg.

| The copy's row | Written where |
|---|---|
| `fail` or `timeout` | we have no row, or ours is at the checked commit, or ours is not at a descendant of it |
| `ok` or `retried` | ours is red, and at the checked commit or an ancestor of it |

The second line is needed. Without it a red brought back never closes, since the green that follows its fix is found in a
later copy. It is also as far as a green goes. A green of one pass branch says nothing about a red of another branch, so it
closes only a red it descends from. Every other row of the caller's ledger is kept as it is.

### The removal

- The child runs in the background as its own process group, under `set -m` for that one start, and the script waits for
  it. A trapped signal is then answered at once and not after a foreground child ends.
- On INT, TERM or HUP the script sends TERM to that group and waits a bounded while, ten seconds, for it to empty.
  `run-gates.sh` reaps its own legs on TERM. Then the EXIT trap removes the copy.
- A run killed outright runs no trap. Its copy is what step 2 of the next `--at` run with the same owner line removes. A
  copy that step 2 keeps for its owner line, or that git cannot remove, is named in one `pass-legs: NOTE` line and moves no
  exit code.

A prototype of these three parts was run over a scratch repository with the real `run-gates.sh`, on 2026-12-23:

| Run | Result |
|---|---|
| Green, with the caller's tree turned red while the leg ran | exit 0, the record at the checked commit, no copy left |
| Red | exit 1, the red row in the caller's ledger, no copy left |
| The fix after it | exit 0, that row now `ok` at the fix |
| TERM while the leg slept | exit 143, no copy and no leg process left |

The prototype is no part of the tree, and the builder writes its own.

### The rule the texts state

One rule serves both kinds of pass:

> After a pass commits, start its pass legs over that commit in the background, in the run's own tree, and go on. A pass
> worktree is merged back without waiting for them. A unit that consumes from the unit under check, or declares a file
> that unit declared, waits for the verdict. A red is fixed before such a unit starts. While a pass is being built in the
> run's own tree, a red is fixed after that pass returns. Every check has returned before the closing bar.

The sentence on a pass in the run's own tree is there because the fix and the builder would share one index, and the fix
commit could take in the builder's staged files.

Beside it, once in each text: holding the dependent unit back is an instruction and no refusal, because a check killed
half way must never wedge a run. A check that returned no verdict is started again.

`nextAction` carries the rule for one pass:

| Part | Text |
|---|---|
| The command | `<passLegs> --base <passFrom> --at <sha>`, run in the background at the main loop in the run's own tree |
| No usable base | `<rev>` with today's explanation |
| No usable sha | `--at <commit>`, "the pass commit, whose sha the builder returned unusable" |
| With `passBase` | the base is `passBase`, and one more sentence merges the worktree back without waiting |
| Kept | "where that file exists", the exit status and every finding line acted on, and the `pass.fast-legs` sentence |

The worktree's path leaves the text, since the command no longer runs there. The shape tests of the base and the sha stay,
so no text a builder returned reaches the command unchecked.

| Text | Change |
|---|---|
| Protocol section 12 | "runs it before the next dispatch" becomes the rule, short |
| M6 | the pass-leg sentence takes the rule. "A pass whose check is red is not followed by another" narrows to a pass that depends on it |
| Verbs guide | "acted on first, before that re-read and the next dispatch" becomes: started first, and not waited for |
| Build Skill, step 4 of the hosted build | started in the background, with the wait only for a dependent unit |
| `help/pass-legs.md` | the second paragraph and "How to run it" |

The protocol and M6 stand close under their size caps, 68,374 and 31,744 bytes (PINNED 2026-12-23). So each edit is no
longer than the text it replaces, or the builder trims beside it in the same section.

### What it does not check

These lines join the header of `pass-legs.sh`:

- Files the commit does not hold. An ignored or untracked file of the caller's tree is absent from the copy.
- Two checks that end at the same moment. Each replaces the ledger whole, so the later rename wins and one row can be lost.
  The closing bar grades that leg again.
- A process id used again by another process. The dead run's copy then stays until that process ends.
- Whether the run of a copy it keeps for its owner line is over. A person removes that copy by hand.
- Two shells with one owner line that cannot see each other's processes, as two containers of one host can be. The process
  id alone decides there.
- That a dependent unit waited.

### Inventory

| Name | Kind | Cell | Lexicon answer |
|---|---|---|---|
| `run_copy_check` | function in `tools/run-gates/pass-legs.sh` | `sh.function` | OK |
| `remove_copy_check` | function in `tools/run-gates/pass-legs.sh`, the trap's body | `sh.function` | OK |
| `remove_dead_copies` | function in `tools/run-gates/pass-legs.sh` | `sh.function` | OK |
| `write_copy_records` | function in `tools/run-gates/pass-legs.sh` | `sh.function` | OK |
| `--at` | flag | none declared | not graded |

The answer is `python tools/lexicon/lexicon.py --suggest <name> --as sh.function`, run on 2026-12-23.

### Rollout

Live at the merge, with no switch. A run started before the merge keeps its loaded harness text, which still runs
`--base` alone and waits. That stays correct.

### Files touched (estimate)

- `tools/run-gates/pass-legs.sh`
- `tools/run-gates/run-gates.test.sh`
- `tools/run-gates/README.md`
- `tools/workflows/unattended-unit.js`
- `tools/workflows/unattended-build.test.sh`
- `tools/workflows/README.md`
- `tools/unattended/PROTOCOL.template.md`
- `memory/guides/UNATTENDED-PROTOCOL.md`
- `tools/memory-tree/BUILD-METHOD.template.md`
- `memory/guides/BUILD-METHOD.md`
- `tools/unattended/VERBS.template.md`
- `memory/guides/UNATTENDED-VERBS.md`
- `tools/roles/SKILL.template.md`
- `.claude/skills/build/SKILL.md`
- `help/pass-legs.md`
- `tools/govkit/usage.toml`
- `memory/guides/SESSION-KICKOFF.md`
- `memory/project/shell-role.txt`
- `memory/map/generated/symbols.json`

The kickoff manifest watches the build method, so its `last-audit` is stamped again. The usage row of `pass-legs.sh` gains
the flag `--at=`, and the hash of the usage comment in `help/pass-legs.md` follows. The pass commit also carries the unit's
own records, the widen records its shell files need, and the indexes the pre-commit hook asks for.

### Alternatives rejected

- **Build the next unit in its own copy, and check in the run's tree.** It is another unit's design, and the commits of
  the main loop would still move the tree under check.
- **Run the caller's `pass-legs.sh` against the copy.** The legs would grade the copy with the kits of another commit.
- **Bring every row back.** A green from one pass branch would then erase a red of another.
- **Teach `readOpenReds` and `derive_rerun` to read several ledgers.** Two readers would change where one writer can.
- **A refusal in `--dispatch` while a check is out.** A killed check would hold the run with nothing to clear it.

## 5. Production-readiness checklist

- security — Both revisions are resolved to commits before use, and a value opening with `-` is refused. The copy lies in
  the git common dir, where the two present precedents put theirs.
- perf / scale — A copy took 11 to 56 s in the concept test (PINNED 2026-12-22), beside work and no longer before it.
- error / empty / loading states — No commit, no copy and no kit in the copy each exit 2 with a named line. A child that
  wrote no record leaves the caller's as it was, and says so.
- observability — The caller's record and ledger read as if it had run the check, with the checked commit as `head`.
- risks — More work runs at once on the machine. The runner's own load handling is unchanged.
- testing — Probes over a scratch repository, and new arms in the suite that holds the pass-leg arms.
- migration — N/A: no stored shape changes. A run with no `--at` writes what it wrote.
- user docs — `help/pass-legs.md` and the run-gates README.

## 6. Acceptance criteria

The probes use a fixture repository under `%TEMP%` with a short path. It carries the run-gates kit files the suite's own
fixture copies, with `lib-attribute.sh` beside them, and a manifest of two or three fast fixture legs.

The role-gate arm of `tools/hooks/scratch-guard.js` refuses `pass-legs.sh` to every role agent, over a scratch fixture too.
So for AC1 to AC6 the pass's probe runs the argument section and the functions of `--at`, cut from the built file, with a stub
child at the checked commit. AC1 to AC6 through the whole script, with the real `run-gates.sh`, are owed to the close.

- **AC1** — When a probe runs `pass-legs.sh --base <rev> --at <rev>` and rewrites a file the legs read in the calling tree
  while they run, the `leg` lines of the caller's `gate-pass-legs.txt` equal those of a quiet run over the same commit.
  Its `head` is the checked commit.
  Red when: the legs run in the calling tree.
- **AC2** — When the checked commit holds a planted failure, `readOpenReds(gitDir, top)` of `tools/hooks/scratch-guard.js`
  for the calling tree returns that leg. It still does after one more commit there.
  Red when: the ledger rows stay in the copy.
- **AC3** — When a later `--at` run finds that leg green at a commit after the failure, `readOpenReds` returns nothing.
  When the green is found at a commit on another branch that does not hold the failure, it still returns the leg.
  Red when: a green row is never brought back, or is brought back over any red.
- **AC4** — When a run ends green, ends red, or gets `kill -TERM` while a leg sleeps, `git worktree list` names the
  calling tree alone, and no process of a fixture leg is left. When a run gets `kill -KILL`, the next `--at` run
  started after its legs have ended leaves none either.
  Red when: the trap is cut, or the sweep of dead copies is.
- **AC5** — When a probe runs `pass-legs.sh --base <rev>` alone before and after, over one fixture, the exit code, the keys
  of `gate-pass-legs.txt` and the ledger rows are equal once times and run ids are removed.
  Red when: a change acts without `--at`.
- **AC6** — When `--at` names no commit, is empty, opens with `-` or stands before `--base`, or when the commit's tree holds
  no `pass-legs.sh`, the script exits 2, starts no leg and leaves no copy. When the policy key `pass.fast-legs` reads `off`, it exits 0 and makes no copy.
  Red when: the copy is made above the switch.
- **AC7** — When a probe runs `unattended-unit.js` with a stub agent that returns a committed pass, `nextAction` holds
  `--at` with the pass commit, `in the background` and the wait of a dependent unit. It does not hold
  `before the next dispatch`. With `passBase` it names no worktree path, and merges back without waiting.
  Red when: either branch keeps a wait for the check.
- **AC8** — When `grep -c "in the background"` runs over each template and live copy of S5 and over `help/pass-legs.md`, it
  prints at least 1 for each. `grep -rn --exclude="*.test.sh" "before that worktree is merged back" tools help .claude/skills memory/guides`
  prints nothing.
  Red when: one of the texts still orders the wait.
- **AC9** — When `grep -n -A 3 "run-gates/pass-legs.sh" tools/govkit/usage.toml` runs, the row's `flags` hold `--at=`. The
  `docs` leg grades the hash in `help/pass-legs.md` against that row, and the main loop sees it at the close.
  Red when: the flag is documented and not declared.

## 7. Gates

The bar runs once, at the close. No pass runs a suite.

`memory hygiene` · `lexicon naming predicates` · `check-wiring self-test` · `kit/dogfood doc parity` · `recall floor` · `recall floor arms` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `spawn-guard self-test` · `verifier fan-out self-test` · `tier2-review self-test` · `unattended-build self-test` · `review-join self-test` · `policy fixtures` · `docs` · `run-gates canary`

New arm: tools/run-gates/run-gates.test.sh · covers AC1 AC2 AC3 AC5 AC6 · the `--at` arms in the pass-leg section: a caller's tree that turns red under a running leg, a planted red brought back, its green after the fix, and a green from another branch; staged by the child started in the calling tree, and by the ledger step cut · FLOOR_ASSERTIONS up by the arms' assertions
New arm: tools/run-gates/run-gates.test.sh · covers AC4 · no copy after a green, a red, a TERM and a KILL followed by a run; staged by the trap cut, then by the sweep cut · FLOOR_ASSERTIONS up by the arms' assertions
New arm: tools/workflows/unattended-build.test.sh · covers AC7 · the pins of the return's `nextAction`, where the ones that hold today's wording move to the new one; staged by the text at `dcfa9270` · FLOOR_ASSERTIONS up by the added assertions

## 8. Open questions

- **F1 — which green rows come back?** The brief names the red rows alone. (a) A green that closes a red the caller holds
  at the same commit or an ancestor. (b) No green.
  RESOLVED (agent, 2026-12-23, delegated): (a). Under (b) a red brought back stays open after its fix, and the record of
  that fix can never read green.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F2 — whose kit grades the copy?** (a) The copy's own. (b) The caller's.
  RESOLVED (agent, 2026-12-23, delegated): (a). A quiet run over that commit would use that commit's legs, and AC1 asks for
  its verdicts.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft, from `2026-12-23-prompt-TOOL-aCountedHours-36-brief`.
- rev-2 · 2026-12-23 · §4 The run with `--at`, The removal, The rule the texts state, What it does not check, §6 · folds five
  deviation records, with no design change:
  `2026-12-23-build-TOOL-aCountedHours-37-deviation-25` (what the pass's probe ran, and what is owed to the close),
  `2026-12-23-build-TOOL-aCountedHours-37-deviation-26` (a commit with no script is refused before a copy is made),
  `2026-12-23-build-TOOL-aCountedHours-37-deviation-43` (the sweep asks the owner line first),
  `2026-12-23-build-TOOL-aCountedHours-37-deviation-44` (a copy path taken by another run),
  `2026-12-23-build-TOOL-aCountedHours-37-deviation-45` (when a red is fixed beside a pass in the same tree).

## 10. Reuse audit

The seams are `tools/run-gates/pass-legs.sh`, extended by one argument, and the `nextAction` field of
`tools/workflows/unattended-unit.js`. The scout record `2026-12-22-build-TOOL-aCountedHours-3-reuse-scout.md` names both, the
texts that state the rule, and the four gaps this unit closes or states.

- The copy is cut and removed by `add_scratch_worktree` and `remove_scratch_worktree`, which the post-merge runner and the
  bar's attribution step already share.
- `readOpenReds` and `derive_rerun` are read as they are.
- The return's `fold` field is the precedent for work done beside the next dispatch.

Classes named by the brief: `fixed-base-assumes-one-commit-per-pass`, answered by the base the builder returned and the
commit named by `--at`; `orchestrator-hand-off-owed-a-disposition`, answered by the verdict owed before the closing bar;
`two-answers-to-one-question`, answered by one ledger. `gotchas.py --for-paths` over the touched files also selects
`inherited-env-retargets-a-check`, answered by the unset `GATE_LEGS`, and `agent-output-interpolated-into-an-instruction`,
answered by the shape tests that stay. `trapped-signal-waits-for-the-foreground-child` is answered by the background child.

Recall terms used: pass-legs nextAction passBase scratch-worktree gate-ledger readOpenReds red-fix derive_rerun detached-worktree background-check interrupted-run
