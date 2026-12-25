# TOOL-aSingleRefusal-2 — the red-fix limits are graded at the commit and at every push, and the close's bar is given the push base

**Status:** CLOSED · rev-2 · 2026-12-23 · node a · Tier-2 · base e0f261ed · streams tooling · order 2 · closes TOOL-aCountedHours-11

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-aSingleRefusal-1-concept-tests-instruments.md](../build/2026-12-23-build-TOOL-aSingleRefusal-1-concept-tests-instruments.md) | research | TOOL-aSingleRefusal-1 |
| [2026-12-23-build-TOOL-aSingleRefusal-1-research-concept-tests.md](../build/2026-12-23-build-TOOL-aSingleRefusal-1-research-concept-tests.md) | research | TOOL-aSingleRefusal-1 |
| [2026-12-23-build-TOOL-aSingleRefusal-2-deviation-1.md](../build/2026-12-23-build-TOOL-aSingleRefusal-2-deviation-1.md) | deviation | — |
| [2026-12-23-build-TOOL-aSingleRefusal-2-deviation-2.md](../build/2026-12-23-build-TOOL-aSingleRefusal-2-deviation-2.md) | deviation | — |
| [2026-12-23-build-TOOL-aSingleRefusal-2-widen-2.md](../build/2026-12-23-build-TOOL-aSingleRefusal-2-widen-2.md) | widen | — |
| [2026-12-24-build-TOOL-aSingleRefusal-1-1-acceptance-ledger.md](../build/2026-12-24-build-TOOL-aSingleRefusal-1-1-acceptance-ledger.md) | log | TOOL-aSingleRefusal-1 TOOL-aSingleRefusal-3 TOOL-aSingleRefusal-4 TOOL-aSingleRefusal-5 TOOL-aSingleRefusal-7 |
| [2026-12-24-build-TOOL-aSingleRefusal-1-agent-ledger.md](../build/2026-12-24-build-TOOL-aSingleRefusal-1-agent-ledger.md) | log | TOOL-aSingleRefusal-1 TOOL-aSingleRefusal-3 TOOL-aSingleRefusal-4 TOOL-aSingleRefusal-5 TOOL-aSingleRefusal-7 |
| [2026-12-23-prompt-TOOL-aSingleRefusal-1-brief.md](../prompts/2026-12-23-prompt-TOOL-aSingleRefusal-1-brief.md) | research | TOOL-aSingleRefusal-1 |
| [2026-12-23-prompt-TOOL-aSingleRefusal-2-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aSingleRefusal-2-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aSingleRefusal-2-2-builder.md](../prompts/2026-12-23-prompt-TOOL-aSingleRefusal-2-2-builder.md) | log | — |
| [2026-12-23-prompt-TOOL-aSingleRefusal-2-3-builder.md](../prompts/2026-12-23-prompt-TOOL-aSingleRefusal-2-3-builder.md) | log | — |
| [2026-12-24-review-TOOL-aSingleRefusal-1-closing-diff-round1.md](../reviews/2026-12-24-review-TOOL-aSingleRefusal-1-closing-diff-round1.md) | diff-review | TOOL-aSingleRefusal-1 |

<!-- /gen:spec-records -->

## 1. Goal

A red-fix commit over one of the four limits is refused before it is published, because no waiver excuses it afterwards. The
close's bar grades the range the push will grade, so a green close means what the push means.

## 2. Scope (IN)

- **S1** — `routed_commits.py --red-fix-message` also grades the four limits over the commit being made, whether or not the
  message names a unit. Observed by AC1 and AC2.
- **S2** — Its limit findings and its trailer finding print in one run, and any of them makes the exit 1. Observed by AC1.
- **S3** — A limit refusal at the commit names the way to make an earlier commit smaller. Observed by AC1.
- **S4** — `.githooks/commit-msg` changes in the comments that say the limits are not checked, and nowhere else. Observed by
  AC3.
- **S5** — `.githooks/pre-push` grades each `Red-fix:` commit the push would publish for the first time, on every ref and
  before any bar, and refuses the push over a limit. Observed by AC4.
- **S6** — A push with no such commit starts no python for this check, and a commit that cannot be graded is one printed line
  and no refusal. Observed by AC5.
- **S7** — The close's bar receives `GATE_PUSH_BASE` in the `in-place` arm alone, by one line of
  `tools/unattended/unattended.sh`. Observed by AC6 and AC7.
- **S8** — The help page, the kit README and the module's docstring say where the limits are graded. Observed by AC8.

## 3. Non-goals (OUT)

- Any change to the four limits, to `check_red_fix_limits`, or to who may waive a finding.
- `tools/push-main.sh`, and a second line of `tools/unattended/unattended.sh`.
- The push base for a `primary` close. That close runs before the kit versions are minted.
- A second kit lookup beside the hook's own tree. A kit that does not resolve in the pushing tree is one printed line.
- The lane key `bar.inline-red-fixes`, which neither hook reads for the limits. The bar's limits pass does not read it either.
- A suite run whole. Each new arm runs by itself.

### Edges

none

## 4. Design

### Current code

| Fact | Where |
|---|---|
| One predicate answers the four limits for a list of commits | `tools/memory-tree/routed_commits.py#check_red_fix_limits` |
| `--red-fix-limits <rev>` asks it of one commit and reads no waiver | `tools/memory-tree/routed_commits.py@34ef7a82:2314` |
| `--red-fix-message` returns early where the message names a unit, and never asks for the limits | `tools/memory-tree/routed_commits.py@34ef7a82:2336` |
| The pushed range is graded with no waiver, and the history with one | `tools/memory-tree/routed_commits.py@34ef7a82:809` |
| The hook runs the verb where the message holds a `Red-fix:` line and no merge is pending | `.githooks/commit-msg@0094e136:172` |
| The secret scan runs over every pushed ref, before any bar decision | `.githooks/pre-push@529c110c:1009` |
| The close hands its bar `GATE_ATTRIBUTE`, the tip the remote advertised, and no push base | `tools/unattended/unattended.sh@ad830ba9:16580` |
| The `in-place` arm calls `check_inplace_preconditions` before its bar | `tools/unattended/unattended.sh@ad830ba9:16600` |

### At the commit

In the `--red-fix-message` arm, after the conf is read and before the message's unit ids are:

1. `git write-tree` under the handed index gives the tree of the commit being made.
2. `git commit-tree` parents it on `HEAD` alone. The object belongs to no ref.
3. `check_red_fix_limits` grades that one commit.
4. Each finding prints as one line, and the arm goes on to the trailer questions as today.

```text
routed-commits FAILED — this Red-fix commit is outside the inline lane's limits: L1 size: 4 path(s), 4 line(s); the bound is 3 and 69
routed-commits: the limits read what this commit adds to HEAD; to make an earlier commit smaller, run `git reset --soft HEAD~1` and commit again
```

Each exit of the arm that is 0 today is 1 where a limit was found. A message with no trailer in its final block still
leaves first, before any of this. A git call that fails is a refusal at exit 2, which the hook prints and lets through.
A repository with no commit ends that way, as before this unit: the arm reads the tree of `HEAD` to check the conf first.

No hook is told of an amend, so an amend is graded by what it adds to `HEAD`. An amend that adds a little to an oversized
commit passes here and is refused at the push. An amend that takes much away can be refused here, although the result would
be inside the limits. The second line above is the way out of that case.

### At the push

The block stands after the secret scan and before the straggler layer. `--decide` skips it, as it skips the scan.

1. The local tips of `push_refs`, less the deletions, go to one `git log --stdin --no-merges --format=%H -i -E
   --grep='^red-fix[[:space:]]*:' --not --remotes`. Its answer is the red-fix commits that no remote-tracking ref reaches.
2. An empty answer ends the block. No python has started for it.
3. The python and the kit resolve as the scan's do: `_rg_py`, else `resolve_python`, then `resolve_kit_dir` for
   `routed_commits.py` under the pushing tree.
4. `--red-fix-limits <sha>` runs once for each commit.

| Exit | What the hook does |
|---|---|
| 0 | nothing |
| 1 | prints the findings, and refuses once every commit is graded |
| other | prints one line saying that the limits were not checked for this commit, and that the bar still grades it |

The refusal is one `pre-push: REFUSING` line, with `write_refusal red-fix-limits` for the lander and the run log. The token
pairs with no run-log decision, as `secret-value` does not. A `git log` that fails, a missing python and a missing kit are
each one line, and the push goes on.

Probed with git 2.56.1 on 2026-12-23: the listing gives two unpublished fixes, nothing once they are pushed, the new commit
after an amend, and nothing for an empty standard input or a blob. A sha git does not hold exits 128. The prototype hid that
exit, and the block must read it.

### At the close

One line in the `in-place` arm, directly after `check_inplace_preconditions`:

```bash
          [ -n "$_gr" ] && _genv+=(GATE_PUSH_BASE="$_gr")
```

`_gr` is the value `GATE_ATTRIBUTE` carries. The range the routed-commits leg then grades reads no waiver. Other readers
see the variable in that bar too:

| Reader | What it does with the base |
|---|---|
| The verdict epoch, the kit epoch and the step gate | fail a kit move that no version dates. The prepared merge is minted, so they pass as at the push |
| `tools/unattended/lib-unattended.sh#read_advertised_head` | where the remote moved during the bar, grades the whole history, never less |
| `tools/run-gates/run-gates.sh` | takes the base into the reuse key of a leg that declares one |

A `primary` close runs before the lander mints. With the base, the version legs would red every build that changes a kit, so
that arm stays as it is.

### What it does not check

- A commit published where this clone has no remote-tracking ref is graded as new.
- A red-fix line in the body and not in the trailer block is found by the listing. The verb then answers exit 2, and the push
  goes on.
- A merge's own content, as in the bar.
- A push with `--no-verify`.
- A `primary` close still meets the range for the first time at its push.

### Inventory

| Name | Kind | Cell |
|---|---|---|
| `red-fix-limits` | refusal token of `.githooks/pre-push` | none declared |

No function is minted in product code. The block's shell variables take the prefix `_rl_`, which no cell grades.

### Rollout

Live at the merge, with no switch, since a push already refuses the same commits at its bar. None of the last 40 red-fix
commits is over a limit (PINNED 2026-12-23). `.githooks/pre-push` ships to other repositories, where an older memory-tree kit
does not know the verb and answers exit 2. That is one printed line there.

The unit moves the memory-tree, unattended and push-main kits. The lander mints their versions, so this unit owes none.

### Files touched (estimate)

- `tools/memory-tree/routed_commits.py`
- `tools/memory-tree/README.md`
- `.githooks/commit-msg`
- `.githooks/pre-push`
- `.githooks/pre-push.test.sh`
- `tools/unattended/unattended.sh`
- `tools/unattended/unattended.test.sh`
- `help/red-fix-lane.md`
- `memory/project/shell-role.txt`

`memory/project/shell-role.txt` takes the grown rows of the four shell files that gain code lines, through
`ratchet.py widen`, whose record is `2026-12-23-build-TOOL-aSingleRefusal-2-widen-2`. `.githooks/commit-msg` gains none.
`tools/unattended/unattended.test.sh` also raises its two floors, `FLOOR_ASSERTIONS` and `FLOOR_SHARD_7`. No suite gains a
function, so neither `memory/project/code-purpose-pending.txt` nor `memory/map/generated/symbols.json` moves.

### Alternatives rejected

- **The commit check alone.** No commit hook is told of an amend, a rebase or a cherry-pick.
- **The push check alone.** The author would learn of the limit after the commit and its record are written.
- **The base for every close.** It reds a `primary` close over any kit change, as the concept test found.
- **Grade an amend against the parent of `HEAD`.** A fresh commit cannot be told from an amend, so one of the two would be
  graded wrong either way.

## 5. Production-readiness checklist

- security — The unit only adds refusals. A hook that cannot grade says so, and the bar still does.
- perf / scale — A commit with no `Red-fix:` line and a push with no unpublished red-fix commit start no python for this. The
  check took about 5 s at a commit and 4 s at a push (PINNED 2026-12-23, node a). The push runs the verb once for each fix
  it publishes.
- error / empty / loading states — An unborn `HEAD`, an empty push, a deletion, a missing kit and a failed listing are each
  named in section 4.
- observability — Each finding names its limit and figures. The refusal token reaches the lander and the run log.
- risks — An amend that shrinks a commit can be refused, and the message gives the way out. A leg that reads the base may
  answer more strictly at the close, which is the aim.
- testing — Direct runs of the verb, pushes in a scratch clone, and new arms in three suites.
- migration — N/A: no stored shape changes, and reverting the commit restores the old answers.
- user docs — `help/red-fix-lane.md`.

## 6. Acceptance criteria

The scratch clone holds the changed hooks and kits in its own tree, with a bare repository as its remote. A `primary` or
`in-place` close is observed over the fixtures of the driver's suite.

- **AC1** — When `routed_commits.py --red-fix-message <file>` runs over an index that changes four product paths, with a
  trailer that names no leg, it exits 1. It prints the `L1 size` finding, the line that names `git reset --soft`, and the
  trailer finding. With a message that names a unit it still exits 1 on the limit.
  Red when: the early return for a unit id stands before the limits, or the first finding ends the run.
- **AC2** — When the verb runs over an index inside all four limits, its output and exit are what they were at `e0f261ed`.
  With `GIT_INDEX_FILE` naming an index that holds the four paths while the real one does not, it exits 1.
  Red when: the tree is written from the real index, or a clean fix is refused.
- **AC3** — When `git commit` makes the commit of AC1 in the scratch clone, it is refused, and `git rev-parse HEAD` is
  unchanged. `git diff e0f261ed -- .githooks/commit-msg` shows changed lines that open with `#` alone.
  Red when: the hook lets exit 1 through, or a line of its code moved.
- **AC4** — When a red-fix commit over a limit is made with `git commit --no-verify` and pushed to a branch, `git push` is
  refused, the output names the limit, and `git ls-remote` shows the branch absent. The same holds for one made by
  `git commit --amend --no-verify`, and for one below the pushed tip.
  Red when: the check reads the default branch alone, or the tip alone.
- **AC5** — When a branch with no red-fix commit is pushed, a tracing `python` first on `PATH` shows no start of
  `routed_commits.py`. A deletion prints nothing of this check. With the kit gone from the clone, and with a stand-in verb
  that exits 2, the push of AC4 lands and prints one line that says the limits were not checked.
  Red when: the kit is resolved before the listing, or a grader that cannot run refuses the push.
- **AC6** — When the driver closes a fixture build under `LANDER_MODE="in-place"`, its stub bar records `GATE_PUSH_BASE` as
  the tip the remote advertises. Under `primary` it records the variable as unset.
  `git diff --stat 2199c446 -- tools/unattended/unattended.sh` shows one line added. This build started at that commit.
  Red when: the line stands beside `GATE_ATTRIBUTE`, above the fork between the two arms.
- **AC7** — When `routed_commits.py` runs over this tree with `GATE_PUSH_BASE` set to the parent of `e5b59e23`, a published
  fix that `ROUTED_COMMIT_WAIVED` excuses, it exits 1 and names that commit with its limit. With the variable unset it
  exits 0.
  Red when: the range reads the waiver.
- **AC8** — When `grep -c "nor the limits" tools/memory-tree/README.md` and
  `grep -c "the four limits, and a merge's message" .githooks/commit-msg` run, each prints 0. `help/red-fix-lane.md` says
  that the commit and the push both refuse a fix over a limit, and shows the line of section 4 that names the reset.
  Red when: a text still sends the limits to the push alone.

## 7. Gates

The bar runs once, at the end of the build. The pass legs run after this unit. No suite runs whole.

`memory hygiene` · `lexicon naming predicates` · `codebase-map coverage + freshness` · `routed commits name a specced unit` · `routed-commits selftest` · `pre-push self-test` · `govkit selftest` · `run-gates gov canary` · `measure-legs selftest` · `policy fixtures` · `scratch-guard self-test` · `tier2-review self-test` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `recall floor` · `recall floor arms`

New arm: tools/memory-tree/routed_commits.py · covers AC1 AC2 · in `--selftest`, beside the message arms: four paths with and without a unit id, both findings in one run, a clean fix, and an index named by the environment; staged by the limits cut from the arm, and by the tree written with no index · none
New arm: .githooks/pre-push.test.sh · covers AC4 AC5 · a branch push over a limit, one below the tip, a clean push, a deletion, and a verb that exits 2; staged by the block cut, and by the listing limited to the default branch · none
New arm: tools/unattended/unattended.test.sh · covers AC6 · the stub bar of the in-place fixture records `GATE_PUSH_BASE`, read after one close in each mode; staged by the line cut, and by the line moved above the fork · FLOOR_ASSERTIONS and FLOOR_SHARD_7, each up by the two added assertions

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft, from `2026-12-23-prompt-TOOL-aSingleRefusal-1-brief`.
- rev-2 · 2026-12-23 · §4 At the commit, Files touched · AC6 · §7 · folds two deviation records, with no design change:
  `2026-12-23-build-TOOL-aSingleRefusal-2-deviation-1` (a first commit is not graded by the message arm) and
  `2026-12-23-build-TOOL-aSingleRefusal-2-deviation-2` (the driver's one added line is measured from where this build
  started). Files touched and the driver suite's two floors read as the build commit `8ae471a99d` left them.

## 10. Reuse audit

No scout record of this build exists. The seams were read in the code:

- `check_red_fix_limits` and the `--red-fix-limits` verb of `TOOL-aNimbleMend-10`, both unchanged.
- The `--red-fix-message` arm of `TOOL-dEarlyVerdict-1`, whose handed index and exits the unit extends.
- The secret scan's block in `.githooks/pre-push`, for its place, its python and its kit lookup.
- `_genv` in the `gates-green` arm of `dod_met`, for the close.

No existing seam fits the listing of unpublished red-fix commits: the scan lists every pushed commit inside its own python,
and this check must start none for an ordinary push.

`gotchas.py --for-paths` over the touched files selects `commit-time-diff-blind-to-amend`, answered by the push half and by
AC4. It selects `decision-re-derived-by-a-second-process`, answered by the one predicate and by the base that is the value
`GATE_ATTRIBUTE` holds. It selects `a-runner-knob-owes-a-push-class`: `GATE_PUSH_BASE` is an old knob, and no new one is
minted. It selects `fixture-passes-by-finding-nothing`, answered by the clean push and the refused push of one arm.

Recall terms used: pre-commit next-index partial-commit write-staged staged-render check-9 red-fix-limits red-fix-message GATE_PUSH_BASE GATE_ATTRIBUTE in-place-close commit-msg refusal-list
