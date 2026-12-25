**Serves:** diff-review TOOL-aLapsedWaiver-1 TOOL-aLapsedWaiver-2 TOOL-aLapsedWaiver-3
**Caused-by:** TOOL-aLapsedWaiver-1

# aLapsedWaiver: closing Tier-2 diff review of units 1, 2 and 3, round 1

*2026-12-25. Five finder lenses (gov-reviewer), five skeptic batches told to refute each finding (gov-skeptic), then this synthesis (gov-synthesizer). The subject is the redesign of the routed-commits check in three units. Unit 1 makes the red-fix limits count changed lines alone and leave out a generated file whose check passes. Unit 2 asks one predicate at the commit, the merge, the push and the leg. Unit 3 files (PINNED 2026-12-25) a landed commit that breaks a rule in a debt file instead of blocking on it. Every line reference in the items is pinned to its blob at the reviewed sha.*

**Range reviewed: `c32506e3e8a066ee1566f5510ae13a21369b1717...405156073cbd9df66a7023e2c22ce9edc22872dc`**

**Round: 1.**

## Verdict: CLEAN WITH FIXES

No finding is a blocker. One item is HIGH, eleven are MEDIUM and one is LOW.

The review was asked three questions about the code:

- **Can a bad commit pass that the old check refused?** Yes, at the push, in two narrow ways. H1: one commit the log parser cannot read switches the check off for every commit on the ref. M1: one exported git variable makes the push list no commits at all, in silence.
- **Can a good or a landed commit be refused with no way out?** No confirmed finding shows one with no way out. M2 refuses a good amend of a merge, and its author must work around it. M3 reports a true mark as false on a criss-cross history, and `--debt-write` clears it.
- **Can a hook crash, hang or write to the caller's repository?** No confirmed finding shows it.

M4 and M5 are wrong behaviour in the debt file's upkeep. M6 to M11 are missing tests over code that is correct today. L1 is a spec criterion that the tree no longer meets.

Fold H1 and M1 before the landing, because each lets a commit out ungraded and later pushes never list it again.

This synthesis read the cited code and ran no gate and no probe. The observed results below come from the finders and the skeptics.

## Review shape

Intensity full, raw 14, confirmed 13, refuted 1, merged 0, unverified 0 (0 uncertain), precision 0.93.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 3 | 2 | 1 | 0 | 0 | 0 | 0.67 |
| correctness | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 6 | 6 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 13 items, 0 BLOCKER, 1 HIGH, 11 MEDIUM, 1 LOW.
Adjudicated tally by raw confirmed finding: 13 findings, 0 blocker, 1 high (id 1), 11 medium (ids 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13), 1 low (id 14).
The two tallies agree because no two findings describe one defect.
Every finding keeps its binding grade.

One refuted finding was shown, id 2. It says a merge runs programs from the branch being merged. No confirmed finding makes that claim, so no twin is flagged.

## Run integrity

- Lenses: 5/5 returned, 0 died.
- Skeptic batches: 5/5 returned, 0 died.
- Demotions and discards: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 10 judged sound, 0 judged unsound, 3 judged instance-only, 0 with none proposed, 0 not judged.
- Severity on confirmed findings: 0 left ungraded by the skeptic, 3 re-graded by the skeptic (ids 5, 11 and 12, each from low to medium).
- Unverified findings: 0 answered uncertain, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Intent: 4 spec documents supplied.
- Checklist: 97 items, each given to exactly one lens (security 20, correctness 20, seams 19, verification 19, intent 19).

## Items

### H1 · HIGH · One commit the log parser cannot read switches off the push check for the whole ref (id 1)

**Where:** `.githooks/pre-push@40515607:1083`, with the parser at `tools/memory-tree/commit_trailers.py@40515607:249`.

**What is wrong.** The push hook hands every commit of a ref to one `--grade-commits` call. That call reads them in one log pass whose records are split on the byte 0x1e. A commit subject can hold that byte. The split then cuts the record in two, the parser raises, and the verb exits 2. The hook reads exit 2 as "the check did not run": it prints a line and refuses nothing.

**Consequence.** A bad commit goes out without `--no-verify`. Take a branch with commit A, an over-limit `Red-fix:` commit, and commit B, a docs commit whose subject holds 0x1e. The old hook graded each `Red-fix:` commit alone, so it refused A and never read B. The new hook exits 2 for the ref and git publishes both. Once a remote-tracking ref holds them, no later push lists them. The leg can still catch them, but only at a landing on the default branch.

The path is narrow. A must have skipped the commit-msg hook through a rebase or a cherry-pick, or passed it through an amend, and B needs a control byte.

One part of the finding is corrected: the old push hook did not grade an unspecced product change. For that kind of commit this is a hole in the new check, not a refusal that was lost.

**Evidence.** With a stub runner, one good record gave one commit. The same record followed by one with 0x1e in its subject raised `the log stream ends inside a commit record`. `git stripspace --strip-comments` keeps the byte, so a real message can carry it.

**Fix (judged sound by the skeptic).**

- Separate "this check is not armed here" from "a listed commit cannot be read". Keep exit 2 for a blank conf or an unknown verb.
- Give any Refusal raised after `read_commit_rules` succeeds in `check_published_commits` another exit code. The hook's `*)` arm then refuses the push as `routed-commits-unjudged`. The author can still rewrite the commit on the branch.
- Make the log parse robust as well, for example by framing records on the NUL of `-z` and not on a byte a subject can hold.

**Left shift.** Add an arm to `.githooks/pre-push.test.sh`, run by the `pre-push self-test` leg. It pushes an over-limit commit together with a commit whose subject holds 0x1e and expects a refusal. See it red first. The class has no checklist entry, so add one: when a check moves from one call per item to one call per batch, ask what one unreadable item does to the verdict on the others.

**Disposition:** `new:one-unreadable-item-voids-the-batch-verdict`.

### M1 · MEDIUM · An exported pathspec variable makes the push list no commits, in silence (id 3)

**Where:** `.githooks/pre-push@40515607:1063`, with the incomplete `unset` at `.githooks/pre-push@40515607:109`.

**What is wrong.** The new commit listing ends in the magic pathspec `-- :/`. With `GIT_LITERAL_PATHSPECS=1` exported, git reads `:/` as a file with that literal name. `git --literal-pathspecs push` exports that variable to its hooks too. The log then prints nothing and exits 0, and the hook skips the ref with no message. The hook's `unset` clears eight git variables and none of the four pathspec ones, although the kit's own `GIT_ENV_LEAKS` list holds them.

**Consequence.** Every push from such an environment publishes ungraded commits and says nothing. Later pushes never list those commits again. The old listing had no pathspec, so the hole is new. It needs an unusual variable, and the leg still grades a landing on the default branch, so the effect is contained.

**Evidence.** In this worktree the hook's exact listing printed 16 commits (PINNED 2026-12-25), and 0 with the variable set to 1.

**Fix (judged sound by the skeptic).** Add `GIT_LITERAL_PATHSPECS`, `GIT_GLOB_PATHSPECS`, `GIT_NOGLOB_PATHSPECS` and `GIT_ICASE_PATHSPECS` to the `unset` at line 109. That covers every pathspec in the hook and in the programs it starts.

**Left shift.** Add an arm to `.githooks/pre-push.test.sh` (`pre-push self-test`) that pushes a bad commit with `GIT_LITERAL_PATHSPECS=1` and expects the `routed-commits` refusal. The suite's own scrub at line 331 removes that variable today, so the arm must set it after the scrub.

**Disposition:** `class:inherited-env-retargets-a-check`.

### M2 · MEDIUM · Amending a merge commit is refused as a commit that names no unit (id 4)

**Where:** `tools/memory-tree/routed_commits.py@40515607:1400`.

**What is wrong.** The commit-msg check knows a merge only by `MERGE_HEAD`, which is gone once the merge is made. On `git commit --amend` of a merge, the check builds a one-parent commit from the staged paths and grades the merge's message. A subject such as `Merge branch 'x'` then gives `names no unit` whenever a staged path is under `ROUTED_PATHS`. The leg and the push see the real two-parent commit and never grade it.

**Consequence.** A good commit is refused. The usual repair of a merge resolution under `tools/` is to fix the file and run `git commit --amend --no-edit`, and that is what fails. The message tells the author to name a unit, which no rule asks of a merge. The ways out are to redo the merge, to put a unit id in the merge subject, or `--no-verify`. The old hook ran only on a message with a `Red-fix:` line, so the refusal is new. `help/commit-checks.md` does not list it.

**Fix (judged sound by the skeptic).** Where HEAD has two or more parents and the message has no `Red-fix:` trailer, do not refuse on the one-parent reading alone. One option: when HEAD is a merge and the message's subject equals HEAD's own subject, print one line and leave the commit to the push. A false match on a commit that is not an amend is still graded there. An amend that also edits the subject still needs a documented way out, so print a line that names the case, and list it in `help/commit-checks.md` under "Where it refuses more than it should".

**Left shift.** Add a self-test arm to `tools/memory-tree/routed_commits.py` (`routed-commits selftest`) that amends a merge commit with a staged routed path. See it red first. The existing checklist entry on amends covers the check that passes too much; add this case, where the check refuses too much.

**Disposition:** `class:commit-time-diff-blind-to-amend`.

### M3 · MEDIUM · The landed point is one merge base, and a history can have several (id 5)

**Where:** `tools/memory-tree/routed_commits.py@40515607:1083`, read at lines 1012, 1157 and 1199 of the same blob.

**What is wrong.** `derive_landed_point` takes the one line that `git merge-base HEAD <tip>` prints as everything of HEAD that has landed. A criss-cross history has several best merge bases, and git prints one of them. A commit held by both HEAD and the tip can then lie outside the point.

**Consequence.** This happens when a branch merges main while an earlier tip of the same branch lands. If the debt file was marked at the other base, `--debt-check`, and so `regen.py --check`, exits 1 with `it names no commit that has landed`, which is false. The leg drops the mark and grades the landed history again from the cutoff. Landed commits held only through the other base appear in neither the UNLANDED nor the LANDED list. `--debt-write` clears the red, so the effect is contained. The spec does not name this limit.

**Evidence.** On a rebuilt criss-cross graph, `git merge-base` printed one commit and `git merge-base --all` printed two. The second was not an ancestor of the first.

**Grade.** The finder graded this low and the skeptic medium. It stays medium, because a false red and a wrong list are more than cosmetic.

**Fix (the skeptic's class-level fix; the finder's proposal was judged instance-only).** Make the landed point a set.

- Read `git merge-base --all HEAD <tip>` once in `derive_landed_point`, and have every consumer use the set.
- The leg lists `rev-list <all bases> ^mark`. A mark, a row's commit and its landing are accepted when any base holds them. `derive_landing` walks from every base.
- Where there is more than one base, no single settled copy or end mark exists. `--debt-write` then leaves the file as it is, says so and exits 0, and a later linear landing files the rows.

The finder's proposal was to test ancestry against both HEAD and the tip, or to pass every base to `rev-list`. It cures only the readers of the mark: `write_debt_file` would still take its settled copy, its end mark and its landing walk from one base.

**Left shift.** Add a self-test arm over the criss-cross graph for the leg and both debt verbs (`routed-commits selftest`). The class has no checklist entry, so add one: ask of each `git merge-base` whether its reader is right when there are two.

**Disposition:** `new:one-merge-base-read-as-the-only-one`.

### M4 · MEDIUM · With two remotes, `--prepare` never writes the debt file and does not say so (id 6)

**Where:** `tools/memory-tree/routed_commits.py@40515607:1137`, reached from `tools/push-main.sh@40515607:2155`.

**What is wrong.** The lander resolves its remote from the branch's configuration, then detaches HEAD in `write_prepared_merge` and runs `regen.py --write` while detached. It does not pass on the remote it resolved. `--debt-write` asks for the remote again. With two remotes, a detached HEAD and no `GOV_REMOTE`, that second resolution refuses. The verb then writes nothing and exits 0. `regen.py` prints a write's output only when it fails, so nobody sees the skip.

**Consequence.** A maintainer with `origin` plus an `upstream` or a mirror lands through `--prepare` every time, and the debt file is never created or its mark never moves. Every later leg run prints a bad landed commit under LANDED with `a later landing files it`, which is not true there, and grades the same history again. The spec accepts exit 0 in this state because a later landing files the rows, but with `--prepare` every landing is detached. Nothing blocks and no bad commit passes the push, so the effect is contained. The commit-msg check of the same merge falls back to the local default branch for the same reason, or does not run where there is none.

**Evidence.** In a scratch repository with two remotes, `row_grammar.resolve_remote` answered `origin` on the branch and refused with `cannot choose a remote` once detached.

**Fix (judged sound by the skeptic).** Hand the resolved remote to what the lander starts while detached. In `run_regen`, use `out=$(GOV_REMOTE=$remote "$py" "$top/$dir/regen.py" --write 2>&1)`. In `write_prepared_merge`, use `GOV_REMOTE=$remote git merge --no-ff ...`. Or export `GOV_REMOTE` once, right after `remote=$RR_REMOTE`. The lander already passes it to `verdict_backends.py`.

**Left shift.** Add a fixture to `tools/push-main.test.sh` (`push-main self-test`) with a second remote, `branch.<b>.remote=origin`, `GOV_REMOTE` unset and one landed bad commit. Run `--prepare` and assert that the prepared merge's tree holds that commit's row in `memory/project/routed-debt.txt`. It is red today.

**Disposition:** `class:decision-re-derived-by-a-second-process`.

### M5 · MEDIUM · Once the debt file has landed, `--debt-check` passes over a cut log (id 13)

**Where:** `tools/memory-tree/routed_commits.py@40515607:1204`.

**What is wrong.** TOOL-aLapsedWaiver-3 (S5, AC16 and the state table of its section 4) requires both debt verbs to exit 2 when the log holds fewer commits than git counts. Only `--debt-write` compares the two. `--debt-check` reads only the commits of rows that have not landed. After any landing every row has landed, so it makes no log call and nothing is compared. The AC16 arm passes because its fixture has no landed debt file, a state that ends with the first landing of that file.

**Consequence.** `regen.py --write` reads a failed write beside a passing check as `declined ... its check reads fresh` and goes on. A landing with a truncated log therefore does not stop as the spec promises. It lands with the mark and the rows unmoved and calls the file fresh. The next good landing files the rows, so the effect is contained.

**Evidence.** With one commit dropped from the log and the landed copy equal to the working copy, `--debt-check` printed `30 row(s), 0 judged · clean` and returned 0. `read_whole_range` raised over the same log, with 108 commits (PINNED 2026-12-25) parsed against 109 counted.

**Fix (the skeptic's class-level fix; the finder's proposal was judged instance-only).** In `check_debt_file`, run the guard before the return for an absent file, right after `read_debt_state` gives a landed point. Parse the working copy, where no file gives no marks. Take its mark only where it is single and an ancestor of the point. Then call `read_whole_range(repo, ["--no-merges", point, *([f"^{mark}"] if mark else [])])` and discard the result.

The finder's proposal runs the same guard after the marks are parsed. It cures the landed file alone: a first landing with a cut log and no debt file would still be reported as declined.

**Left shift.** Run the cut-log case of AC16 (`routed-commits selftest`) in two states: a landed debt file whose mark is one landing behind, and no debt file at all.

**Disposition:** `class:fixture-plants-a-state-no-writer-makes`.

### M6 · MEDIUM · No test takes a guarded file through a passing freshness check (id 7)

**Where:** `tools/memory-tree/routed_commits.py@40515607:827`, with the trigger at line 824 of the same blob.

**What is wrong.** Unit 1 leaves a fresh generated file out of both limits: L1, the size, and L2, the guarded paths. Only the L1 half has a test. The one passing commit of the AC13 fixture changes no guarded path, and its one guarded case expects L2 to stay refused.

**Consequence.** Delete `held = [p for p in held if p not in fresh]`, or cut `held or` from the condition on line 824, and every arm stays green. Good red fixes that re-render a guarded role file, which are a main case for this unit, would be refused again at the commit and at the push. The code is correct today.

**Fix (judged sound by the skeptic).** In the `freshgen` fixture, add a guarded output that the first parent declares as generated, for example a path listed in `guarded-paths.txt` whose `[check]` compares it with `src/in.txt`. Add one small commit that re-renders it, expected to exit 0 with no L2. Add one hand edit of it, expected to give L2 with `counted, its check did not pass`.

**Left shift.** The arms above are the gate (`routed-commits selftest`). See them red by cutting line 827, then by cutting `held or` on line 824.

**Disposition:** `class:filter-term-no-fixture-reaches`.

### M7 · MEDIUM · No test covers the remote the push hook passes, or the line about commits left out (id 8)

**Where:** `.githooks/pre-push@40515607:1077`, and the output branch at line 1080 of the same blob.

**What is wrong.** The hook passes `GOV_REMOTE=$push_remote` to the grader, and on exit 0 it prints the line that says what a local default branch left out. No arm of the hook's suite reaches either. The fixture has one remote and the suite exports `GOV_DEFAULT_BRANCH=main`, so the grader finds `refs/remotes/origin/main` with or without the hook's value.

**Consequence.** If the value were lost, a clone with two remotes and a detached HEAD would fall back to the local main. A bad commit on local main would then be left out of the grade and published with exit 0. Cutting that line, the only visible sign, reds nothing either. The hook is correct today.

**Fix (judged sound by the skeptic).** Add two arms to the `rl` block of `.githooks/pre-push.test.sh`, before the block stubs the kit.

- Add a second remote, detach HEAD, put a `fix: a` commit on local main that origin/main lacks, and push it to origin. Expect a `routed-commits` refusal. It is red with the `env` prefix cut.
- With no `refs/remotes/origin/main`, expect the ` left out, on refs/heads/main` line in the push output. It is red with the case arm on line 1080 cut.

**Left shift.** The arms above are the gate (`pre-push self-test`).

**Disposition:** `class:fixture-value-equals-the-fallback-it-must-tell-apart`.

### M8 · MEDIUM · No test covers the debt verbs where there is nothing to do (id 9)

**Where:** `tools/memory-tree/routed_commits.py@40515607:1134`, with the sibling guards at lines 1131 and 1140 of the same blob.

**What is wrong.** `read_debt_state` answers "nothing to do" with exit 0 when a conf key is blank, when there is no `.memory-tree.conf`, and when HEAD holds nothing that has landed. No arm reaches any of the three.

**Consequence.** The kit ships both debt verbs as a `[[generated]]` row, so every adopter's `regen.py` runs them. If one of these guards broke, both verbs would exit 2 for an adopter that has not armed the check, and regeneration and the lander's regenerate step would fail there. This repository is armed, so its own bar cannot show it. The code is correct today.

**Fix (the skeptic's class-level fix; the finder's proposal was judged instance-only).** Beside the AC16 arm, run both verbs over each such state: `ROUTED_PATHS` blank, `ROUTED_COMMIT_CUTOFF` blank, `.memory-tree.conf` removed, and a HEAD that is an orphan of the default branch and holds a spec. Assert exit 0, the state's own line (`blank or absent` or `nothing here has landed`) and an unchanged debt file.

The finder's proposal covers the two blank keys and the orphan HEAD. It leaves out the missing conf, which is a separate guard on line 1131.

**Left shift.** The arms above are the gate (`routed-commits selftest`). See them red by removing the key loop, by calling `load_conf` without the `is_file` guard, and by dropping the empty-point branch of the return.

**Disposition:** `class:refusal-branch-with-no-arm`.

### M9 · MEDIUM · No test covers the cut that keeps a verbose commit's diff out of the message (id 10)

**Where:** `tools/memory-tree/routed_commits.py@40515607:1397`.

**What is wrong.** `git commit -v` hands the hook the message, a scissors line and the whole diff. `check_commit_message` cuts the text at the scissors line. The hook now grades every commit, and no fixture message holds a scissors line.

**Consequence.** Without the cut, a `Red-fix:` trailer that stands only in the diff text would be read as the commit's own. The hook would admit a commit whose recorded message has no trailer, and the push would refuse it later.

One part of the finding is corrected. It also said a good red fix made with `-v` would be refused. The skeptic found that would not happen with git's default comment string, because git's own trailer parse stops at the scissors line and one passing reading admits the commit.

**Fix (judged sound by the skeptic).** In the `msgrules` arm, add a message whose only unit id or trailer stands below the scissors line, expected to be refused. That one goes red when the cut is removed. Also add a message with a valid `Red-fix: leg one` trailer, the scissors line and a diff-like tail, expected to pass. It stays green either way, so it is a control.

**Left shift.** The arm above is the gate (`routed-commits selftest`).

**Disposition:** `class:filter-term-no-fixture-reaches`.

### M10 · MEDIUM · No test covers two rules of `regen.py --fresh` (id 11)

**Where:** `tools/run-gates/regen.py@40515607:615`.

**What is wrong.** `--fresh` drops a row whose `when` condition does not hold. Where several rows cover one path, it requires every check to pass. The fixtures declare no `when`, and no graded path has two checks to combine.

**Consequence.** The memory-tree kit ships two rows with a `when`, so this code runs in production. If the `when` rule were dropped, or one passing check of two were enough, a hand edit could read as fresh and leave both red-fix limits, and no arm would go red. The code is correct today.

**Grade.** The finder graded this low and the skeptic medium. It stays medium, because the untested rules decide what the limits count.

**Fix (judged sound by the skeptic).** Extend the 1t-f fixture of `tools/run-gates/run-gates.test.sh`. Add a kit whose row carries a `when` that does not hold, and expect no line for its path. Add one path declared by two rows of which one check fails, and expect `counted · … check:`. Put the failing row second, or reading only the first check would still pass.

**Left shift.** The arms above are the gate (`run-gates canary`). See them red by dropping the `when` filter, then by reading only the first check.

**Disposition:** `class:filter-term-no-fixture-reaches`.

### M11 · MEDIUM · No test covers the commit hook where the kit or python is missing (id 12)

**Where:** `.githooks/commit-msg@40515607:185`, and the python branch at line 187 of the same blob.

**What is wrong.** Two branches print that the check did not run and let the commit go on: one where the memory-tree kit is missing, one where no python launcher resolves. They used to be reached only by a message with a `Red-fix:` line. They now run on every commit, and no suite asserts either line.

**Consequence.** If either branch began to refuse, or went silent, it would affect every commit of an adopter without the kit or on a machine without python, and nothing would show it. The code is correct today.

**Grade.** The finder graded this low and the skeptic medium. It stays medium, because the branches now sit on the path of every commit.

**Fix (judged sound by the skeptic).** In F12 of `tools/memory-tree/transition-audit.test.sh`, move `routed_commits.py` aside and commit a routed change. Expect the commit made and exactly one `the memory-tree kit is not under` line. Repeat with a PATH that resolves no python, and expect the `no python launcher` line.

**Left shift.** The arms above are the gate (`transition-audit arms`). See each red by adding an `exit 1` to its branch.

**Disposition:** `class:refusal-branch-with-no-arm`.

### L1 · LOW · A fifth file names the retired key, and AC8 allows four (id 14)

**Where:** `tools/govkit/fixtures/release-0/plants.toml@40515607:131`.

**What is wrong.** AC8 of TOOL-aLapsedWaiver-3 says a search for `ROUTED_COMMIT_WAIVED` outside `memory/builds` lists four places "and no other file". The last commit of the range added a fifth, the upgrade walk's sample adopter. No deviation record names it, and the spec's "Files touched" does not list it.

**Consequence.** The criterion's own command contradicts the claim that it is met. Behaviour is unaffected: the file only feeds the upgrade walk, and nothing reads the key any more.

**Fix (judged sound by the skeptic).** Keep the plant. Add a deviation record for TOOL-aLapsedWaiver-3 that names `plants.toml`, and extend AC8's list and "Files touched" with it in the spec fold that is already owed.

**Left shift.** No leg re-runs a criterion's command after a later commit of the same unit. The class has no checklist entry, so add one: when a commit adds a file after a criterion was observed, re-run each criterion that lists files.

**Disposition:** `new:closed-file-list-outgrown-by-a-later-commit`.

## Where the fixes land

| file | items |
|---|---|
| `.githooks/pre-push` | H1, M1 |
| `.githooks/pre-push.test.sh` | H1, M1, M7 |
| `tools/memory-tree/routed_commits.py` | H1, M2, M3, M5 in the code; M2, M3, M5, M6, M8, M9 in its self-test |
| `tools/memory-tree/commit_trailers.py` | H1 |
| `tools/push-main.sh` and `tools/push-main.test.sh` | M4 |
| `tools/run-gates/run-gates.test.sh` | M10 |
| `tools/memory-tree/transition-audit.test.sh` | M11 |
| `help/commit-checks.md` | M2 |
| the spec and a deviation record of TOOL-aLapsedWaiver-3 | L1 |

review-shape kind=diff-review round=1 intensity=full at=synth raw=14 confirmed=13 refuted=1 merged=0 unverified=0 blocker=0 high=1 medium=11 low=1 agents=11 out-tokens=120760 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=1 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | .githooks/pre-push@405156073c:1083 | high | high | confirmed | Read .githooks/pre-push:1063-1084. The whole ref goes to one --grade-commits call, and the `2:*` arm only prints and never sets _rl_dead. read_listed_commits calls read_commits, which does raw.split('\x1e') and raises ValueError on a wrong field count; read_logged_commits turns that into a Refusal, and main returns 2. Re-run with a stub runner: one good record gave 1 commit, and a good record plus one with \x1e in its subject raised 'the log stream ends inside a commit record'. `git stripspace --strip-comments` keeps the \x1e byte, so a message can carry it. At the base the hook listed only Red-fix commits and ran --red-fix-limits once per sha, so an over-limit commit A was refused and the docs commit B was never read. That is a regression for the over-limit Red-fix case. The unspecced product change in the claim was not graded by the base push hook, so that half is a hole in the new check rather than a lost refusal. The path is narrow: A must have passed commit-msg by an amend, a rebase or a cherry-pick, and B needs a control byte. The fix gives a post-rules Refusal an exit that the hook's `*)` arm refuses. That covers every unreadable-commit cause and keeps exit 2 for an unarmed conf or an older kit, and the refused commit can still be rewritten on its branch. | sound | - | new:one-unreadable-item-voids-the-batch-verdict |
| 2 | security | tools/memory-tree/routed_commits.py@405156073c:1311 | high | - | refuted | The consequence is pre-existing. The mechanism is as described: check_merge_commits reaches read_fresh_outputs, which runs regen.py --fresh on the incoming commit. But the base already runs the merged branch's code at the same moment. In a scratch repository I saw that git has written the incoming files to the work tree when commit-msg runs with MERGE_HEAD present. The base commit-msg hook, on every such merge, sources $top/tools/lib/resolve-python.sh and refuse-wrong-shell.sh and runs $top/tools/memory-tree/transition_audit.py --staged, and also runs commit_keys.py and unattended.sh from $top where those are armed. All of these are the merged tree's copies, run with the user's full rights. So a fetched branch that edits any of them already got code execution on a plain merge, with no Red-fix commit needed. The finding's premise that before this change only 'the working tree's programs' ran overlooks that this tree is already the merged one. The proposed fix would close only the --fresh path and leave those programs running from the merged tree. | instance | - | - |
| 3 | security | .githooks/pre-push@405156073c:1063 | medium | medium | confirmed | Re-ran the hook's exact listing in this worktree: 16 commits with GIT_LITERAL_PATHSPECS=0 and 0 lines with GIT_LITERAL_PATHSPECS=1. `git --literal-pathspecs` exports GIT_LITERAL_PATHSPECS=1 to its child processes, checked through a shell alias. The unset at .githooks/pre-push:109 names eight variables and none of the four pathspec ones, and line 1069 is `[ -n "$_rl_new" ] \|\| continue`, so the check is skipped with no message. The base listing at its line 1059 had no pathspec, so the hole is new. It needs an unusual exported variable, and a default-branch landing is still graded by the leg, so the effect is contained. Adding the four names to the one unset covers every pathspec in the hook and its children, and matches the kit's own GIT_ENV_LEAKS list. | sound | - | class:inherited-env-retargets-a-check |
| 4 | correctness | tools/memory-tree/routed_commits.py@657d9cf2:1400 | medium | medium | confirmed | check_commit_message goes to the merge arm only while MERGE_HEAD exists. For `git commit --amend` on a merge it does not, so check_text builds a commit with `commit-tree tree -p HEAD`: one parent, with the staged routed paths. check_commit_rules then skips its `len(parents) >= 2` branch, and a subject with no id gives `names no unit`, exit 1, which .githooks/commit-msg turns into a refusal. The leg and the push count the real two-parent commit as a merge and never grade it. At the base the hook called the verb only when the message held a `Red-fix:` line, so the refusal is new. The specs and help/commit-checks.md name only amends that pass wrongly. Neither `Where it refuses more than it should` list holds this case, so it is not a named limit. The effect is contained: the author can redo the merge or name a unit. The fix cures the usual `--no-edit` amend, and a false match on a non-amend commit is still graded at the push. An amend that also edits the subject needs the fix's documented way out. | sound | - | class:commit-time-diff-blind-to-amend |
| 5 | correctness | tools/memory-tree/routed_commits.py@657d9cf2:1083 | low | medium | confirmed | I rebuilt the criss-cross graph with commit-tree. `git merge-base F2 M2` printed F1 alone, `--all` printed F1 and M1, and `merge-base --is-ancestor M1 F1` exited 1. derive_landed_point keeps that single line. check_debt_file then reports a mark at M1 as `it names no commit that has landed`, which is false, and exits 1. The leg drops that mark, and landed commits held only through M1 appear in neither the UNLANDED nor the LANDED list. The spec defines the landed point as `the merge base` and does not name this limit. It is a false red on an uncommon history that `--debt-write` clears, so the effect is contained. The fix covers the readers of the mark. It leaves write_debt_file taking its settled copy, its end mark and derive_landing's walk from one base, so the write can still omit rows and commits held only through the other base. | instance | - | new:one-merge-base-read-as-the-only-one |
| 6 | seams | tools/memory-tree/routed_commits.py@657d9cf2:1137 | medium | medium | confirmed | write_prepared_merge runs `git checkout --detach "$R"`, then `git merge`, then run_regen, and checks the branch out again only at the end. run_regen starts regen.py with no GOV_REMOTE, and the lander exports it nowhere; it passes it only to verdict_backends.py. regen.py's run_command hands on the plain environment. I ran row_grammar.resolve_remote in a scratch repository with two remotes and branch.b.remote=origin: on the branch it answered `origin`, and detached it refused with `cannot choose a remote`. resolve_landed_tip then returns a reason, read_debt_state answers `nothing written`, and the verb exits 0. run_writes prints an item's output only on failure, so the skip is silent. The spec accepts exit 0 in this state on the ground that a later landing that reads the remote's ref files the rows. With --prepare no landing does so, because each one is detached, and the spec does not name that. Nothing blocks and no bad commit passes the push, so the effect is contained. Passing the resolved remote to both run_regen and the merge cures every detached step that asks the ladder in this diff. | sound | - | class:decision-re-derived-by-a-second-process |
| 7 | verification | tools/memory-tree/routed_commits.py@657d9cf2:827 | medium | medium | confirmed | Read every arm that reaches check_red_fix_limits. In `freshgen` the only commit whose generated file passes its check ('fresh') changes src/in.txt and src/out.txt, neither guarded. The one guarded case expects L2 to stay refused. The AC6 stub arm counts the asks with an empty guarded list ([[]]), so it covers only the size trigger of line 824. The aNimbleMend-10 and aTemperedLane-2 L2 arms hold no generated row. So deleting line 827, or cutting `held or` on line 824, changes no asserted result. The code itself is correct today, so the effect is contained to an unguarded regression. The exemption came in with this diff. Fix: a guarded output declared at the first parent, with a small re-render, gives a false L2 under either cut, and the hand edit holds the other direction. | sound | - | class:filter-term-no-fixture-reaches |
| 8 | verification | .githooks/pre-push:1077 | medium | medium | confirmed | Read the whole `rl` block of pre-push.test.sh. It has one remote, origin, and the suite exports GOV_DEFAULT_BRANCH=main, so resolve_landed_tip gives refs/remotes/origin/main with or without the hook's `env GOV_REMOTE`. No arm asserts ` left out, on refs/heads/`. The selftest covers the Python ladder and check_published_commits only, with the environment set by the test. The consequence holds in the code: on a detached HEAD with two remotes the ladder refuses, the local main answers, and check_published_commits drops every commit it holds and exits 0. The hook is right today, so this is a coverage gap. Fix: with GOV_DEFAULT_BRANCH=main and two remotes, the first arm is refused only while GOV_REMOTE is passed, and the second prints the line only through the case arm on line 1080. Both must sit before the block stubs the kit. | sound | - | class:fixture-value-equals-the-fallback-it-must-tell-apart |
| 9 | verification | tools/memory-tree/routed_commits.py@657d9cf2:1134 | medium | medium | confirmed | Every debt fixture is built by build_debt_repo, whose conf always arms ROUTED_PATHS and ROUTED_COMMIT_CUTOFF. The idle arms (debt11, debt14n) reach only the 'remote's default branch cannot be read' exit, and AC16 reaches only Refusals. No other suite calls --debt-write or --debt-check. So the blank-key exit, the absent-conf exit and the 'HEAD holds no commit of' exit of read_debt_state are all unasserted. kit.toml ships both verbs as a [[generated]] row, so a regression would exit 2 in an unarmed adopter's regen. Fix: it covers the two blank keys and the orphan HEAD, but it omits the absent .memory-tree.conf, which the finding itself names. That is a separate guard, the `is_file() else {}` on line 1131, because load_conf refuses a missing conf. | instance | - | class:refusal-branch-with-no-arm |
| 10 | verification | tools/memory-tree/routed_commits.py@657d9cf2:1397 | medium | medium | confirmed | SCISSORS_RE and its split at tools/memory-tree/routed_commits.py@657d9cf2:1397 are new: the base file has neither. A grep for scissors, '>8', 'commit -v' and 'verbose' over routed_commits.py, the memory-tree and run-gates suites and .githooks finds only the constant, its comment and the one use. The msgrules arm (2393-2433) grades one-line messages with no scissors line. The stated impact is only half right. I piped a message with a valid trailer, a scissors line and a diff through git: with no split, the raw candidate still parses `Red-fix: leg one`, because git stops at the scissors itself, and only the stripspaced candidate loses it. Since one passing candidate admits the commit, the false refusal would not occur with git's default comment string. The other direction is real: with the trailer only below the scissors, the stripspaced candidate parses it as `Red-fix: leg one`. Without the split the hook would admit a commit whose recorded message has no trailer, and the push would refuse it. So a load-bearing line on every commit has no check, with a contained effect. Fix: the message with its trailer only below the scissors goes red when the split is removed. The message with a valid trailer above stays green, so it is a harmless control. | sound | - | class:filter-term-no-fixture-reaches |
| 11 | verification | tools/run-gates/regen.py@fa9b453c:615 | low | medium | confirmed | tools/run-gates/regen.py@fa9b453c:612-630 is new code. It drops rows whose `when` does not hold and requires every remaining check to pass. The 1t-f to 1t-j fixtures (tools/run-gates/run-gates.test.sh@d5b861fb:945-1000) have three kits with one row each, no `when` and distinct paths. The freshgen fixture of AC13 in routed_commits.py declares no `when`. Its only paths covered by two rows are in commits that change kit.toml, and the rows are read at the first parent, so two checks are never combined. The govkit w54 arms cover check_when and the staged list, not --fresh. tools/memory-tree/kit.toml@ba08aaa4:781 and 790 ship real `when` rows, so this path is live, and a regression would let a hand edit leave L1 and L2 with no arm red. No wrong result exists today, so the effect is contained. Fix: a disabled row yields no line, since the path never enters `said`, and a failing check among two yields `counted`, so both fixtures match the code. The failing row must be the second one for the first-check-only staging to go red. | sound | - | class:filter-term-no-fixture-reaches |
| 12 | verification | .githooks/commit-msg:185 | low | medium | confirmed | commit-msg:184-187 now runs on every commit and merge. At the base the same two branches sat behind a grep for a Red-fix: line. A grep over every *.test.sh and selftest file finds 'routed-commits check did NOT run' from this hook only for exit 1 and exit 2 (tools/memory-tree/transition-audit.test.sh@8df360c8:661, 666, 669). The straggler-guard and pre-push matches are the pre-push hook's own line. Neither 'the memory-tree kit is not under' nor the commit-msg 'no python launcher resolves' line is asserted anywhere, so a branch that began to refuse or went silent would go unseen. The present code prints and goes on, so this is a missing check and not a live fault. Fix: F12 already swaps routed_commits.py and commits through the real hook, so moving the file aside and hiding python reach exactly the two branches, and an added exit 1 would turn each arm red. | sound | - | class:refusal-branch-with-no-arm |
| 13 | intent | tools/memory-tree/routed_commits.py@657d9cf2:1204 | medium | medium | confirmed | Read check_debt_file, read_debt_state, read_history_rules and read_whole_range. Only write_debt_file calls read_whole_range. The check reads only rows that the copy at the landed point does not hold, so with every row settled it makes no log call. I re-ran the probe with one commit dropped from the log. With the landed copy patched to equal the working copy, the check printed `30 row(s), 0 judged · clean` and returned 0. With the rows unsettled it raised a Refusal, and read_whole_range raised one too (108 parsed against 109 counted). The spec's state table and AC16 require exit 2 from both verbs. The spec gives the reason: regen.py reads a failed write beside a passing check as declined and goes on, which run_writes does. The AC16 arm commits no debt file in its fixture, so it exercises only the unsettled state. The effect is contained, because the mark does not move and a later good write files the rows. The proposed fix cures the cited state. It sits after the marks are parsed, and the check returns 0 earlier where the file is absent, so a first landing with a cut log is still reported as declined. The state table puts the cut log ahead of that case. | instance | fixture-plants-a-state-no-writer-makes | class:fixture-plants-a-state-no-writer-makes |
| 14 | intent | tools/govkit/fixtures/release-0/plants.toml@e20fdd6f:131 | low | low | confirmed | I ran the AC8 command at the tip. It lists five files, the fifth being tools/govkit/fixtures/release-0/plants.toml, whose routed-waiver plant sets ROUTED_COMMIT_WAIVED. AC8 names four places and says `no other file`. A search of the unit's spec and of its deviation records 7 to 9 finds no mention of the plants file or the fixture, so the owed fold of known deviations does not cover it. Behaviour is unaffected: the plant is upgrade-walk input and no reader of the key is left. Recording the deviation and extending AC8 and Files touched brings the criterion and the tree into agreement. | sound | - | new:closed-file-list-outgrown-by-a-later-commit |
