# TOOL-aSingleRefusal-5 — a render never writes into a foreign index, and a limits check that crashes refuses the push

**Status:** CLOSED · rev-2 · 2026-12-24 · node a · Tier-2 · base aa826102 · streams tooling · order 5

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-24-build-TOOL-aSingleRefusal-1-1-acceptance-ledger.md](../build/2026-12-24-build-TOOL-aSingleRefusal-1-1-acceptance-ledger.md) | log | TOOL-aSingleRefusal-1 TOOL-aSingleRefusal-2 TOOL-aSingleRefusal-3 TOOL-aSingleRefusal-4 TOOL-aSingleRefusal-7 |
| [2026-12-24-build-TOOL-aSingleRefusal-1-agent-ledger.md](../build/2026-12-24-build-TOOL-aSingleRefusal-1-agent-ledger.md) | log | TOOL-aSingleRefusal-1 TOOL-aSingleRefusal-2 TOOL-aSingleRefusal-3 TOOL-aSingleRefusal-4 TOOL-aSingleRefusal-7 |
| [2026-12-24-build-TOOL-aSingleRefusal-5-deviation-1.md](../build/2026-12-24-build-TOOL-aSingleRefusal-5-deviation-1.md) | deviation | — |
| [2026-12-24-build-TOOL-aSingleRefusal-5-deviation-2.md](../build/2026-12-24-build-TOOL-aSingleRefusal-5-deviation-2.md) | deviation | — |
| [2026-12-24-build-TOOL-aSingleRefusal-5-widen-5.md](../build/2026-12-24-build-TOOL-aSingleRefusal-5-widen-5.md) | widen | — |
| [2026-12-24-prompt-TOOL-aSingleRefusal-5-1-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-aSingleRefusal-5-1-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aSingleRefusal-5-2-builder.md](../prompts/2026-12-24-prompt-TOOL-aSingleRefusal-5-2-builder.md) | log | — |
| [2026-12-24-review-TOOL-aSingleRefusal-5-closing-diff-round3.md](../reviews/2026-12-24-review-TOOL-aSingleRefusal-5-closing-diff-round3.md) | diff-review | — |

<!-- /gen:spec-records -->

## 1. Goal

A render of the commit hook writes into this repository's own index or into none. A limits check that cannot decide stops
the push, and no line of the hook promises a bar that may not run.

This answers H1 (id 4) and H2 (ids 1, 5, 7 and 13) of
`2026-12-24-review-TOOL-aSingleRefusal-3-closing-diff-round2`.

## 2. Scope (IN)

- **S1** — `check_staged_write` asks git for the repository's own index with no `GIT_INDEX_FILE` in the environment, so
  `GOV_HOOK_INDEX` no longer makes the handed index its own answer. Observed by AC1.
- **S2** — `write_commit_render` declines by name, before the renderer starts, where the commit does not write this
  repository's own index. Observed by AC2 and AC3.
- **S3** — `.githooks/pre-push` refuses, as `red-fix-limits-unjudged`, where the limits check ends with any exit but 0 and 2
  and prints no finding line. Observed by AC4.
- **S4** — A push that holds both a breach and a commit that could not be judged prints both reasons, and `red-fix-limits` is
  the name written. Observed by AC4.
- **S5** — Exit 2, a missing kit or python and a failed listing still print one line and let the push go on. The line says
  that only a push to the default branch has a bar that grades the commit. Observed by AC5.
- **S6** — The run-log suite's table of exits declares both refusals of the limits check. Observed by AC6.
- **S7** — The hook's block comment and `help/red-fix-lane.md` say the same. Observed by AC6.

## 3. Non-goals (OUT)

- M1, M2, M3 and L1 of that review. They wait until after the push.
- `.githooks/commit-msg`, and any change to the four limits.
- A refusal on exit 2. A `Red-fix:` line outside the trailer block and an older kit both end there, and both are ordinary.
- An edit of spec 4. It is CLOSED, and section 4 names what this unit supersedes there.
- The two other gaps of the table in S6, one for `secret-value` and one in the count of `bar-refused`. Other builds left
  them.
- A suite run whole. Each arm runs by itself.

### Edges

none

## 4. Design

### Current code

| Fact | Where |
|---|---|
| The guard asks for the own index under an environment that keeps the handed one | `tools/memory-tree/gen_build_index.py@99e40ce4:1400` |
| The map's render, and the index's for a commit given paths, never compare the two | `.githooks/pre-commit@de313f0f:341` |
| The hook has unset `GIT_INDEX_FILE` before that line, so `$own` there is the repository's own index | `.githooks/pre-commit@de313f0f:68` |
| Any exit but 0, and no finding line, lets the push go on | `.githooks/pre-push@093646aa:1067` |
| A refusal is a name and a message in one file, and the name is free text to the lander | `.githooks/pre-push@093646aa:513` |

### H1, the two guards

In `check_staged_write`, the `rev-parse` runs under `env` less `GIT_INDEX_FILE`. The later line that puts the handed index
back into `env` stays, for the listing of unstaged inputs. No other code of that file changes.

In `write_commit_render`, directly after `own` is known:

```bash
  if [ -n "$partial" ]; then [ -e "$own.lock" ]; else [ -z "$hook_index" ] || [ "$hook_index" -ef "$own" ] || [ "$hook_index" -ef "$own.lock" ]; fi ||
    { render_why+="this commit does not write the repository's own index $own; git handed the hook $hook_index"; return 1; }
```

| Form | What git hands over | Result |
|---|---|---|
| plain | the own index, or its relative spelling, which the hook has made absolute | renders |
| `-a` | `$own.lock` | renders |
| given paths | `next-index-<pid>.lock`, while git holds `$own.lock` | renders |
| plain or `-a`, the user's `GIT_INDEX_FILE` foreign | the foreign index or its lock | declines |
| given paths, the user's `GIT_INDEX_FILE` foreign | a `next-index` in this git folder, while git holds the lock of the foreign index | declines |

The last row is a case the review did not name, and the first half of the line covers it. Today the hook stages into an
`$own.lock` that git does not hold. The commit lands and that file stays, so every later `git add` in the repository fails
until it is removed by hand. Every row was seen on the suite's fixtures on 2026-12-24 with both changes in,
but for `-a` under a foreign index, which takes the plain form's branch. At `aa8261027d` the two foreign rows land the commit, the plain one with the map's renderer and with the index's.

For a commit given paths the hook tests only that `$own.lock` exists, so where another git process holds that lock while the
user commits paths under a foreign index, the render is not declined, and no arm covers it.

### H2, the exits

| What the check answers | What the hook does |
|---|---|
| 0 | nothing |
| 1, with a line that opens `routed-commits FAILED` | prints it, and refuses as `red-fix-limits`, as now |
| 2 | prints its output and one line, and goes on |
| anything else, a crash or a signal's exit included | prints its output, and refuses as `red-fix-limits-unjudged` once every commit is graded |
| no listing, no kit or no python | prints one line, and goes on |

```text
pre-push: REFUSING — the red-fix limits check could not judge <sha8> (exit <n>), which this push would publish. Its output is above: repair the memory-tree kit and push again (TOOL-aSingleRefusal-5).
```

The commits are listed there with a comma between them. Where the push also holds a breach, this reason prints first, then
the breach's own, and the file takes `red-fix-limits`, since a repaired kit would still ask for that commit
to change. The three lines that go on end in one shared text:

```text
a bar grades it only on a push to the default branch, and on any other it goes out ungraded.
```

A prototype of this block ran against pushes to a branch on 2026-12-24. A crash, an exit 137 and a crash beside a breach were
refused under these names with no ref on the remote. An exit 2 and a `Red-fix:` line in the body went on. The hook at
`aa8261027d` let the crash, the exit 137 and the crash beside a breach through.

**Where a refusal name is declared.** The lander prints any name it reads and compares it to no list. No registry and no help
table lists them. One place does: `exits.tsv` in `.githooks/pre-push.runlog.test.sh` holds one row for each exit of the hook.
The row of `red-fix-limits` was never added, so both rows go in now. Neither name pairs with a run-log decision, as
`secret-value` does not, so both rows are exemptions with their reason. The refusal's name stands as a literal at its own
`exit`, since that table reads the code of the line.

### What this supersedes

This unit supersedes three statements of spec 4, which stays frozen: S1 where it says that any other exit prints and goes on;
AC1, whose crashed push lands; and the text of its sections 4 and 5 that accepts a crash which lets a push through. The
reason is one rule: a check that cannot decide must refuse. The commit is hidden from this check once it is published, and no
waiver excuses it then.

### Inventory

| Name | Kind | Cell |
|---|---|---|
| `red-fix-limits-unjudged` | refusal name of `.githooks/pre-push` | none declared |

No function is minted. The block's new shell variables keep the prefix `_rl_`.

### Rollout

Live at the merge, with no switch. The lander mints the versions of the kits whose files moved. An older memory-tree kit
answers exit 2 to the verb, so a push in such a repository goes on as before.

### Files touched (estimate)

- `tools/memory-tree/gen_build_index.py`
- `.githooks/pre-commit`
- `.githooks/pre-commit.test.sh`
- `.githooks/pre-push`
- `.githooks/pre-push.test.sh`
- `.githooks/pre-push.runlog.test.sh`
- `help/red-fix-lane.md`
- `help/commit-render.md`
- `memory/project/shell-role.txt`

`memory/project/shell-role.txt` holds a row for each of the five shell files. Those that grow take their new count through
`ratchet.py widen`. The unit's commit also carries the widen record that verb writes, the two deviation records that section 9
names, and the index files the generator renders over them. `help/commit-render.md` gains one item in its list of the reasons
every render declines: a commit that does not write this repository's own index.

### Alternatives rejected

- **Refuse on exit 2 as well.** It blocks the ordinary pushes that section 3 names.
- **A guard in the hook alone.** The generator's own guard would stay dead for every other caller that sets the opt-in.
- **Keep the crash's line and correct its promise only.** The commit would still go out ungraded, and then be hidden.

## 5. Production-readiness checklist

- security — Both changes only add refusals. A check that cannot decide no longer admits a push.
- perf / scale — One file comparison for each render. No process is added.
- error / empty / loading states — Every exit of the check and every form of the commit is a row of section 4.
- observability — The refusal names each commit and its exit, and its name reaches the lander.
- risks — A broken kit now stops every push that holds an unpublished red-fix commit. The output above the refusal says what
  broke.
- testing — Arms in three suites and in the generator's self-test, each seen to fail on its staged break.
- migration — N/A: no stored shape changes.
- user docs — `help/red-fix-lane.md`, under "Where a fix over a limit is refused", and `help/commit-render.md`, under
  "When it declines".

## 6. Acceptance criteria

The commits run in the fixtures of the hook's suite, and the pushes in the fixture of the limits block, with a bare
repository as its remote. A foreign index is a copy of the own one, outside the repository.

- **AC1** — When `gen_build_index.py --write-staged` runs with `GIT_INDEX_FILE` and `GOV_HOOK_INDEX` both naming a foreign
  index, it exits 1, prints `render NOT staged` with that path, and moves no file. With both naming the own index's `.lock`
  under a real `git commit -a`, the render lands.
  Red when: the `rev-parse` runs with `GIT_INDEX_FILE` in its environment.
- **AC2** — When a plain `git commit` runs under a foreign `GIT_INDEX_FILE` with the map stale, and again with the build index
  stale, each exits 1. The line under the stale check's entry names the foreign index. `git ls-files -s` of both indexes, the
  rendered file and `git rev-parse HEAD` are as they were.
  Red when: the comparison is cut from `write_commit_render`, or S1 is undone.
- **AC3** — When `git commit -- <path>` runs under a foreign `GIT_INDEX_FILE` with the map stale, it exits 1 with the same
  reason and leaves no `index.lock` in the git folder. The plain form, `-a` and the form given paths still land with a render
  under the own index.
  Red when: the test for `$own.lock` is cut, or the own index is declined.
- **AC4** — When a `Red-fix:` commit is pushed to a branch and `routed_commits.py` only raises `ImportError('x')`, `git push`
  is refused. The output holds the traceback and `could not judge`, and not `over the inline lane's limits`. `git ls-remote`
  shows no branch, and `pre-push-refusal` holds `red-fix-limits-unjudged`. With a script that crashes on one commit and
  prints a finding for another, both reasons print and the file holds `red-fix-limits`.
  Red when: any exit but 0 and the finding prints and goes on, as at `aa8261027d`.
- **AC5** — When the script exits 2, and when the kit is gone, the push lands with one line that ends in the shared text. When
  `Red-fix:` stands in the body above a last paragraph, `git push` with the real script lands with the same line.
  Red when: exit 2 joins the refusing branch.
- **AC6** — When `grep -c "still grades" .githooks/pre-push` runs, it prints 0, where it prints 3 at `aa8261027d`.
  `help/red-fix-lane.md` says that a check that crashes refuses the push. The table of exits, read against the hook by the
  suite's own `check_exit_table`, reports no unknown exit that holds `red-fix-limits`.
  Red when: one of the three lines still promises a bar, or a refusal has no row.

## 7. Gates

The bar runs once, at the end of the build. The pass legs run after this unit. No suite runs whole.

These suites stay owed. Each is held at the bar and runs only when `GATE_SELFTESTS` asks: branch-guard self-test, pre-push
self-test, pre-push run-log line, build-index selftest, govkit selftest, policy fixtures and tier2-review self-test.

`memory hygiene` · `lexicon naming predicates` · `codebase-map coverage + freshness` · `docs` · `branch-guard self-test` · `pre-push self-test` · `pre-push run-log line` · `build-index selftest` · `govkit selftest` · `policy fixtures` · `tier2-review self-test` · `run-gates gov canary` · `measure-legs selftest` · `recall floor` · `recall floor arms`

New arm: tools/memory-tree/gen_build_index.py · covers AC1 · the arm for a foreign index, run again with `GOV_HOOK_INDEX` naming it; staged by the `rev-parse` back under `env` · none
New arm: .githooks/pre-commit.test.sh · covers AC2 AC3 · the map's render in the plain form and given paths, on the stand-in fixture, and the index's in the plain form, on the real generator's fixture after its last arm, with two more starts of it; staged by each half of the comparison cut, and by the `rev-parse` back under `env` · none
New arm: .githooks/pre-push.test.sh · covers AC4 AC5 · the crash arm turned to the refusal, a crash beside a breach, and a `Red-fix:` line in the body with the real script; staged by the crash sent to the branch that goes on, by the breach's name dropped, and by exit 2 sent to the refusal · none
New arm: .githooks/pre-push.runlog.test.sh · covers AC6 · two rows of the table of exits; staged by either row cut · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-24 · initial draft, from H1 and H2 of `2026-12-24-review-TOOL-aSingleRefusal-3-closing-diff-round2`.
- rev-2 · 2026-12-24 · §4 · §5 user docs · fold: the records the unit's commit also carries and the second help page, per
  `2026-12-24-build-TOOL-aSingleRefusal-5-deviation-1` and `2026-12-24-build-TOOL-aSingleRefusal-5-deviation-2`, and one
  known limit of the test for a commit given paths; no design change.

## 10. Reuse audit

No scout record of this build exists. The seams were read in the code:

- `own`, `partial` and `hook_index` in `write_commit_render`, and the `allowed` pair of `check_staged_write`.
- The secret scan's refusal in `.githooks/pre-push`, which already refuses on every exit it cannot judge.
- `write_refusal`, `run_ss_push`, `init_refusal_repo` and `check_reason_line`, all unchanged.

No existing seam fits the comparison in the shell: `with_hook_index` hands the index on and compares nothing.

`gotchas.py --for-paths` over the touched files selects `decision-re-derived-by-a-second-process`, answered by asking git once
in each guard. It selects `fixture-passes-by-finding-nothing`, answered by the own-index forms that still render in AC3, and
`signal-killed-hook-reads-as-success`, answered by the refusal on a signal's exit.

Recall terms used: GIT_INDEX_FILE GOV_HOOK_INDEX foreign-index next-index check_staged_write write_commit_render red-fix-limits write_refusal pre-push-refusal ungraded-push crash-exit
