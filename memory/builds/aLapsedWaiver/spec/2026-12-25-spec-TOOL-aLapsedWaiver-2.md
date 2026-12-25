# TOOL-aLapsedWaiver-2 — a commit that breaks a rule is refused when it is made, when it is merged and when it is pushed

**Status:** SPECCED · rev-1 · 2026-12-25 · node a · Tier-2 · base 0639f35227d4b73ccf257317ddffa299c9d5b0c5 · streams tooling · order 2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-25-build-TOOL-aLapsedWaiver-1-history-replay-instruments.md](../build/2026-12-25-build-TOOL-aLapsedWaiver-1-history-replay-instruments.md) | research | TOOL-aLapsedWaiver-1 TOOL-aLapsedWaiver-3 |
| [2026-12-25-build-TOOL-aLapsedWaiver-1-research-history-replay.md](../build/2026-12-25-build-TOOL-aLapsedWaiver-1-research-history-replay.md) | research | TOOL-aLapsedWaiver-1 TOOL-aLapsedWaiver-3 |
| [2026-12-25-prompt-TOOL-aLapsedWaiver-1-1-prompt-writer.md](../prompts/2026-12-25-prompt-TOOL-aLapsedWaiver-1-1-prompt-writer.md) | log | TOOL-aLapsedWaiver-1 TOOL-aLapsedWaiver-3 |
| [2026-12-25-prompt-TOOL-aLapsedWaiver-1-brief.md](../prompts/2026-12-25-prompt-TOOL-aLapsedWaiver-1-brief.md) | research | TOOL-aLapsedWaiver-1 TOOL-aLapsedWaiver-3 |
| [2026-12-25-prompt-TOOL-aLapsedWaiver-2-1-spec-writer.md](../prompts/2026-12-25-prompt-TOOL-aLapsedWaiver-2-1-spec-writer.md) | log | — |
| [2026-12-25-review-TOOL-aLapsedWaiver-1-spec-audit-round1.md](../reviews/2026-12-25-review-TOOL-aLapsedWaiver-1-spec-audit-round1.md) | spec-audit | TOOL-aLapsedWaiver-1 TOOL-aLapsedWaiver-3 |

<!-- /gen:spec-records -->

## 1. Goal

Every rule of `routed_commits.py` is asked while the commit can still be changed: by the commit hook, by the same hook at a
merge, and by the push hook on every ref. One function answers there and in the leg, so the leg finds nothing new at the
landing.

## 2. Scope (IN)

- **S1** — The rules move out of the body of `check_routed_commits` into one function, `check_commit_rules`. The leg calls
  it, and its output and exit do not change. Observed by AC1.
- **S2** — `.githooks/commit-msg` grades every non-merge commit that changes a path under `ROUTED_PATHS`, by every rule. One
  that names no unit, or a unit with no earlier spec, is refused. Observed by AC2.
- **S3** — A red fix gets the same answer at the commit as in the pushed range, the lane key `bar.inline-red-fixes` included.
  Observed by AC3.
- **S4** — At a merge the hook grades the commits that the merge brings in and that are not on the remote default branch.
  Observed by AC4 and AC5.
- **S5** — The `_rl_` block of `.githooks/pre-push` grades every commit that the push publishes for the first time, on every
  ref and before any bar. No second block is added. Observed by AC6 and AC7.
- **S6** — A push check that crashes refuses the push. One that cannot run prints one line and lets it go on. Observed by AC8.
- **S7** — The lander's `Gov-Mint:` commit is admitted at the merge and at the push, as in the leg. Observed by AC9.
- **S8** — The two refusal names of the push block say what they now cover: `routed-commits` replaces `red-fix-limits`, and
  `routed-commits-unjudged` replaces `red-fix-limits-unjudged`. The journal rule `red-fix-trailer` of the commit hook becomes
  `routed-commits`. Observed by AC6, AC8 and AC10.
  **Readers:** by name: the `exits.tsv` rows of `.githooks/pre-push.runlog.test.sh` and the `rl` block of
  `.githooks/pre-push.test.sh`; by value: NO VALUE READERS, because the lander prints any name it reads and compares
  it to no list. This unit rewrites each.
- **S9** — The help pages, the kit README, the module's docstring and the comments of both hooks say where a commit is
  refused, and what is not seen there. Observed by AC10.

## 3. Non-goals (OUT)

- What the limits count, and the text of a refusal over a limit. That is TOOL-aLapsedWaiver-1.
- What the leg grades, what a landed commit costs, the waiver key and remote CI. That is TOOL-aLapsedWaiver-3.
- `tools/push-main.sh`, which another branch holds. Section 8, F1 says what that leaves.
- The content of a merge itself, such as a conflict resolution that adds product code. It is not graded today either.
- A commit hook for a rebase, a cherry-pick, a revert or `git am`. The push sees those commits.
- `.githooks/commit-msg` for other repositories. It is used in this repository alone.
- The deviation join, which stays in the leg, and a self-test suite run whole.

### Edges

- **consumes-from** `TOOL-aLapsedWaiver-1` — `check_red_fix_limits`, `load_spec_paths` with its revision and index,
  `render_limits_remedy` and the exits of both red-fix verbs. Without them a fresh generated file is refused at the commit
- **hands-off** `TOOL-aLapsedWaiver-3` — `check_commit_rules`, whose `landed` switch tells the history from new commits, and
  `resolve_landed_tip`, which names the remote default tip

## 4. Design

### Current code

Read at the base commit.

| Fact | Where |
|---|---|
| The rules stand inside the loop over the two populations, mixed with the counting and the printing | `tools/memory-tree/routed_commits.py#check_routed_commits` |
| The message verb asks the limits and the trailer, and returns 0 for a message that names a unit | `tools/memory-tree/routed_commits.py#main` |
| The commit hook starts that verb only for a message with a `Red-fix:` line and no pending merge | `.githooks/commit-msg` |
| With `MERGE_HEAD` present the hook runs the transition audit alone | `.githooks/commit-msg` |
| The push block lists unpublished commits by their `Red-fix:` line, and starts one python for each | `.githooks/pre-push` |
| The block refuses on exit 1 with a finding, goes on at exit 2, and refuses as unjudged on any other exit | `.githooks/pre-push` |
| The kit holds the remote ladder, and `deviation_join.py` already calls it for the default branch | `tools/memory-tree/deviation_join.py#read_decision_ref` |
| Both hooks run from a copy of the default branch's files, over the kit of the tree they stand in | `.githooks/pre-push`, its drift note |

Probed on 2026-12-25 with git 2.56.1: a merge that makes a commit and a commit after `git merge --squash` run `commit-msg`.
A fast-forward, a clean cherry-pick, a revert, a rebase and `git am` do not.

### One predicate

Four functions of `routed_commits.py`:

| Name | What it does |
|---|---|
| `read_commit_rules(repo)` | reads the conf, the tracked paths, the leg manifest's path and the id pattern once, and holds the two caches of a run: the guarded list and the lane key |
| `check_commit_rules(repo, rules, commits, id_map, landed)` | grades a list of commit records and returns the violations, the limit findings and the counts. It prints nothing and reads no waiver |
| `load_named_specs(repo, rules, commits, rev="HEAD", index=None)` | the id map for the ids that `commits` name, read by `load_spec_paths` from the `spec/` folders of those builds alone |
| `resolve_landed_tip(repo)` | the sha of the remote default tip and an empty reason; or an empty sha and why |

`check_commit_rules` holds the code that `check_routed_commits` holds today: the merge, cutoff and path tests, the ids, the
spec at the first parent, the trailer, the lander's mint and the limits. `landed=True` admits a red fix whatever the lane key
says, as the history half does. `landed=False` reads the key, once, and only when a red fix with no defined unit is met.

The leg keeps its two populations, its waivers, its counts and its lines. It calls the function once for each population,
with the map of every spec at `HEAD`.

`load_named_specs` takes over the step by which the message verb of TOOL-aLapsedWaiver-1 picks its specs. Every spec of this
repository lies in the folder of its own build, 3500 of 3500 (PINNED 2026-12-25), so its answer equals the leg's.

### At the commit

The hook starts `--red-fix-message <file>` for every commit. The two conditions on its block go, and the block stays where
it is, ahead of the merge exit. The verb keeps its name although it now grades every commit (see "Alternatives rejected").
Its steps, with no merge pending:

1. Read the conf and the names that the index changes against `HEAD`. If none lies under `ROUTED_PATHS` and the final
   trailer block holds no `Red-fix:`, exit 0 and print nothing.
2. Make the commit that this one would be, held by no ref: the index's tree, `HEAD` as its parent, and the message. The
   message is cut at git's scissors line and cleaned by `git stripspace --strip-comments`.
3. Read that commit by `read_routed_commits`, as the leg reads any other. Where the message has a `Red-fix:` trailer and no
   spec defines one of its ids, add the paths of `HEAD`'s own change to its paths. This keeps the grading of an amended
   red fix as it is.
4. Load the map from the index, and call `check_commit_rules` with `landed=False`.
5. Print every finding and the way out, and exit 1. With no finding print one line and exit 0.

```text
routed-commits FAILED — this commit changes a path under ROUTED_PATHS: no unit id — names no unit
routed-commits: the way out is a unit id in the subject or a `Pass:` trailer, whose spec an earlier commit holds. `python tools/memory-tree/gov_record.py new spec <ID> --tier 1` writes a micro-spec
routed-commits: this commit holds every rule
```

The reasons are the leg's own: `names no unit`, `no spec defines it at HEAD`, `no spec at its first parent`, and the trailer
texts, which now say `at that commit` where the verb said `at the index`. A limit finding keeps its line and its way out.
A spec that is staged in the same commit as the code is no earlier spec, so the commit is refused, as the leg refuses it.

**An amend.** The path test of step 1 reads the index alone for a message with no trailer. An amend that only changes the
message then passes, and the push refuses it. Reading `HEAD`'s own change as well would refuse good commits: of the last 600
commits 319 change no product path, and 60 of those name no unit and stand on a product commit (PINNED 2026-12-25).

### At a merge

With `MERGE_HEAD` present the same verb takes the merge arm and does not read the message.

1. `git rev-list --no-merges` over every line of `MERGE_HEAD`, less `HEAD` and less the tip of `resolve_landed_tip`.
2. An empty list exits 0. A merge of the remote default branch ends here.
3. Read the commits, load the map from the index, which holds the merged tree, and call `check_commit_rules` with
   `landed=False`.
4. Any finding exits 1. The hook then refuses the merge, and the transition audit does not start.

```text
routed-commits FAILED — a commit that is not on the remote default branch breaks a rule:
  1a2b3c4d fix: four files — no unit id — names no unit
routed-commits: this merge was not made. Leave it with `git merge --abort`, change the commit on its branch, and merge again
```

`resolve_landed_tip` asks `row_grammar.resolve_remote` for the remote and for the branch that the remote's `HEAD` names,
`main` where it names none. It does not read `GOV_DEFAULT_BRANCH`, so an environment value cannot move the tip. A repository
with no remote gives an empty sha and an empty reason, and every commit the merge brings in is graded. Where the ladder
refuses or the ref is not there, the verb exits 2 with the reason and the hook lets the merge through (section 8, F2).

### At the push

The block keeps its place, after the secret scan and before the straggler layer, and `--decide` still skips it. For each
pushed ref that is no deletion:

1. List the commits it publishes for the first time:
   `git log --stdin --no-merges --full-history --format=%H --not --remotes -- :/`, with the ref's tip on standard input.
2. An empty list ends the ref. No python has started for it.
3. Hand the list to `routed_commits.py --grade-commits <tip>`, one process for the ref, on its standard input.

The path `:/` leaves out a commit that changes no file, such as a run's claim, so a claim push starts no python. Without
`--full-history` git also leaves out a commit whose change a later merge dropped, as a probe showed.

`--grade-commits <rev>` is new. It reads shas, at most 500 to one log call, loads the map from the tree of `<rev>`, and
calls `check_commit_rules` with `landed=False`. `<rev>` is the pushed tip, because an id is defined where the commits go and
not in the tree that happens to be checked out.

| Exit | When | What the hook does |
|---|---|---|
| 0 | no finding | nothing |
| 1, with a line that opens `routed-commits FAILED` | a finding | prints it, and refuses as `routed-commits` once every ref is graded |
| 2 | the conf is unarmed, a sha names no commit, or the kit is older than the verb | prints its output and one line, and goes on |
| any other | a crash or a signal | prints its output, and refuses as `routed-commits-unjudged` |

A missing kit, a missing python and a listing that fails each print one line, and the push goes on. All of this is the
treatment of TOOL-aSingleRefusal-5, with `the routed-commits check did NOT run` in the place of `the red-fix limits were NOT
checked`. A push with both a finding and a crash prints both reasons and takes the name `routed-commits`.

```text
pre-push: REFUSING — this push would publish a commit that breaks a rule of routed_commits.py. It is named above and can still be changed (TOOL-aLapsedWaiver-2).
pre-push: REFUSING — the routed-commits check could not judge <tip8> (exit <n>), which this push would publish. Its output is above: repair the memory-tree kit and push again (TOOL-aSingleRefusal-5).
```

The python and the kit are looked up once, on the first list that is not empty. The verb prints the list of the merge arm,
with `git rebase` in the place of `git merge --abort` in its last line.

### What the check does not catch

- `--no-verify`, at any of the three places. Such a commit is caught at the next one, and in the end by the leg.
- An amend that only changes the message, a fast-forward merge, a rebase, a cherry-pick, a revert and `git am`. The push
  catches each.
- A bad commit that a branch published before this unit. The push of another ref does not list it again. A merge refuses it,
  and the leg refuses it at the landing.
- A merge where the remote default branch cannot be told. The push is then the first to grade.
- A push from a tree whose kit is older than this unit. The hook is newer than the kit there, the verb is unknown, and one
  line says so. Until that branch takes the default branch in, the push grades its red-fix limits no longer. The commit still
  does.
- An id whose spec lies outside the folder of its own build. It reads as undefined at all three places. There is none today.
- A hand edit of a role file or of `.governance/policy.json` in a commit with no `Red-fix:` trailer. Neither path is under
  `ROUTED_PATHS`, and `tools/policy/guard.py` answers for it at the commit.

What it did not see before stays unseen: whether the unit's scope covers the change, and what a merge itself changes.

### What this supersedes

- TOOL-dEarlyVerdict-1, AC8 and AC9: a message with no `Red-fix:` line starts python now, and a merge is graded.
- TOOL-aSingleRefusal-2, S6: a push with no red fix starts the check, where it publishes a commit that changes a file.
- TOOL-aSingleRefusal-5, S3 and S4 in the names alone, and AC5 in its last case: a commit whose `Red-fix:` line stands in the
  body is graded as a commit with no trailer, and refused where it changes a product path and names no unit.
- TOOL-aLapsedWaiver-1, AC9 in its last case: a message that names an id whose spec is only staged now exits 1, with
  `no spec at its first parent`. Its arm commits the spec first.

### Inventory

| Minted | Where | Cell |
|---|---|---|
| `read_commit_rules`, `check_commit_rules`, `load_named_specs`, `resolve_landed_tip` | `tools/memory-tree/routed_commits.py` | the verb table of `.lexicon.conf` |
| the verb `--grade-commits` | `tools/memory-tree/routed_commits.py` | none declared |
| the refusal names `routed-commits` and `routed-commits-unjudged` | `.githooks/pre-push` | none declared |

The shell variables of the block keep the prefix `_rl_`.

### Rollout

Live at the merge, with no switch. A node takes the new hooks when `check-wiring.sh` next writes its trusted copy from the
default branch. A new hook over an older kit works at the commit, since the verb there has the same name: it grades red fixes
as before. A local branch that holds an unpublished bad commit is refused at its next push, and its author changes the
commit. `.githooks/pre-push` ships to other repositories. One with no memory-tree kit, or with `ROUTED_PATHS` blank, gets one
printed line on a push that publishes a commit. The lander mints the kit versions.

### Files touched (estimate)

- `tools/memory-tree/routed_commits.py`
- `tools/memory-tree/README.md`
- `tools/memory-tree/transition-audit.test.sh`
- `.githooks/commit-msg`
- `.githooks/pre-push`
- `.githooks/pre-push.test.sh`
- `.githooks/pre-push.runlog.test.sh`
- `help/commit-checks.md`
- `help/red-fix-lane.md`
- `help/README.md`
- `memory/project/shell-role.txt`
- `memory/project/code-purpose-pending.txt`
- `memory/map/generated/symbols.json`

The last three are ledgers and renders that follow the code. A shell file that grows takes its new count through
`ratchet.py widen`, and the commit carries that record.

### Bug classes

- `commit-time-diff-blind-to-amend` — step 1 reads the index alone for a message with no trailer, by choice
- `two-answers-to-one-question` — four places ask one question, and the listing must not become a second rule
- `decision-re-derived-by-a-second-process` — the push hook lists the commits, and the verb must grade that list and no other
- `inherited-git-dir-pins-the-work-tree-to-the-cwd` — the verb runs inside a hook, where git exports its own variables
- `fixture-passes-by-finding-nothing` — a fixture with no product path in its commit asks no rule

### Alternatives rejected

- **A new name for the message verb.** The hook is the default branch's and the kit is the branch's. With a new name every
  commit on a branch with an older kit would print that the check could not run, and its red fixes would go ungraded.
- **`--red-fix-limits` once for each commit, as today.** One commit took 2 s (PINNED 2026-12-25), and one call
  read 50 commits in 0.24 s (PINNED 2026-12-25).
- **The hook reads `ROUTED_PATHS` itself, to start no python for a records commit.** It would be a second reader of the key.
- **The old refusal names.** A commit that names no unit would be refused under the name of the red-fix limits.
- **The merge arm grades what no remote branch holds, as the push does.** A bad commit on a pushed branch would then reach
  the landing unseen.

## 5. Production-readiness checklist

- security — The unit adds refusals and removes none, apart from the older-kit case of section 4. The tip that a merge leaves
  out comes from the remote's own ref, never from the environment.
- perf / scale — The verb took 0.65 s where it graded nothing, which every records commit now pays. A product commit adds the
  specs of one build at 2.26 s, a merge the remote ladder at 1.43 s, and a red fix the lane key at 3.27 s (PINNED 2026-12-25,
  node a under load). A push starts one process for each ref, one after another. A red fix over a limit can add the checkout
  of TOOL-aLapsedWaiver-1.
- error / empty / loading states — An unborn `HEAD` exits 2 as before. An empty list, a deletion, a missing kit, a missing
  ref and a crash are each named in section 4.
- observability — Every finding names the commit, its ids and the rule, and one line names the way out. Both refusal names
  reach the lander and the run log, and the commit hook's reaches the refusal journal.
- risks — An error in the shared function shows at the commit, the merge, the push and the leg at once. AC1 compares the
  leg's output before and after the move.
- testing — Direct runs in a small fixture and in a scratch clone, and arms in four suites. Each is seen to fail at the commit
  before this unit.
- migration — N/A: no stored shape changes, and reverting the commit restores the old answers.
- user docs — A section "A product commit names a specced unit" in `help/commit-checks.md`, its line in `help/README.md`, and
  the part "Where a fix over a limit is refused" of `help/red-fix-lane.md`.

## 6. Acceptance criteria

The hook fixture is a scratch repository with the conf of `set_fixture_conf`, one committed spec that defines
`TOOL-tFix-1`, a manifest with the leg `leg one`, the memory-tree kit, the two changed hooks and a bare remote whose default
branch is `main`. The scratch clone is a clone of this repository with the change committed. "Before" is the last commit of
TOOL-aLapsedWaiver-1.

- **AC1** — When `whole.py` of `2026-12-25-build-TOOL-aLapsedWaiver-1-history-replay-instruments` runs over the scratch clone,
  once with no base and once with `a1c58755fb~1` as its base, its output equals the output before in every line but the
  `exit … git calls` ones, and there the exits are equal.
  Red when: the move changed a verdict, a count or an order.
- **AC2** — When `git commit` changes a product file in the hook fixture, these hold, and a refused commit leaves
  `git rev-parse HEAD` as it was. The subject `fix: a` is refused with `names no unit` and `gov_record.py new spec`; before, it
  lands. `TOOL-tFix-9: a` is refused with `no spec defines it`. A subject whose spec is staged in the same commit is refused
  with `no spec at its first parent`. `TOOL-tFix-1: a` lands. `git commit -- <path>` gives the same answers. A commit that
  changes only a file under `memory/` lands with the subject `records: a` and prints no line of this check.
  Red when: the hook still asks for a `Red-fix:` line, or the map is taken as proof that the spec came first.
- **AC3** — When `git commit` makes a red fix with `Red-fix: leg one` in the hook fixture, it lands, and with
  `Red-fix: leg nine` it is refused. In the scratch clone with `bar.inline-red-fixes` set to `off`,
  `routed_commits.py --red-fix-message <file>` exits 1 with `names no unit`; before, it exits 0. There a red fix that edits
  `.claude/agents/gov-planner.md` by hand exits 1 naming `L2`, and so does one that edits `.governance/policy.json`.
  Red when: the commit hook does not read the lane key, or grades the limits by another function.
- **AC4** — When a branch holds a commit `fix: a` made with `--no-verify`, below a good tip, `git merge --no-ff` of it into
  another branch is refused in the hook fixture. The output names that commit and `git merge --abort`, and `HEAD` is as it was;
  before, the merge lands. The same holds when that branch was pushed with `--no-verify`. A branch whose commits all hold merges.
  Red when: only the tip is graded, or what a remote branch holds is left out.
- **AC5** — When a commit `fix: a` is on the remote default branch, a merge of `origin/main` into a branch lands and names no
  commit. With `refs/remotes/origin/main` and its `HEAD` deleted, the merge of AC4 lands with one line that says why it was
  not graded. With no remote at all the merge of AC4 is refused.
  Red when: a landed commit stops a merge, or a tip that cannot be told passes in silence.
- **AC6** — When a branch with the commit of AC4 below its tip is pushed, `git push` is refused, the output names the commit,
  `git ls-remote` shows no branch, and `pre-push-refusal` in the git folder holds `routed-commits`; before, the push lands. The
  same holds for the commit after `git commit --amend -m "fix: a"` of a good one, for one whose change a later merge dropped,
  and for a red fix that edits `.governance/policy.json` by hand. In the scratch clone `--grade-commits HEAD` exits 1 naming
  `L2` for a red fix that edits `.claude/agents/gov-planner.md` by hand.
  Red when: the listing still filters on `Red-fix:`, or runs without `--full-history`.
- **AC7** — When a good branch is pushed, `git push` lands, and a logging `python` first on `PATH` shows one start of
  `routed_commits.py` for its three commits. A push of a commit over the empty tree, a push that publishes nothing new and a
  deletion show no start.
  Red when: the verb runs once for each commit, or before the listing.
- **AC8** — When `routed_commits.py` only raises `ImportError('x')`, the push of a new product commit is refused with
  `could not judge`, and the file holds `routed-commits-unjudged`. When it exits 2, and when the kit is gone, the push lands
  with one line that holds `did NOT run`.
  Red when: a crash lets the push go on, or a missing kit stops it.
- **AC9** — When a commit in the scratch clone changes a product file and has the subject
  `mint: kit versions onto origin/main at <sha8>`, `Pass: none` and a `Gov-Mint:` trailer with that full sha, `--grade-commits HEAD` with it on standard input exits 0, and a merge that brings it in lands. With the
  trailer taken out both refuse it with `names no unit`. The clone holds the playbook kit, whose key table registers the trailer.
  Red when: the mint is admitted by the leg's own code and not by the shared function.
- **AC10** — When `grep -rn "red-fix-limits-unjudged\|write_refusal red-fix\|red-fix-trailer" .githooks help` runs, it prints
  nothing. `help/commit-checks.md` holds the first refusal line of section 4 and names the cases that only the push catches.
  `help/red-fix-lane.md` no longer says that a message with no `Red-fix:` line starts no python. `grep -rn "write_refusal routed-commits" .githooks` prints both
  names for the hook and both for the table of exits.
  Red when: a page still sends the reader to the bar for this, or a refusal has no row.

## 7. Gates

The quick checks, `tools/run-gates/pass-legs.sh`, run after this unit. No suite runs whole.

`memory hygiene` · `lexicon naming predicates` · `codebase-map coverage + freshness` · `routed commits name a specced unit` · `routed-commits selftest` · `transition-audit arms` · `pre-push self-test` · `pre-push run-log line` · `govkit selftest` · `run-gates gov canary` · `measure-legs selftest` · `policy fixtures` · `kit/dogfood doc parity` · `commit-keys selftest` · `recall floor` · `recall floor arms` · `docs`

New arm: tools/memory-tree/routed_commits.py · covers AC3 AC9 · in `--selftest`: the message verb over a commit with no unit, an unknown one, a spec staged with the code and a good one, the lane key off, the merge arm with a landed and a new commit, and `--grade-commits` with a mint; staged by the early return for a named unit put back, and by `landed=True` handed in · none
New arm: tools/memory-tree/transition-audit.test.sh · covers AC2 AC4 AC5 · in block F12: the arm on a message with no trailer and the arm on a merge turn round, and a refused commit, a refused merge, a merge of the default branch and a merge with no ref to read join them; staged by the two conditions put back into the hook · FLOOR_ASSERTIONS, up by the added assertions
New arm: .githooks/pre-push.test.sh · covers AC6 AC7 AC8 · the `rl` block takes the new names, a commit with no unit, one a merge dropped, a claim, the count of starts, and a body `Red-fix:` line that is now refused; staged by the `Red-fix:` filter put back, and by `--full-history` cut · none
New arm: .githooks/pre-push.runlog.test.sh · covers AC10 · the two rows of `exits.tsv` take the new names; staged by the old rows · none

## 8. Open questions

- **F1 — What does the lander say when the merge hook refuses its merge?** `tools/push-main.sh --prepare` merges the branch
  with its output thrown away, and reads any failure as a conflict. If the hook refuses that merge, the lander prints
  `CONFLICTS` and tells the author to reconcile, which does not help. That file is not edited here.
  - (a) The hook grades that merge like any other. It is what the brief says. Only a branch with a bad commit that was never
    pushed, or that was pushed past the hook or before this unit, meets the wrong message. The transition audit has the same effect today.
    An ask against `tools/push-main.sh` records the text to repair once that file is free.
  - (b) The hook passes over a merge made with `HEAD` detached at the remote default tip. The push then refuses the same
    commits by name, after the merge was prepared. One exception stands in the hook, and a commit pushed before this unit is
    found by the leg and not by the push.
  - Recommendation: (a). The refusal comes at the earliest place, no exception is added, and the case is rare.
- **F2 — What does a merge do where the remote default branch cannot be told?** This happens with several remotes and none
  chosen, or before the first fetch. The brief does not say.
  - (a) One printed line, and the merge goes on. The push grades the same commits.
  - (b) Grade everything the merge brings in. Merging the default branch would then list the commits that landed long ago, and
    nobody could merge.
  - (c) Refuse the merge until the remote is named. It stops work for a cause that has nothing to do with the commits.
  - Recommendation: (a). It is how both hooks already treat a check that cannot run.

## 9. Revision log

- rev-1 · 2026-12-25 · initial draft, from `2026-12-25-prompt-TOOL-aLapsedWaiver-1-brief`.

## 10. Reuse audit

No scout record of this build names the unit. The seams were read in the code, and this unit extends each:

- `check_routed_commits`, `read_routed_commits`, `read_head_change`, `check_lander_mint`, `read_lane_state` and the message arm
  of `main`, all in `tools/memory-tree/routed_commits.py`.
- `load_spec_paths` with the revision and index that TOOL-aLapsedWaiver-1 gives it.
- The `_rl_` block of `.githooks/pre-push`, from TOOL-aSingleRefusal-2 and TOOL-aSingleRefusal-5, with its place, its lookups
  and its treatment of each exit.
- The block of `.githooks/commit-msg` from TOOL-dEarlyVerdict-1, with `load_python` and `write_refusal_exit`.
- `resolve_remote` in `tools/memory-tree/row_grammar.py`, called with git's variables held aside, as `read_decision_ref` in
  `tools/memory-tree/deviation_join.py` calls it.

For the tip itself no existing seam fits: `resolve_compare_base` in `tools/memory-tree/coverage_join.py` answers with a merge
base, and `read_decision_ref` with a name that `GOV_DEFAULT_BRANCH` can move.

Recall returned TOOL-dEarlyVerdict-1, TOOL-aSingleRefusal-2, TOOL-dWellOiledMachine-1014, TOOL-dLinkedLibrary-128 and
TOOL-dDerivedDocket-9, whose probe chose `commit-msg` as the hook that sees every concluded merge.

Recall terms used: commit-msg pre-push routed-commits unit spec first-parent merge MERGE_HEAD unpublished remote-tracking red-fix-limits refusal amend lander-mint
