# TOOL-aQueuedLanding-3 — the carry check reads a build's own merge of the default branch by its first parent

**Status:** CLOSED · rev-2 · 2026-12-24 · node a · Tier-1 · base e0f261ed · streams tooling · order 2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-aQueuedLanding-1-research-concept-test.md](../build/2026-12-23-build-TOOL-aQueuedLanding-1-research-concept-test.md) | research | TOOL-aQueuedLanding-1 TOOL-aQueuedLanding-2 |
| [2026-12-23-build-TOOL-aQueuedLanding-1-reuse-scout.md](../build/2026-12-23-build-TOOL-aQueuedLanding-1-reuse-scout.md) | research | TOOL-aQueuedLanding-1 TOOL-aQueuedLanding-2 |
| [2026-12-23-build-TOOL-aQueuedLanding-3-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-aQueuedLanding-3-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-aQueuedLanding-3-deviation-10.md](../build/2026-12-23-build-TOOL-aQueuedLanding-3-deviation-10.md) | deviation | — |
| [2026-12-23-build-TOOL-aQueuedLanding-3-deviation-11.md](../build/2026-12-23-build-TOOL-aQueuedLanding-3-deviation-11.md) | deviation | — |
| [2026-12-23-build-TOOL-aQueuedLanding-3-deviation-8.md](../build/2026-12-23-build-TOOL-aQueuedLanding-3-deviation-8.md) | deviation | — |
| [2026-12-23-build-TOOL-aQueuedLanding-3-deviation-9.md](../build/2026-12-23-build-TOOL-aQueuedLanding-3-deviation-9.md) | deviation | — |
| [2026-12-23-build-TOOL-aQueuedLanding-3-widen-3.md](../build/2026-12-23-build-TOOL-aQueuedLanding-3-widen-3.md) | widen | — |
| [2026-12-23-build-TOOL-aQueuedLanding-3-widen-4.md](../build/2026-12-23-build-TOOL-aQueuedLanding-3-widen-4.md) | widen | — |
| [2026-12-23-prompt-TOOL-aQueuedLanding-1-brief.md](../prompts/2026-12-23-prompt-TOOL-aQueuedLanding-1-brief.md) | research | TOOL-aQueuedLanding-1 TOOL-aQueuedLanding-2 |
| [2026-12-23-prompt-TOOL-aQueuedLanding-3-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aQueuedLanding-3-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aQueuedLanding-3-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-aQueuedLanding-3-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aQueuedLanding-3-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aQueuedLanding-3-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aQueuedLanding-3-4-builder.md](../prompts/2026-12-23-prompt-TOOL-aQueuedLanding-3-4-builder.md) | log | — |
| [2026-12-23-prompt-TOOL-aQueuedLanding-3-5-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aQueuedLanding-3-5-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aQueuedLanding-3-6-builder.md](../prompts/2026-12-23-prompt-TOOL-aQueuedLanding-3-6-builder.md) | log | — |
| [2026-12-24-prompt-TOOL-aQueuedLanding-1-fold.md](../prompts/2026-12-24-prompt-TOOL-aQueuedLanding-1-fold.md) | research | TOOL-aQueuedLanding-1 TOOL-aQueuedLanding-2 |
| [2026-12-23-review-TOOL-aQueuedLanding-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-aQueuedLanding-1-diff-review-round1.md) | diff-review | TOOL-aQueuedLanding-1 TOOL-aQueuedLanding-2 |
| [2026-12-24-review-TOOL-aQueuedLanding-1-diff-review-round2.md](../reviews/2026-12-24-review-TOOL-aQueuedLanding-1-diff-review-round2.md) | diff-review | TOOL-aQueuedLanding-1 TOOL-aQueuedLanding-2 |

<!-- /gen:spec-records -->

## 1. Goal

`push-main.sh --carry` and `--land` stop calling a build's own merge of the default branch FOREIGN when
nothing in that merge names a build and its tree is the one git itself makes. The refusal of another build's
commit stays whole.

The observed case is `0ca044ccbe`, a merge of origin/main made by build aCountedHours. Its first parent
`daba964720` claims that build at its head. Its second parent `dcfa9270` was a tip of origin/main. Its
subject claims no build and its combined diff touches no build folder, so the answer today is `unknown`.

## 2. Scope (IN)

- **S1** — `tools/push-main.sh#resolve_commit_build` takes the advertised tip as a third argument.
  Where its answer would be `unknown`, it applies the rule of §4. Observed by AC1, AC2 and AC3.
- **S2** — Every case in §4's table keeps its refusal. Observed by AC4, AC5, AC6, AC7, AC8 and AC9, and P7 by
  the arms F7p to F7r of §6.
- **S3** — `tools/push-main.sh#check_carry_set` passes the tip it was given, so `--carry` and `--land`
  get the rule through the one call they share. Observed by AC1.
- **S4** — The comment above `resolve_commit_build` states the rule and what it does not check.
  NOT OBSERVED: a comment changes no behaviour, and the diff review reads it.
- **S5** — The landing page under `help/` says how `--carry` decides whose commit a merge is.
  Observed by AC10.

## 3. Non-goals (OUT)

- No change to how folders or subject claims decide. They still answer first.
- No change to `tools/push-main.sh#derive_carry_set`, to the printed line or to any exit code.
- No switch and no new flag.
- No admission of a merge of this build's own unlanded side branch. It stays `unknown`, as today.
- No edit to `.githooks/pre-push`, to `tools/unattended/unattended.sh` or to another build's folder.

## 4. Design

The rule replaces the last line of `resolve_commit_build`, the one that prints `unknown`. The build of a
commit is its first parent's, by the same function, when all four of these hold:

1. The commit has exactly two parents.
2. Its first parent is outside the advertised tip.
3. Its second parent is an ancestor of the advertised tip.
4. Its tree equals the one `git merge-tree --write-tree` prints for the two parents with exit 0.

Such a merge brings in no commit the remote does not already hold, and no content that a hand decided. An
octopus, a conflict, any other exit and any other tree answer `unknown`.

```bash
  set -- "$1" "$2" "$3" $(git rev-parse "$1^@" 2>/dev/null)   # $4 the first parent, $5 the second
  if [ "$#" = 5 ] && [ -n "$(git rev-list -n 1 "$4" --not "$3" 2>/dev/null)" ] \
    && git merge-base --is-ancestor "$5" "$3" 2>/dev/null \
    && clean=$(git merge-tree --write-tree "$4" "$5" 2>/dev/null) \
    && [ "${clean%%$'\n'*}" = "$(git rev-parse "$1^{tree}" 2>/dev/null)" ]; then
    resolve_commit_build "$4" "$2" "$3"
    return
  fi
  printf 'unknown\n'
```

`clean` joins the function's `local` line. A git read that fails leaves the answer `unknown`, in every test. So
does a git that has no `merge-tree --write-tree`.

**A chain of such merges ends.** Each step moves to a parent, and history has no cycle. The walk goes on
only from a merge outside the tip, so it takes at most one step per merge the push would publish. It stops at
the first commit that a folder or a claim answers for, or at one the rule does not cover.

**Condition 2 is an addition to section 3 of the design record**, which asks only that every parent after the
first is an ancestor of the tip. Without condition 2, a merge made on a commit of this build that has already landed
reads as this build's. Any session can start from a landed commit, so that parent says nothing about who made the
merge. A probe of the record's rule on 2026-12-23 admitted such a merge, and condition 2 refused it.

**Condition 4 is an addition too, from the closing review.** The folder read runs `git show` on the merge, which
omits every path equal to one parent. So a merge that puts another build's landed files back shows no folder, and
without condition 4 it reads as this build's. Condition 1 follows from it, since `git merge-tree` takes two parents.

### The cases that must stay FOREIGN

| Case | Merge | Answer | What refuses it |
|---|---|---|---|
| P1 | the second parent is another build's unlanded branch | `unknown` | condition 3 |
| P2 | an octopus whose third parent is such a branch, its second being the tip | `unknown` | condition 1, as for every octopus |
| P3 | its own conflict resolution edits another build's folder | that build | the folder read, which runs first |
| P4 | the first parent is itself unknown | `unknown` | the recursion's own answer |
| P5 | the first parent is another build's | that build | the recursion's own answer |
| P6 | the first parent has already landed | `unknown` | condition 2 |
| P7 | its tree is not git's own: `-s ours`, or a landed file put back, inside another build's folder or outside every one | `unknown` | condition 4 |

**Not checked:** who typed the merge. A merge another session makes on this build's unlanded commit reads as
this build's. The tree of a merge that a folder or a claim answered for is not checked either. Such a merge can
revert another build's landed file and still read as this build's.

### Order

`TOOL-aQueuedLanding-1` edits `tools/push-main.sh` and its suite too, and builds first. This unit builds on
the result. The two touch no common function, and unit 1's ticket is not needed here.

### Files touched (estimate)

- `tools/push-main.sh`
- `tools/push-main.test.sh`
- `help/landing.md`
- `memory/project/shell-role.txt`, the rows of the lander and its suite, with this unit's two widen records
- `memory/map/generated/symbols.json`, which the suite's new functions move
- `memory/gotchas/a-combined-diff-read-as-what-a-merge-changed.md`
- `memory/gotchas/INDEX.md`
- `memory/map/features/push-main.md`, which claims the class
- the rest of the regenerated codebase map

The commits also hold the build's regenerated index, this unit's records and its prompts. The commit hook refuses a
stale map or index, and a class that no dossier claims.

`TOOL-aQueuedLanding-1` creates `help/landing.md` and its row in `help/README.md` (its S11). This unit adds one
short section to the page.

## 5. Acceptance criteria

**The fixture of AC1 and AC3 to AC9** is a scratch repository with a scratch bare remote. Commit X has the subject
`TOOL-tFix-1: landed`. Two more commits follow it, and the remote's `main` is the second, R. Local `main` is then
reset to X, and each criterion builds its merge there. A run branch off R merges local `main`, and
`bash <this worktree>/tools/push-main.sh --carry --slug tFix` runs on it. Each criterion reads the merge's own
`carry` line, since another build's side commits print FOREIGN lines of their own. "Own commit" means one
with the subject `TOOL-tFix-2: own`. No merge subject names a build.

- **AC1** — When `--carry` runs over a merge of an own commit with R, the line names `tFix` without
  `FOREIGN` and the exit is 0. At the base it prints `unknown` and `FOREIGN` and exits 1.
  Red when: the rule is absent, or `check_carry_set` does not pass the tip.
  cost: all eight fixture cases take about two minutes on node a, PINNED 2026-12-23.
- **AC2** — When the command below runs in this repository, `resolve_commit_build` prints `aCountedHours` for
  `0ca044ccbe`. At the base it prints `unknown`.
  Red when: the rule does not cover the merge that raised the alarm.

  ```bash
  bash -c 'SLUG=aCountedHours; load_slug_class(){ SLUG_CLASS="[a-z][A-Za-z]+"; }
    eval "$(sed -n "/^resolve_commit_build()/,/^}/p" tools/push-main.sh)"
    resolve_commit_build 0ca044ccbe memory dcfa9270'
  ```

- **AC3** — When `--carry` runs over an own commit merged with R's parent and then with R, both merges' lines
  name `tFix` and the exit is 0.
  Red when: the rule reads one parent deep and does not recurse.
- **AC4** — P1: when `--carry` runs over an own commit merged with an unlanded `TOOL-zOther-1:` commit, the
  merge's line says `unknown` and `FOREIGN`, and the exit is 1.
  Red when: the ancestor test of the second parent is removed.
- **AC5** — P2: when `--carry` runs over an octopus merge of an own commit with R and then that `TOOL-zOther-1:`
  commit, the merge's line says `unknown` and `FOREIGN`, and the exit is 1.
  Red when: the rule takes a merge of more than two parents.
- **AC6** — P3: when `--carry` runs over a merge of an own commit with R whose merge commit itself adds
  a backlog file in the folder of build `zOther`, the line names `zOther` and says `FOREIGN`, and the exit is 1.
  Red when: the folder read is removed. Condition 4 alone refuses this merge, but as `unknown`.
- **AC7** — P4: when `--carry` runs over a merge with R whose first parent has the subject `a loose commit` and
  touches no build folder, the merge's line says `unknown` and `FOREIGN`, and the exit is 1.
  Red when: an unknown first parent is read as the build given by `--slug`.
- **AC8** — P5: when `--carry` runs over a merge with R whose first parent is a `TOOL-zOther-2:` commit, the
  merge's line names `zOther` and says `FOREIGN`, and the exit is 1.
  Red when: the rule prints the build given by `--slug` instead of asking for the first parent's.
- **AC9** — P6: when `--carry` runs over a plain `--no-ff` merge of X itself with R, the line says `unknown` and
  `FOREIGN`, and the exit is 1. The merge adds no file, so condition 2 alone refuses it.
  Red when: condition 2 is removed.
- **AC10** — When `grep -n -e '--carry'` runs over the landing page of §4, it finds the section, and the section
  states the four conditions and that anything else unnamed stays FOREIGN.
  Red when: the behaviour lands and the page does not describe it.

## 6. Gates

`push-main self-test` · `record door fixtures` · `docs` · `help page commands` · `lexicon naming predicates`

`record door fixtures` is the one unbroad leg guarded by `tools/push-main.sh`. The help section shows its
command inline, not in a fenced block, so `help page commands` has nothing of it to run.

The builder runs no suite. `push-main self-test` is owed, and starts only on the owner's typed opt-in. Its new
arms sit after F7g and use that block's fixture. F7h to F7o start from `$ownc`, this build's commit that case 14
landed. `origin/main^2` and then `origin/main` are the two merges of the chain arm. F7p to F7r start at the first
of two versions that another build landed. Each refusal arm is seen red on a lander copy with its break staged.
`FLOOR_ASSERTIONS` rises by eight for F7h to F7o, and by three for F7p to F7r.

New arm: tools/push-main.test.sh · covers AC1 · F7h, red on the base lander, then `--land` publishes the merge · FLOOR_ASSERTIONS +1
New arm: tools/push-main.test.sh · covers AC3 · F7i, a rule that does not recurse · FLOOR_ASSERTIONS +1
New arm: tools/push-main.test.sh · covers AC4 · F7j, the ancestor test of the second parent removed · FLOOR_ASSERTIONS +1
New arm: tools/push-main.test.sh · covers AC5 · F7k, the rule taking two parents or more · FLOOR_ASSERTIONS +1
New arm: tools/push-main.test.sh · covers AC6 · F7l, the folder read removed · FLOOR_ASSERTIONS +1
New arm: tools/push-main.test.sh · covers AC7 · F7m, an unknown first parent read as `--slug` · FLOOR_ASSERTIONS +1
New arm: tools/push-main.test.sh · covers AC8 · F7n, the rule printing `--slug` for any first parent · FLOOR_ASSERTIONS +1
New arm: tools/push-main.test.sh · covers AC9 · F7o, condition 2 removed · FLOOR_ASSERTIONS +1
New arm: tools/push-main.test.sh · covers none · F7p, another build's folder put back, condition 4 removed · FLOOR_ASSERTIONS +1
New arm: tools/push-main.test.sh · covers none · F7q, a merge with `-s ours`, condition 4 removed · FLOOR_ASSERTIONS +1
New arm: tools/push-main.test.sh · covers none · F7r, a clean merge amended to put back a file outside every build folder, condition 4 removed · FLOOR_ASSERTIONS +1

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-23 · initial draft.
- rev-2 · 2026-12-24 · §1 · S2 · §4 · AC4 · AC5 · AC6 · AC9 · AC10 · §6 · fold: a merge is its first parent's only
  where it has two parents and its tree is git's own merge of them, the arms and their breaks follow that check, and
  the files touched are the built ones, per
  2026-12-23-build-TOOL-aQueuedLanding-3-deviation-8,
  2026-12-23-build-TOOL-aQueuedLanding-3-deviation-9,
  2026-12-23-build-TOOL-aQueuedLanding-3-deviation-10,
  2026-12-23-build-TOOL-aQueuedLanding-3-deviation-11.

## 9. Reuse audit

The seam is `tools/push-main.sh#resolve_commit_build`, extended in place. `check_carry_set` is its one caller,
and both flags reach it there. The reuse scout's record, `2026-12-23-build-TOOL-aQueuedLanding-1-reuse-scout.md`,
names the seam of unit 1 and has no row for this unit.

Recall terms used: `resolve_commit_build`, `check_carry_set`, `derive_carry_set`, `FOREIGN`, `unknown`, `--carry`
