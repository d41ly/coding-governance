**Serves:** diff-review TOOL-aCountedHours-36 TOOL-aCountedHours-37 TOOL-aCountedHours-38 TOOL-aCountedHours-39
**Caused-by:** TOOL-aCountedHours-36

# Diff review, round 1: TOOL-aCountedHours-36 to 39, cutting the waiting out of an unattended build

Tier-2 · 2026-12-23 · on `branch/focused-bell-ce5720` · adversarial fan through `tier2-review.js`: 5 finder lenses (`gov-reviewer`), 4 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). The four units are reviewed as one change:

- **Unit 36:** `read_open_passes` asks a unit's status before it walks the history.
- **Unit 37:** `pass-legs.sh --at <rev>` checks a finished commit in a worktree of its own, while the build goes on.
- **Unit 38:** `check_path_held` decides whether a path a pass did not declare is held by something else. The commit check, the pass-tree merge and check 23 at the close all ask it. A path nothing holds is admitted and named.
- **Unit 39:** `--plan <slug> --paths` prints a `start:` line naming at most two units that may be in flight at once.

Line refs are pinned to blobs at the reviewed sha `84f4ba56`.

**Reviewed range:** `f1586b8340353877e3dc1487bcf111c3a41c7179...84f4ba563b4df7f05ae3ccadccb9ae37c8a83ba1`. **ROUND 1.**

## Verdict: BLOCKED

One defect blocks, found by two lenses. After `push-main.sh --prepare`, check 23 looks at the wrong moment in history. It then counts writes that the commit check rightly admitted, and the run cannot land or repair them.

Four items are HIGH:

- H1: a held path declared in another letter case, or with backslashes, is answered free.
- H2: the driver suite expects 6 call lines where the shipped driver has 8, so it reds on correct code.
- H3: the commit check and check 23 disagree about a pass dispatched for a unit already closed.
- H4: a pass that ended with no commit still counts as in flight, and the texts tell the run to wait for it.

Seven items are MEDIUM:

- M1: a failed `kill -0` is enough to delete the worktree of a check that may still be running.
- M2: a failed git read is answered as "nothing is held".
- M3: three commit-check arms can no longer fail for the defect they name.
- M4: the rule that keeps an old red from overwriting a newer green has no arm.
- M5: no text says when to fix a red while another unit is being built in the same tree.
- M6: the rebase remedy does not say the commit must be checked again.
- M7: the hand-out states two different rules for which units to start.

## Review shape

Intensity **full** · raw **16** · confirmed **13** · refuted **2** · merged **1** · unverified **0** (0 uncertain) · precision **0.88**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 4 | 2 | 1 | 1 | 0 | 0 | 0.75 |
| intent | yes | 5 | 4 | 1 | 0 | 0 | 0 | 0.80 |

The 13 confirmed findings form **12 items**. B1 holds ids 4 and 6. Every other item holds one finding.

Adjudicated, by item: **1 BLOCKER · 4 HIGH · 7 MEDIUM · 0 LOW** (12 items).
Adjudicated, by raw confirmed finding: **2 BLOCKER · 4 HIGH · 7 MEDIUM · 0 LOW** (13 findings).

Every finding keeps its binding grade.

### Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 4/4 returned, 0 DIED.
- Verdict hygiene: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 1 duplicate refutation counted as a merged confirmation (id 8, into id 5), 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 8 judged sound, 2 judged UNSOUND, 3 judged INSTANCE-ONLY (each cures the cited instance and leaves its class standing), 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 2 RE-GRADED by the skeptic (ids 1 and 9, high to medium).
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: supplied for security, correctness, seams, verification and intent.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: 5 spec documents supplied as `specs`, beside the range's commit messages.
- Checklist: 91 items, acquired by the harness from `--for-diff` over the range, each assigned to exactly one of 5 lenses: security 19, correctness 18, seams 18, verification 18, intent 18.
- By design: the caller's byDesign, and 2 invariants from the checklist's by-design block.
- Shown to synthesis: 2 refuted findings and 0 same-address pairs. Ids 11 and 13 are twins of nothing confirmed.
- Dispositions: unclassed is `refuse`. 91 class slugs were handed, and 258 leg names were read from `tools/gate-legs.json`.

No lens or batch died, and no verdict was demoted or discarded.

## BLOCKER

### B1. After `--prepare`, check 23 counts writes the commit check rightly admitted (ids 4, 6)

- **Where:** `tools/unattended/check-unattended.sh@2f31ad5c:4565` (`scan_held_writes`). The merge it misreads is made by `write_prepared_merge`, `tools/push-main.sh@e831cd13:2204`.
- **What is wrong:** to ask whether a write was held when it landed, the function finds the commit where the pass joined the run's branch and takes that commit's first parent, P. It finds it by following first parents from HEAD. `push-main.sh --prepare` makes a merge whose first parent is the default branch's tip and whose second parent is the run's branch. From that HEAD, every pass of the run seems to land at that one merge, and P is the default branch's tip. Two answers then go wrong:
  - The history up to P holds none of the run's commits, so every overlapping sibling pass reads as still open, even one that closed before the write.
  - The "changed side by side" test compares against what the default branch changed. A free path that the default branch also changed then reads as changed on the run's branch.
- **Seen:** both skeptics reproduced it in a scratch repo. Unit 2 declares and commits `stray`, unit 1 later writes `stray` undeclared, and main moves by one commit. On the run's branch the answer is `held=[] free=[ stray]`. After the prepared merge it is `held=[ stray (declared by U2)] free=[]`.
- **Consequence:** this is the normal close. `.unattended.conf` sets `LANDER_MODE="in-place"`, and the protocol orders `--prepare` and then `--close` over that merge. `UNDECLARED_WRITE_BUDGET` is `"0"`, so a single such write fails check 23. The write is already committed, so an unattended run cannot repair it and cannot land. The range mode does not help, because the pass commits are not on the advertised tip.
- **Fix, one for both findings:**
  1. When the landing found is a merge whose first parent is already on the advertised default-branch tip, step to its second parent and repeat the walk from there. This is the question `check_adv_reaches` asks, with `ADV_HEAD` resolved.
  2. Do the same when the landing's first parent does not contain the pass's dispatch anchor.
  3. Stop at a landing whose first parent is on the run's own line, or at the pass commit itself, where P is its first parent.
- **Arms to add, each expecting `UNHELD` and no `check 23 FAILED`:**
  - a prepared merge over an advanced default branch, with the anchor after the fork point;
  - the same, with the anchor equal to the run's base;
  - the same, where the default branch also changed the free path.
- **How each fix was judged:** id 6's was judged SOUND by the skeptic, and it tests the advertised tip. Id 4's was INSTANCE-ONLY: the finder's proposal tests the dispatch anchor alone. An anchor can be the fork point itself, as in `memory/builds/aJoinedCanon/RUN.md`, and the default branch contains that commit, so the walk would stop in the wrong place. The fix above is the class-level one.
- **Left-shift gate:** those three arms in `tools/unattended/check-unattended.test.sh`, each seen red on the shipped code first. For the class, build the UNHELD fixtures so that each is asked twice, on the run's branch and on its prepared merge, with one expected answer.

## HIGH

### H1. A held path declared in another letter case or with backslashes is answered free (id 3)

- **Where:** `tools/unattended/lib-unattended.sh@1a616fe6:1375` (`check_path_held`).
- **What is wrong:** the function compares path spellings byte for byte. On Windows, `Tools/lib/x.sh`, `tools\lib\x.sh` and `tools/lib/x.sh` name one file. `--dispatch` accepts all three spellings in a declaration, and nothing in the kit reads `core.ignorecase`, which is true in this clone.
- **Seen:** for the path `tools/lib/x.sh`, a sibling row declaring `Tools/lib/x.sh` or `tools\lib\x.sh` is answered free. The row `tools/lib/x.sh` is answered held.
- **Consequence:** before this change, an undeclared path was refused at the commit whatever a sibling had declared. Now the commit check admits it and says no other open pass holds it, which is false. The merge and check 23 ask the same function and repeat the wrong answer. The `start:` line can also name the two units together. It needs a misspelled declaration, so the path is narrow.
- **Fix (judged SOUND by the skeptic):**
  1. Have `--dispatch` refuse a `--writes` path that holds a backslash.
  2. Have it refuse a path that matches a tracked path or directory only when letter case is ignored, and name the tracked spelling.
  3. Where `core.ignorecase` is true, fold case on both sides of the `overlaps` calls in `check_path_held`.
- **Left-shift gate:** two arms in `tools/unattended/unattended.test.sh`, one sibling row in another letter case and one with backslashes. Each expects held or a dispatch refusal.

### H2. The driver suite expects 6 call lines where the shipped driver has 8 (id 5)

- **Where:** `tools/unattended/unattended.test.sh@b1fe32e8:10423`, with the pinned `"6"` on line 10424.
- **What is wrong:** the arm `the driver's six readers call it or read_open_passes ...` counts the lines of `unattended.sh` that call one of two shared readers. Unit 38 set the number to 6. Unit 39 then added two such lines in `print_start_line`, and the count is now 8. The skeptic ran the arm's own pipeline at `84f4ba563b` and got 8.
- **Consequence:** the arm has no condition around it, so the suite reds on a correct driver the first time it runs whole. That blocks any closing or landing bar that includes it.
- **Fix (judged SOUND by the skeptic):** set the expected value to `"8"`. Reword the title to match: eight call lines, two of them in `print_start_line`. Confirm with the same pipeline. The two arms after it count other things and stay as they are.
- **Left-shift gate:** the arm is its own gate once corrected. For the class, compare the names of the calling functions against a list in the arm, so a new reader reds with its name and not with a bare number.
- **Merged duplicate:** id 8 (verification) reports this same line and the same stale number. The harness counts it as merged into id 5.

### H3. The commit check and check 23 disagree about a pass of a unit already closed (id 7)

- **Where:** `tools/unattended/unattended.sh@9abff322:20081` (`read_sibling_declarations`), against the release lookup at `tools/unattended/check-unattended.sh@2f31ad5c:4707` and `scan_held_writes` below it.
- **What is wrong:** the two sides use different rules for when a pass is open.
  - The commit check and the merge drop every pass of a unit whose spec reads CLOSED or WONTDO, so that pass holds nothing.
  - Check 23 releases such a unit only if it has no pass commit and its spec was closed inside that pass's own window. A unit closed before it was dispatched again gets no release, so check 23 says its paths are held.
- **Consequence:** unit X closes and is dispatched again on path `p` for a fix pass. While that pass is open, unit Y commits `p` undeclared. The commit check admits it, saying no other open pass holds it. At the close, check 23 counts the same write, and the run fails at budget 0 over committed history. The comment on `check_path_held` says the commit, the merge and the close cannot answer three ways. The path is narrow: where `ROUTED_PATHS` applies, the builder must set the spec back to INPROGRESS before it writes, and that restores the hold.
- **Not run:** the skeptic judged this from the source and did not run the history end to end.
- **Fix (the finder's was judged INSTANCE-ONLY; this is the skeptic's class-level fix):** make check 23 use the commit check's rule at the landing. In `scan_held_writes`, once P is known, also drop any sibling row whose unit's spec reads CLOSED or WONTDO at P, read from the P tree. Do so whether or not the row has a pass commit, and wherever the closing lies relative to its anchor. Keep the existing release handling for deferred units.
- **The finder's proposal cures the cited instance alone.** It covers a unit already closed when it was dispatched again. It misses a spec committed as CLOSED before its own unit's pass commit.
- **Build it after B1,** which decides what P is.
- **Left-shift gate:** two fixtures that run `--check-commit` and then check 23 over one history and expect one answer. In the first, a unit is CLOSED and then dispatched again on `p`. In the second, a spec is committed CLOSED before its unit's own pass commit. In each, a sibling writes `p` undeclared.

### H4. A pass that ended with no commit counts as in flight, and the run is told to wait for it (id 12)

- **Where:** `tools/workflows/unattended-build.template.js@c04d9b08:3706` (`startGroup`). The same instruction stands at `tools/unattended/VERBS.template.md@02cc190e:1518` and `help/parallel-passes.md@c0a40209:18`.
- **What is wrong:** the texts say that `start: none` with a unit in flight means wait for a return. `print_start_line` counts a unit as in flight until it has a pass commit, a closed spec or a deferral. `pass-tree.sh --remove` deletes the worktree and the branch and records nothing. A pass that died or handed back with no commit therefore keeps its lane and its paths.
- **Seen:** the finder set up three READY units with dispatch rows for the first two, no builder alive and no commit. The line read `start: none · in flight: TOOL-tStart-1 TOOL-tStart-2`, while `next:` named `TOOL-tStart-1 (READY - build it)`.
- **Consequence:** a session that died and was resumed can wait for a return that will never come, with units ready to build. One dead pass is enough where the remaining units consume from it. Before this change the run followed `next:` and would have dispatched the unit again. Part of the case is already covered: the verbs guide says to dispatch a `diverged` or `deferred-platform` return again. The Resume section does not mention dispatched units with no running call.
- **Fix (the finder's was REJECTED; this is the skeptic's corrected fix):**
  1. Say in all of these that `in flight` means dispatched with no pass commit on the run's branch yet, and that only a unit with a running call in this session is waited for: `startGroup`, `help/parallel-passes.md`, and the between-dispatches bullet and Resume section of `VERBS.template.md` and its rendered guide.
  2. For a unit in flight with no running call, say to look at its pass branch first. If the branch holds a commit, bring it back with `pass-tree.sh --merge`. If it holds none, take it away with `--remove`, then dispatch the unit again or defer it with `--rescope --act defer`.
  3. Add the case to the `WHAT IT DOES NOT SEE` list of `print_start_line`, `tools/unattended/unattended.sh@9abff322:10132`.
- **Why the branch comes first:** `in flight` also covers a pass that committed on its own branch and was never merged. Dispatching that unit again would rebuild finished work.
- **Left-shift gate:** pin the new sentence in the CH39 AC5 rows of `tools/workflows/unattended-build.test.sh`, in the `unattended-build self-test` leg.

## MEDIUM

### M1. A failed `kill -0` is enough to delete the worktree of a check that may be running (id 1)

- **Where:** `tools/run-gates/pass-legs.sh@5148e1fe:312` (`remove_dead_copies`).
- **What is wrong:** each `--at` run first removes the copies left by dead runs. It takes any failure of `kill -0 <pid>` as proof that the owner is dead, then runs `git worktree remove --force`. The signal also fails for a live process this shell cannot see or may not signal. That can be a second MSYS install, a container sharing the clone at the same path, or another user's process on POSIX.
- **Consequence:** the check still running loses its tree. It turns red for no fault of the commit, or returns no record. A re-run repairs it. The case needs a second runtime or account on one clone. The header documents only the opposite limit, a reused pid that keeps a dead copy.
- **Not reproduced:** the skeptic read this from the source and did not run two runtimes. It also found two of the finder's supporting claims weak:
  - The runner's own sweep, `ts_sweep_queue`, deletes a ticket on the same signal.
  - After the wrapper is killed outright, nothing is left to bring the record back, so removing that copy loses no verdict.
- **Fix (judged SOUND by the skeptic):**
  1. Write an owner file in the copy's git dir: host, runtime or user, pid, child process group and start epoch.
  2. Remove a copy only when host, runtime and user match this process and both the pid and the group are gone, or when the copy is older than any run could be.
  3. Otherwise print the existing NOTE and leave it.
- **Left-shift gate:** an arm in `tools/run-gates/run-gates.test.sh` that makes a `gate-pass.<pid>` worktree whose owner is live but cannot be signalled, and expects the next `--at` run to keep it. On POSIX, pid 1 as a non-root user serves.

### M2. A failed git read is answered as "nothing is held" (id 2)

- **Where:** `tools/unattended/pass-tree.sh@76ebcfea:236` (`check_pass_paths`), and the `side` read at line 240.
- **What is wrong:** the function lists what the pass changed with `git diff ... | tr ...` and never reads the status. If git fails, the list is empty and the function answers that nothing is held.
- **Seen:** with git stubbed to list `memory/DECISIONS.md`, the shipped function refuses. With git stubbed to exit 128, it returns 0 and prints nothing.
- **Consequence:** on a brief git or scratch-file failure, `--merge` goes on with no held-path check and no line. Check 23 still counts the write at the close, but by then it cannot be repaired.
- **Fix (the finder's was judged INSTANCE-ONLY; this is the skeptic's class-level fix):** test the status of every git read that feeds the held-path question, and refuse on failure.
  1. In `check_pass_paths`, write both diffs to the scratch file without a pipe, and refuse if either fails.
  2. In `scan_held_writes`, test the `rev-list` that finds the landing and the `_side` diff. On failure, count the paths as held with the phrase `history could not be read`. Use the `$1^` fallback only when `rev-list` succeeded with no output.
  3. In `check_commit_message`, test the `diff --cached` read at `tools/unattended/unattended.sh@9abff322:20236`, and refuse under code 49 when it fails.
- **The finder's proposal cures the cited instance alone.** It covers the two reads here and `_side` in check 23. It leaves the landing `rev-list` and the staged list.
- **Step 2 edits the function B1 repairs,** so build it on top of B1.
- **Left-shift gate:** one arm per caller with a git that exits 128, in `pass-tree.test.sh`, `check-unattended.test.sh` and `unattended.test.sh`, each expecting the refusal or the held count.

### M3. Three commit-check arms can no longer fail for the defect they name (id 9)

- **Where:** `tools/unattended/unattended.test.sh@b1fe32e8:10248`, and the arms at lines 10094 and 10213.
- **What is wrong:** the commit check leaves some files out of a pass's writes: its run-state file, its brief, its own deviation records, generated outputs and changes inside generated regions. These arms prove that by expecting exit 0. Unit 38 now admits any path nothing holds, also with exit 0. If one of the exclusions is cut, the file falls through, is found free and is admitted, so the arm stays green. The comment above line 10248 says the first row reds with `check_deviation_path` cut, which is no longer true.
- **Seen:** the skeptic called `check_path_held` with the fixture's rows. It answered free for the deviation record, `RUN.md`, `memory/LIVE.md`, `memory/README.md` and the brief.
- **Consequence:** no arm guards the exclusions in `read_undeclared_paths` at the commit check, and the merge uses the same function. A regression would name bookkeeping files as undeclared on every pass commit, and refuse them wherever something holds them. The shipped behaviour is correct today.
- **Fix (judged SOUND by the skeptic):** in each of the three arms, also assert `miss "$out" "did not declare"`. Raise `FLOOR_ASSERTIONS` and `FLOOR_SHARD_4` by the added assertions, and correct the comment.
- **Left-shift gate:** those three assertions. See each red by cutting every `continue` of `read_undeclared_paths` in turn.

### M4. The rule that keeps an old red from overwriting a newer green has no arm (id 10)

- **Where:** `tools/run-gates/pass-legs.sh@5148e1fe:392`.
- **What is wrong:** when a check brings back a red for an older commit, and the caller's ledger already has a row at a later commit, the red must not be taken. The code does this correctly. No arm of block 14h3 in `run-gates.test.sh` reaches that state. The one red brought back lands where the caller has no row, and the later runs bring back greens. Replacing the expression with `take = True` leaves the whole block green.
- **Consequence:** checks now run in the background, so an older one can return after a newer one. If this rule regressed, a late red would reopen a leg already seen fixed, and no test would show it.
- **Fix (judged SOUND by the skeptic):** add an arm after the green at the fix, when the caller's row is `ok $PL_SHA`. Run `--base "$_pl_red~1" --at "$_pl_red"`, and expect `PL_RC` 1 with `read_pl_row` still `ok <fix sha>`. Raise `FLOOR_ASSERTIONS` by one.
- **Left-shift gate:** that arm, in `tools/run-gates/run-gates.test.sh@618910a3`. Its staged break is `take = True` on the red branch.

### M5. No text says when to fix a red while another unit is being built in the same tree (id 14)

- **Where:** `tools/workflows/unattended-unit.js@09539482:872` (`nextAction`).
- **What is wrong:** the check now runs in the background while the run goes on, and a unit started alone may be built in the run's own tree. The only stated order is that a red is fixed before a dependent unit starts. Nothing covers a red that returns while an independent unit is being built in that tree. Before this change the check finished before the next dispatch, so a fix always met a quiet tree.
- **Consequence:** the main loop and the builder can share one index. A `Red-fix:` commit can take in the builder's staged files, and the builder's own commit then lacks them. It needs a red at that moment, and the commit check and the closing bar still grade the result.
- **Fix (judged SOUND by the skeptic):** add one sentence to `nextAction`, build-method M6, protocol section 12 and the verbs guide: while a pass is being built in the run's own tree, a red is fixed after that pass returns.
- **Do not take the finder's alternative form.** Building every unit in its own worktree while a check is out would not cover a supervised build, which passes over the `start:` line.
- **Left-shift gate:** assert the sentence in the `nextAction` rows of `tools/workflows/unattended-build.test.sh`, in the `unattended-build self-test` leg. Nothing can refuse the overlap itself today, so the sentence is the whole rule.

### M6. The rebase remedy does not say the commit must be checked again (id 15)

- **Where:** `tools/unattended/pass-tree.sh@76ebcfea:247` (the refusal in `check_pass_paths`). The header of that file and `help/parallel-passes.md@c0a40209:81` give the same remedy.
- **What is wrong:** when a merge is refused over a held path, the run is told to rebase the pass branch and merge again. By then `nextAction` has already started a check over the old commit. After the rebase, that commit is not in the run's history.
- **Consequence:**
  - A red found on the old commit is stored in the ledger but never counts as open. `readOpenReds`, `tools/hooks/scratch-guard.js@67d4cc4e:2260`, looks only at HEAD and its ancestors, so the lane for fixing reds does not open.
  - A later green does not close that row.
  - The rebased commit, the one that lands, has no check before the closing bar. That bar still grades the landed tree.
- **Fix (judged SOUND by the skeptic):** extend the refusal text, the header and the help page. After the rebase, start the pass legs again with `--base <new fork point> --at <rebased commit>`, and disregard the verdict on the old commit.
- **Left-shift gate:** extend the refusal arm of `tools/unattended/pass-tree.test.sh` to expect `--at` in the printed remedy.

### M7. The hand-out states two different rules for which units to start (id 16)

- **Where:** `tools/workflows/unattended-build.template.js@c04d9b08:3786` (`cleanDispatch`), and the same wording at line 3436.
- **What is wrong:** after a clean audit round in unattended mode, `nextAction` says to dispatch every unit `--plan <slug> --paths` lists as READY. The new `dispatch.startGroup` in the same object says to start only the units the `start:` line names, at most two. Unit 39 set out to remove the old rule and left these sentences.
- **Consequence:** READY includes units that share files, that consume from each other or that are already in flight. A caller that follows `nextAction` starts more than two, or takes them in table order. `--dispatch` still refuses overlapping write sets, but it does not count lanes.
- **Fix (the finder's was REJECTED; this is the skeptic's corrected fix):**
  1. In `cleanDispatch` (line 3786), say `start the units as dispatch.startGroup says`.
  2. At line 3436 the return carries no `dispatch`, so state the rule in full: before each start, run `<driver> --plan <slug> --paths` and start only the units its `start:` line names, at most two in flight.
  3. In the main hand-out's `nextAction` (lines 3642, 3648 and 3652), add `in the order and number dispatch.startGroup says`. Add it in unattended mode only, since attended mode has no such key.
  4. Render the `.js` from the template.
- **Left-shift gate:** in `tools/workflows/unattended-build.test.sh@47e338ef:1996`, replace the `lists as READY` assertion with one on the new wording, and assert that `nextAction` no longer contains `lists as READY`. The leg is `unattended-build self-test`. Adding the second assertion without replacing the first would leave the suite red.

## Order of repair

1. B1 first. H3 and step 2 of M2 change the same function and depend on what P is.
2. H2 next, since the driver suite cannot be green without it. H1 and M3 add arms to that suite.
3. H4, M5, M6 and M7 edit overlapping instruction texts, so they are cheapest as one pass.
4. M1 and M4 both touch `pass-legs.sh` and its suite.

review-shape kind=diff-review round=1 intensity=full at=synth raw=16 confirmed=13 refuted=2 merged=1 unverified=0 blocker=2 high=4 medium=7 low=0 agents=10 out-tokens=121984 trigger=owed shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=6 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/run-gates/pass-legs.sh@5148e1fe:312 | high | medium | confirmed | Read from source, not reproduced with two runtimes. At tools/run-gates/pass-legs.sh@5148e1fe:312 the only liveness test is `kill -0 "$p"`. Any failure, EPERM or a pid outside this process table included, falls through to remove_scratch_worktree, which is `git worktree remove --force` (tools/run-gates/lib-attribute.sh@072e6d1f:63). There is no owner, host or age test. The header documents only the reused-pid case, which keeps a dead copy, not this one. The path is narrow. This node has one msys-2.0.dll, and a WSL caller would name the worktree by a /mnt/c path that git's C:/ registration probably does not match. It needs a second MSYS install, a container that mounts the clone at the same path, or a second account. Two supporting claims are weak. ts_sweep_queue also deletes a ticket when kill -0 fails, so the runner does not use the signal only to withhold. After a KILL of the wrapper nothing is left to bring the orphan's record back, and the header says the next run removes that copy, so that case loses no verdict. The effect is a false red or a missing record that a re-run repairs, hence medium. The fix cures the class: identity and group must match before removal, an unknown owner is kept with the NOTE, and the age bound stops leaks. | sound | - | class:destructive-step-before-its-precondition |
| 2 | security | tools/unattended/pass-tree.sh@76ebcfea:236 | medium | medium | confirmed | Reproduced by running the shipped check_pass_paths with GIT and its readers stubbed. A diff listing memory/DECISIONS.md gave the REFUSING line and rc=1. A GIT returning 128 gave rc=0 with no output. The pipeline status at tools/unattended/pass-tree.sh@76ebcfea:236 is never read, so an empty list reaches `[ -n "$undecl" ] \|\| return 0`, and the `side` read fails open the same way. cmd_merge_tree then goes on to merge. It needs a transient git or scratch-file failure, and check 23 still counts the write at the close, so the effect is contained. The fix covers the two reads here and `_side` in check 23, but leaves others of the class. In scan_held_writes a failed `rev-list --ancestry-path` falls back silently to `$1^`, which makes `_side` empty and so free. In --check-commit the staged list `st=$(git ... diff --cached ... 2>/dev/null \| tr ...)` also discards its status, and an empty list admits the commit. | instance | fallback-fabricates-the-passing-value | class:fallback-fabricates-the-passing-value |
| 3 | security | tools/unattended/lib-unattended.sh@1a616fe6:1375 | high | high | confirmed | Reproduced against the shipped functions: for tools/lib/x.sh, the rows `Tools/lib/x.sh` and `tools\lib\x.sh` both answer free, and `tools/lib/x.sh` answers held. normpath and covers compare raw strings. The --dispatch shape loop refuses empty, absolute, `..`, root, glob, whitespace and bypass-flag paths, and has no case for letter case or a relative backslash path. The diff made this reachable as an admission: the base refused every undeclared staged path for an open pass, whatever the siblings declared, while now an unheld path is admitted with a line. The merge and check 23 ask the same predicate, so they repeat the wrong answer. It needs a misspelled declaration, so the path is narrow, but the guard then states `held by no other open pass` falsely. The fix refuses the bad spelling at the write boundary and folds case in the one shared predicate, which reaches all of its callers, including two new files that differ only in case. | sound | - | new:path-identity-compared-by-its-spelling |
| 4 | correctness | tools/unattended/check-unattended.sh@2f31ad5c:4565 | blocker | blocker | confirmed | Reproduced in a scratch repo with the shipped scan_held_writes and check_path_held. U2 commits `stray`, U1 later writes it, and main moves by one commit. At the branch tip: held=[] free=[ stray]. After a --no-ff merge with main as first parent: held=[ stray (declared by U2)] free=[]. write_prepared_merge in push-main.sh detaches at R and merges the branch, so R is the first parent, and prepared-merge is the default VERDICT_TREE. The walk then takes R as P, `base..R` holds no pass commit of the run, and every overlapping sibling reads as open. The pass is not on the advertised tip, so range mode grades it, and UNDECLARED_WRITE_BUDGET is 0 at .unattended.conf:331. A write the commit check admitted therefore fails the closing bar over committed history. The proposed fix cures the cited fixture, but its premise that the dispatch anchor is always a commit of the run's branch is false. The anchor is HEAD at dispatch and can be the fork point: memory/builds/aJoinedCanon/RUN.md records base 274aa39b and first anchor 274aa39b. R contains that anchor, so the walk would stop at R and the same false held answer stands for passes dispatched at the base. | instance | - | class:two-guards-one-question-two-answers |
| 5 | correctness | tools/unattended/unattended.test.sh@b1fe32e8:10423 | high | high | confirmed | I ran the arm's own pipeline over tools/unattended/unattended.sh at HEAD 84f4ba563b. It matches 8 lines, and tools/unattended/unattended.test.sh@b1fe32e8:10424 pins "6". Two of the eight are print_start_line's `read_pass_declarations "$rel" current` and `read_open_passes "$rel" 2>/dev/null`, which unit 39 added. The arm is a static count with no condition around it, so it must red on the shipped driver whenever it runs. The brief names an assertion that must fail on shipped code as a finding. Fix: 8 is the count the pipeline prints, and the two companion arms (read_open_passes itself, and check 23) are separate counts the change leaves alone. | sound | - | new:a-suite-types-a-count-the-tree-grows |
| 6 | seams | tools/unattended/check-unattended.sh@2f31ad5c:4565 | blocker | blocker | confirmed | I read scan_held_writes and ran its exact rev-list and awk walk in a scratch repo. On the run branch, for a pass B made after sibling A closed, P was B^ and base..P held A's commit (count 1). After a --no-ff merge made on a detached, advanced main tip, with the run branch moved to it as write_prepared_merge does, P was the main tip, base..P held A's commit 0 times, and `diff B...P` listed main's own change to a.txt. So a closed sibling reads as open, and a free path that main also changed reads as changed on the run's branch. The path is the normal one: .unattended.conf sets LANDER_MODE="in-place", and the PROTOCOL orders --prepare and then --close grading that merge. The pass commits are not on the advertised tip, so ds_range=range still grades them and fails check 23 at budget 0, over a write --check-commit admitted and committed history cannot repair. scan_held_writes is absent at the base, and its stated limit (a status read from an uncommitted spec) does not cover this. Fix: continuing from the second parent where the first parent is on the advertised tip returns the walk to the run's own line, which corrects both _hist and _side. A pass-tree merge keeps its landing, because its first parent is the run's line and descends from the anchor. | sound | two-guards-one-question-two-answers | class:two-guards-one-question-two-answers |
| 7 | seams | tools/unattended/unattended.sh@9abff322:20081 | high | high | confirmed | Judged from source; I did not run the history end to end. read_open_passes skips every key of a CLOSED or WONTDO unit before it asks openness, and read_sibling_declarations uses it, so --check-commit and --merge see no row for X's re-dispatched pass and admit Y's write to p. In check 23 the release lookup runs only when the row has no pass commit, and only over `dsgrp..dstop`. A unit that went CLOSED before the new anchor therefore gets no release, and its row ends at the fix commit or stays open. That end is not in P's history when Y lands, so check_path_held answers `declared by X` and the write is counted at budget 0. verb_dispatch only prints that such a declaration reserves nothing, so the history is reachable. At the base --check-commit refused every undeclared path, so the admission is new here. The read_open_passes header documents that such a pass reserves nothing, but not that check 23 disagrees, and that header is not among the exempted ones. The path is narrow: under ROUTED_PATHS a builder must set the spec back to INPROGRESS to write, which restores the hold from then on. Fix: both options key on a unit already terminal at the row's anchor. A spec flipped to CLOSED in a commit before its unit's own pass commit still splits the readers: the commit check releases it at the flip, while check 23 skips the release lookup because a pass commit exists and holds the window to that commit. | instance | two-guards-one-question-two-answers | class:two-guards-one-question-two-answers |
| 8 | verification | tools/unattended/unattended.test.sh@b1fe32e8:10423 | high | - | refuted | duplicate of id=5: the same assertion at tools/unattended/unattended.test.sh@b1fe32e8:10423, the same stale pin of 6 against the 8 calls I counted at 84f4ba563b, and the same fix. The defect is real and is carried by id 5. | sound | - | - |
| 9 | verification | tools/unattended/unattended.test.sh@b1fe32e8:10248 | high | medium | confirmed | Read read_undeclared_paths (tools/unattended/unattended.sh@9abff322:20093) and its use in check_commit_message (20265-20285). A path that no subtraction removes goes to check_path_held. If that answers free, the check prints the 'admitted path(s) ... did not declare' line and returns 0. I sourced lib-unattended.sh and called check_path_held with the fixture's rows, this repo's SHARED_RECORDS and the pair memory/LIVE.md:gen.py. It answered FREE for the own deviation record, RUN.md, memory/LIVE.md, memory/README.md and the brief path, and HELD for stray.sh. So the arms at 10094 (exit 0 and no 'FAILED'), 10213 (exit 0) and 10248 (exit 0) pass whichever subtraction is cut. The README control after 10213 matches a substring that starts at memory/README.md, so it does not catch a cut brief or run-state skip either. At the base every undeclared path was refused with exit 1, so this diff made the arms vacuous. The comment above 10248 still says the first row reds with check_deviation_path cut, which is false. Graded medium because the shipped behaviour is correct and only regression detection is lost. Fix: with the subtractions in place uncov is empty and no admission line prints, so the added miss passes today and reds for each cut. | sound | observed-by-claim-no-arm-discharges | class:observed-by-claim-no-arm-discharges |
| 10 | verification | tools/run-gates/pass-legs.sh@5148e1fe:392 | medium | medium | confirmed | Read tools/run-gates/pass-legs.sh@5148e1fe:392 and every 14h3 arm in run-gates.test.sh. The only red brought back by a completed --at run is AC2's. AC1 was a green with no old red row, so it wrote none, and AC2 therefore lands on `old is None`. The pl-other run and the run at the fix are greens and take the else branch. The AC6 runs exit 2 before any leg. The TERM run brings nothing back, and the KILL run and the run after it check a commit whose verdict is 0. No arm brings a red of an ancestor to a row already at a descendant, so `take = True` on the red branch would leave the block green. The rule matters because checks now return out of order in the background. The shipped expression itself is correct, so the effect is contained to missing coverage. Fix: after the green at the fix the row is `ok <fix sha>`, the red commit is its ancestor, and head differs from sha. The shipped code therefore keeps the row and exits 1, while the staged break overwrites it. | sound | - | class:refusal-branch-with-no-arm |
| 11 | verification | tools/unattended/unattended.test.sh@b1fe32e8:10871 | low | - | refuted | It is true that no suite asserts AC7, but that is a disclosed choice and not a defect. Section 7 of the unit 39 spec assigns arms to AC1-AC5 only, and AC7 is worded as a fixture run. The acceptance ledger records that run: --dispatch admitted both units, both branches merged, and the line then named the third unit. The CH39 comment states the limit under NOT CHECKED. The header of print_start_line says the line names and does not decide, and that --dispatch runs every refusal of its own. A drift would therefore end in a refusal by --dispatch, which the hand-out calls binding. No existing assertion is vacuous or wrong here. On the fix: the proposed arm covers the --dispatch half only and leaves AC7's merge half and its next-free-unit half without an assertion. | instance | - | - |
| 12 | intent | tools/workflows/unattended-build.template.js@c04d9b08:3706 | high | high | confirmed | print_start_line (tools/unattended/unattended.sh@9abff322:10166) counts as in flight every unit whose current key read_open_passes returns. That reader drops a key only for a terminal spec, a deferral, or a pass commit that wrote inside the declared set. pass-tree.sh --remove takes away the worktree and branch and writes no run-state row, so a dead pass keeps its lane and its paths. startGroup says to --remove an uncommitted pass, read the line again, and that `start: none` with a unit in flight means wait for a return. VERBS.template.md:1518 and help/parallel-passes.md say the same. Part of the claim is covered: the same VERBS bullet says to dispatch a `diverged` or `deferred-platform` return again. A resumed or taken-over session is not covered. The Resume section says nothing about dispatched units with no running call, and the header's 'does not see' list omits the case. One dead pass is enough where the remaining units consume from it, since the line then reads none with that unit in flight. At the base the loop branched on `next:`, which would have dispatched the unit again. The result is an unattended run told to wait for a return that cannot come, on the narrower path of a session death. Fix: 'in flight' also covers a pass that committed on its own branch and was never merged, so telling the run to dispatch every such unit again would rebuild finished work. | unsound | - | class:topology-sweep |
| 13 | intent | tools/workflows/unattended-unit.js@09539482:292 | high | - | refuted | Pre-existing, and narrowed by this diff. At the base, tools/workflows/unattended-unit.js@09539482:291 and :298 already ordered 'stop, restore every path you changed, commit nothing, and return committed:false' for ANY undeclared path. VERBS.template.md:1518 already said 'Any other `committed:false` stops the loop', and concurrent passes in worktrees already existed there. The change removes the hand-back for unheld paths and leaves the held case as it was. Spec 38 chose that: 'Where a needed path is held, the builder does what it does today: it restores what it changed, commits nothing, and names the path and its holder', and its goal says 'It is refused only where another open unit holds the path'. Unit 39 pairs only units whose declared paths are disjoint. It may make the held case more frequent, but it did not make it reachable. | sound | - | - |
| 14 | intent | tools/workflows/unattended-unit.js@09539482:872 | medium | medium | confirmed | At the base, nextAction ran the check 'at the main loop before the next dispatch and before any later commit', so for a pass built in the run's tree a red was handled with no builder there. Now tools/workflows/unattended-unit.js@09539482:872 runs it in the background 'and go on'. startGroup lets a lone unit build in the run's own tree, and a supervised build always launches one unit at a time. The only stated ordering is that a red is fixed before a DEPENDENT unit starts. nextAction, M6, protocol section 12, the verbs guide and help/pass-legs.md say nothing about a red that returns while an independent unit builds in that tree. nextAction also says to act on the exit status, and the red-fix lane admits the main loop's write. 'Nothing starts beside it' speaks of units, not of a fix commit. So the main loop and the builder can share one index. The effect is contained: the race needs a red at that moment, and the commit check and the closing bar still grade the result. The first form of the fix cures it. The alternative form would not cover a supervised build, which passes over `start:`. | sound | - | class:topology-sweep |
| 15 | intent | tools/unattended/pass-tree.sh@76ebcfea:247 | medium | medium | confirmed | The refusal at tools/unattended/pass-tree.sh@76ebcfea:247 is new and tells the run to rebase the pass branch and merge with a new --from. It does not mention the pass legs, and neither do the tool's header or help/parallel-passes.md:81. nextAction has already started `--at <sha>` on the pre-rebase commit and says to merge without waiting. After the rebase that sha is not an ancestor of the run's HEAD. readOpenReds (tools/hooks/scratch-guard.js@67d4cc4e:2260) keeps a row only where its head is HEAD or is in `rev-list HEAD --not <landed>`, so a red brought back there never opens the lane. write_copy_records writes a green only over a red at the checked commit or an ancestor of it, so a later green does not close that row. No text orders a check of the rebased commit. The effect is contained because the closing bar grades the landed tree. The fix covers all three places that state the rebase remedy. | sound | - | new:remedy-rewrites-the-sha-a-record-is-keyed-on |
| 16 | intent | tools/workflows/unattended-build.template.js@c04d9b08:3786 | medium | medium | confirmed | cleanDispatch (template line 3786, used at 3807-3808) makes nextAction say 'dispatch every unit ... lists as READY, one main-loop Workflow call each, with `dispatch` below'. The dispatch.startGroup this diff added to the same object says to start only the units `start:` names, at most two. The sentence is old, but the contradiction is new, and unit 39 set out to remove the old rule from this program. READY includes sharing, consuming and in-flight units, and --dispatch has no lane count. Pointing at `dispatch` below softens it, and --dispatch still refuses overlapping write sets, so the effect is contained. The fix fails in three ways. The return that carries line 3436 has no `dispatch` key, so 'as `dispatch.startGroup` says' would name a field that is not there. tools/workflows/unattended-build.test.sh@47e338ef:1996 asserts the 'lists as READY' text on the clean-round output, so adding the opposite assertion without changing that one leaves the suite red. The main hand-out's nextAction (lines 3642, 3648 and 3652) also says 'dispatch the roster below', with 'one main-loop Workflow call per unit' at 3642 and 3652, and is left standing. | unsound | amendment-leaves-its-other-half-standing | class:amendment-leaves-its-other-half-standing |
