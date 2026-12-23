**Serves:** diff-review TOOL-aCountedHours-36 TOOL-aCountedHours-37 TOOL-aCountedHours-38 TOOL-aCountedHours-39
**Caused-by:** TOOL-aCountedHours-36

# Diff review, round 2: TOOL-aCountedHours-36 to 39, the repairs of round 1

Tier-2 · 2026-12-23 · on `branch/focused-bell-ce5720` · adversarial fan through `tier2-review.js`: 5 finder lenses (`gov-reviewer`), 5 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). Three fix passes repair the twelve items round 1 confirmed. This round judges those repairs, not the four units again:

- **Unit 38's pass:** the commit check, the pass-tree merge and check 23 at the close should give one answer about a path a pass did not declare.
- **Unit 37's pass:** a background check's copy of the tree is removed only by the shell install that can tell its run is over.
- **Unit 39's pass:** a run waits only for a pass that is running, and every hand-out reads one start rule.

Line refs are pinned to blobs at the reviewed sha `9c0639a9`.

**Reviewed range:** `84f4ba563b4df7f05ae3ccadccb9ae37c8a83ba1...9c0639a9f7f14017a4c40c303908d633a27edaff`. **ROUND 2.**

## Verdict: CLEAN WITH FIXES

No confirmed finding is a blocker. One item is HIGH and should be fixed before the build closes.

- H1: check 23 still counts a write the commit check admitted, where the holder was deferred at the time and dispatched again later.

Five items are MEDIUM:

- M1: check 23 can still pick the wrong moment in history while the default branch's advertised tip cannot be read in this clone.
- M2: three of the four recovery texts leave out a pass that was built in the run's own tree.
- M3: no text tells the run to check a recovered pass commit after merging it.
- M4: one git read in the new landing walk has no arm that fails it.
- M5: no arm checks that the owner line tells one shell install, machine or user from another.

Two items are LOW:

- L1: two new answers to a failed git read in the driver have no arm.
- L2: a test comment claims a second check that two histories do not get.

In M4, M5 and L1 the shipped code is correct today, and only the guard is missing.

## Review shape

Intensity **full** · raw **13** · confirmed **9** · refuted **3** · merged **1** · unverified **0** (0 uncertain) · precision **0.77**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 2 | 1 | 1 | 0 | 0 | 0 | 0.50 |
| correctness | yes | 2 | 1 | 0 | 1 | 0 | 0 | 1.00 |
| seams | yes | 3 | 2 | 1 | 0 | 0 | 0 | 0.67 |
| verification | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 2 | 1 | 1 | 0 | 0 | 0 | 0.50 |

The 9 confirmed findings form **8 items**. H1 holds ids 1 and 5. Every other item holds one finding.

Adjudicated, by item: **0 BLOCKER · 1 HIGH · 5 MEDIUM · 2 LOW** (8 items).
Adjudicated, by raw confirmed finding: **0 BLOCKER · 2 HIGH · 5 MEDIUM · 2 LOW** (9 findings).

Every finding keeps its binding grade.

### Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 5/5 returned, 0 DIED.
- Verdict hygiene: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 1 duplicate refutation counted as a merged confirmation (id 3, into id 1), 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 6 judged sound, 0 judged UNSOUND, 3 judged INSTANCE-ONLY (each cures the cited instance and leaves its class standing), 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 1 RE-GRADED by the skeptic (id 10, medium to low).
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: supplied for security, correctness, seams, verification and intent.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: 5 spec documents supplied as `specs`, beside the range's commit messages.
- Checklist: 89 items, acquired by the harness from `--for-diff` over the range, each assigned to exactly one of 5 lenses: security 18, correctness 18, seams 18, verification 18, intent 17.
- By design: the caller's byDesign, and 2 invariants from the checklist's by-design block.
- Shown to synthesis: 3 refuted findings and 0 same-address pairs. Id 12 is a twin of ids 1 and 5, noted under H1. Ids 2 and 6 are twins of nothing confirmed.
- Dispositions: unclassed is `refuse`. 89 class slugs were handed, and 258 leg names were read from `tools/gate-legs.json`.

No lens or batch died, and no verdict was demoted or discarded.

The role guard refuses a scratch repo to a skeptic. So H1 was confirmed from source and by running the shipped functions in memory, and M1 from source alone. Neither was replayed by a skeptic over a whole git history.

## HIGH

### H1. Check 23 counts a write that was free because its holder was deferred (ids 1, 5)

- **Where:** `tools/unattended/check-unattended.sh@b48e2225:4597` (`read_closed_units`) and `tools/unattended/check-unattended.sh@b48e2225:4609` (`scan_held_writes`). The rule it should match is `read_open_passes`, `tools/unattended/unattended.sh@38a77cea:20033`.
- **What is wrong:** the commit check and `pass-tree.sh --merge` treat a unit as holding nothing when its spec reads CLOSED or WONTDO, and also when the unit is deferred. Round 1's repair made check 23 ask the unit's status at P, the state of the run's branch just before the write landed. It asks only for CLOSED and WONTDO. The older release lookup lower in check 23 does handle deferral, but it reads the unit's status as it is now, not as it was at P.
- **How a run gets there:**
  1. Unit X is dispatched declaring `p`, and its pass ends with no commit.
  2. X is deferred with `--rescope --act defer`.
  3. Unit Y commits `p` without declaring it. The commit check admits it, because X is deferred.
  4. X is dispatched again, and may then close.
  5. At the close X no longer reads as deferred. Its first dispatch row therefore counts as open at P, and check 23 says `p` was `declared by X`.
- **Seen:** the skeptic for id 1 ran the shipped functions in memory. With X's spec DEFERRED at P the answer is held. With it CLOSED at P the answer is free.
- **Consequence:** `UNDECLARED_WRITE_BUDGET` is `"0"`, so one such write fails check 23. The write is already committed, so an unattended run can neither repair it nor land. `help/parallel-passes.md` recommends this very sequence under "When two passes wait for each other". The path is narrow, because X must leave no pass commit from its first dispatch.
- **New or old:** the skeptics agree on the mechanism and that the base version of `scan_held_writes` gives the same answer for this sequence. They differ on scope. Ids 1 and 5 were confirmed because the new code ports half of the rule, while its comment and the new help sentence claim all of it. Id 12, the same claim from the intent lens, was refuted as pre-existing. It is flagged here as a twin and is not counted.
- **Fix, one for both findings (each judged SOUND by the skeptic):** apply the whole `read_open_passes` rule at P.
  1. Have the status reader return units whose spec reads DEFERRED at P as well.
  2. For each of those, run `check_unit_deferred` over the run-state file as it stood at P, taken with `git show P:<RUN.md>` into a scratch file. Drop the unit's rows where it answers deferred.
  3. Treat a failed `git show` as `history could not be read`, so the path counts as held.
- **Left-shift gate:** a third history beside the two closed-unit ones in `tools/unattended/check-unattended.test.sh`. Dispatch both units, defer unit 2, and run `--check-commit` for unit 1 writing unit 2's path, expecting exit 0. Commit, dispatch unit 2 again and close it. Expect `check 23 UNHELD ARCH-tRun-1` and no `check 23 FAILED`. See it red on the shipped code first.

## MEDIUM

### M1. An unreadable advertised tip sends the landing walk to the wrong commit (id 4)

- **Where:** `tools/unattended/check-unattended.sh@b48e2225:4585` (`resolve_landing_parent`), through `check_adv_reaches`, `tools/unattended/check-unattended.sh@b48e2225:766`.
- **What is wrong:** after `push-main.sh --prepare`, the walk must step past the merge whose first parent is the default branch. One of its two signs is that this parent is on the advertised tip. When the advertised tip is empty or not fetched here, `git merge-base` fails, and the function reads that failure as "not on the tip". The dispatch anchor then decides alone. Where the anchor is the fork point, the default branch also descends from it, so the walk stops there and takes the default branch's tip as P.
- **When it happens:** the default branch moves again after `--prepare`, or the remote cannot be reached. An anchor at the fork point is real: `memory/builds/aJoinedCanon/RUN.md` has its base and its first dispatch both at `274aa39b`.
- **Seen:** the finder ran the shipped functions over one prepared merge in a scratch repo. With the tip resolved the path is free. With it unresolved the path is `declared by T-t-2`. The skeptic confirmed this from source and could not repeat the run.
- **Consequence:** check 23 fails a write the commit check rightly admitted, and names a holder that had already released the path. Nothing says that the unread tip caused it. The effect is contained: a fetch or a new prepare clears it, and the landing needs a fresh look at the remote anyway. The limits listed above the function do not name this case.
- **Fix (judged SOUND by the skeptic):** use a sign of the run's own line that needs no remote. A first parent is on the run's line only if the run-state file in its tree already holds this pass's row, ` dispatch · item <anchor> <unit> `. Pass the run-state path and the unit into `resolve_landing_parent`, and test `git show <parent>:<RUN.md>` for that row instead of relying on ancestry alone.
- **Left-shift gate:** two arms in `tools/unattended/check-unattended.test.sh`, each expecting `UNHELD` and no `check 23 FAILED`. One is `run_prepared_leg "$G" "" unadvertised`, where the anchor is the fork point. The other has an advertised sha that this clone does not hold. Today the `unadvertised` arm covers only an anchor after the fork point.

### M2. Three recovery texts leave out a pass built in the run's own tree (id 7)

- **Where:** `tools/workflows/unattended-build.template.js@58467bc1:3714` (`startGroup`), the between-dispatches bullet at `tools/unattended/VERBS.template.md@c8720c3b:1522`, and the table at `help/parallel-passes.md@551ea9de:43`.
- **What is wrong:** all three say what to do with a unit in flight that has no running call: look at its pass branch, take the branch away with `--remove` where it holds no commit, then dispatch again or defer. `startGroup` also allows a unit started alone to be built in the run's own tree, and such a pass has no branch. Only step 7 of the Resume section says to read the run's tree in that case.
- **Consequence:** a lone builder that dies in the middle of a session leaves partial edits in the run's tree. The text being followed sends the run to a branch that does not exist. `pass-tree.sh --remove` answers with a note that there is nothing to take away, or with a refusal of the name, and neither points at the tree. The run can then dispatch again over the leftovers, and a later commit can take them in. The effect is contained, because `git status` still shows the edits.
- **Fix (judged SOUND by the skeptic):** add the missing case to all three texts. In the help page it is a third table row: where there is no branch, because the pass was built in the run's own tree, the run reads that tree and settles what it left before dispatching again. Then render `tools/workflows/unattended-build.js` and `memory/guides/UNATTENDED-VERBS.md` again.
- **Left-shift gate:** one more `CH39 H4` row in `tools/workflows/unattended-build.test.sh`, asserting that the recovery in `startGroup` names the run's own tree.

### M3. A recovered pass commit is merged and never checked (id 13)

- **Where:** `tools/unattended/VERBS.template.md@c8720c3b:1665` (Resume step 7). The same gap is in the between-dispatches bullet at line 1522 of that file, in `tools/workflows/unattended-build.template.js@58467bc1:3714`, and in the table at `help/parallel-passes.md@551ea9de:43`.
- **What is wrong:** all four texts say to bring a pass branch that holds a commit back with `pass-tree.sh --merge`. None says to start the pass legs over that commit. The run normally learns to start them from the return of the unit's Workflow call, and a pass with no running call in this session has no return.
- **Consequence:** after a session death or a take-over, finished work is merged with no background check. A unit that depends on it has no verdict to wait for, so the rule that it waits is skipped without notice. A red then shows only at the closing bar. The effect is contained, because that bar still runs in full over the landed tree.
- **Fix (the skeptic's class-level fix; the finder's was judged INSTANCE-ONLY):** in all four texts and their rendered copies:
  1. Extend the "holds a commit" case: bring it back with `--merge`, then start its pass legs in the background with `--base <its fork point> --at <that commit>`, since no return carries them.
  2. In Resume step 7, add a rule for every pass commit already on the run's branch, one built in the run's own tree included. Where this session cannot show a verdict for it, because its check was never started or left none, start its pass legs with `--base <the commit the pass started from> --at <the pass commit>`. Do so before any unit that consumes from it or shares a declared file with it.
- **What the finder's proposal leaves open:** it makes the same change to the "holds a commit" case, and adds that a check the dead session had started is started again. That cures the cited route alone. It misses a pass whose commit had already reached the run's branch when the session died before its legs were started.
- **Left-shift gate:** pin both sentences beside the `CH39 H4` rows in `tools/workflows/unattended-build.test.sh`.

### M4. The landing walk's `merge-base` read has no arm that fails it (id 8)

- **Where:** `tools/unattended/check-unattended.test.sh@408673e5:4574`, the loop that makes git reads fail one at a time. The read it leaves out is at `tools/unattended/check-unattended.sh@b48e2225:4586`.
- **What is wrong:** the loop says it covers a read of the history that git cannot answer, and it fails four reads. The fifth, `git merge-base --is-ancestor` in `resolve_landing_parent`, has no arm. The loop's fixture cannot reach it: HEAD is the pass commit itself, so the function returns before the walk starts.
- **Seen:** the skeptic ran the function in memory with `merge-base` exiting 128. The shipped code reports a failed read. With its `*) return 1` arm changed to fall through, it returns success and takes the pass commit's own parent as P.
- **Consequence:** the shipped code is correct today. A later edit that loses that arm would let a failed read answer "free" with the whole suite green. That is the defect round 1 raised as M2.
- **Fix (judged SOUND by the skeptic):** add a fifth failing read, ` merge-base --is-ancestor `, over a history where a commit follows the pass commit through a merge. The two-tree history just before its prepared arm is one. Expect `check 23 FAILED` and `(history could not be read)`. Raise `FLOOR_ASSERTIONS` and `FLOOR_SHARD_8` by the assertions added.
- **Left-shift gate:** that arm, seen red first with `*) return 1` changed to fall through.

### M5. No arm checks what the owner line is made of (id 9)

- **Where:** `tools/run-gates/run-gates.test.sh@ac0bc97b:5340`. The line is composed at `tools/run-gates/pass-legs.sh@0767021b:446` as `PL_OWNER`.
- **What is wrong:** each background check writes an owner line into its copy of the tree, so another shell install, machine or user does not delete that copy. The arms make their foreign line by putting `x` before the line they just read, or they remove the file. So they test the comparison and never the content of the line. Also, no arm leaves a copy whose process is still alive.
- **Consequence:** set `PL_OWNER` to a constant and every arm stays green, while all installs share one line. The next `--at` run would again delete the copy of a check running under another install, which is the defect round 1 raised as M1. The shipped code is correct today. The missing live-process arm is older than this range, so the owner line carries the finding.
- **Fix (the skeptic's class-level fix; the finder's was judged INSTANCE-ONLY):**
  1. Run the next `--at` check with `HOSTNAME=elsewhere` over the killed run's untouched copy, and expect the copy kept and named.
  2. Add an arm where the copy has the run's own owner line and sits under the process id of a live process, and expect it kept.
  3. Check every field of the line the shipped writer left. Compare `_pl_line` with a line the suite composes itself from the host name, `OSTYPE`, `EUID` and, where `/proc/mounts` is readable, the first line there that holds ` / `. The suite must read these itself and not take them from `pass-legs.sh`.
  4. Raise `FLOOR_ASSERTIONS` by the assertions added.
- **What the finder's proposal leaves open:** it is steps 1 and 2 alone, which cure the cited instance by testing the host name. Two shell installs on one Windows machine share a host name and differ only in the mount at `/`, so dropping the mount or the user would still pass.
- **Left-shift gate:** those arms, each seen red on its own staged break: `PL_OWNER` as a constant, `PL_OWNER` without `${root:-}`, `PL_OWNER` without `$EUID`, and the `kill -0` test removed.

## LOW

### L1. Two new answers to a failed git read in the driver have no arm (id 10)

- **Where:** `tools/unattended/unattended.sh@38a77cea:20796` (`scan_path_spelling`).
- **What is wrong:** when git cannot list the tracked files, `--dispatch` refuses with `git could not list the tracked files to compare`. No test file holds that message. A second new rule is equally untested: `check_held_overlap` ignores letter case when `core.ignorecase` cannot be read. The suites only set that key to true or false.
- **Consequence:** none today, because the shipped code refuses correctly. If `set -o pipefail` were lost, `--dispatch` would accept a misspelled path unchecked and no test would fail.
- **Fix (the skeptic's class-level fix; the finder's was judged INSTANCE-ONLY):**
  1. In `tools/unattended/unattended.test.sh`, add an arm with a stub git that exits 128 for ` -c core.quotePath=false ls-files `, then run `--dispatch` with a valid path. Expect `git could not list the tracked files to compare`.
  2. Beside the `core.ignorecase` arms, add one with a stub git that exits 128 for ` config --type=bool --get core.ignorecase `. Run `--check-commit` over the path declared in another letter case, with the clone's setting at false. Expect exit 1 and `(declared by ARCH-tRun-2)`.
  3. Raise `FLOOR_ASSERTIONS` and `FLOOR_SHARD_4` by the assertions added.
- **What the finder's proposal leaves open:** it is step 1 alone, which cures the cited instance.
- **Left-shift gate:** both arms, each seen red on its own staged break. For the first, that is `set -o pipefail` removed.

### L2. A test comment claims a check that two histories do not get (id 11)

- **Where:** `tools/unattended/check-unattended.test.sh@408673e5:4556`. The two histories are at lines 4608 to 4630.
- **What is wrong:** the comment says every UNHELD history is asked twice, on the run's branch and on its prepared merge. The two closed-unit histories added by this range are asked only on the run's branch.
- **Consequence:** no wrong behaviour, since by source the walk finds the same P in both states. The status rule is untested on the prepared merge, which is the state an unattended run closes in, and the comment tells the next reader that it is tested.
- **Fix (judged SOUND by the skeptic):** after each of the two groups add `out=$(run_prepared_leg "$G")`, with the same `hit` for UNHELD and `miss` for `check 23 FAILED`. Raise `FLOOR_ASSERTIONS` and `FLOOR_SHARD_8` by 4. Otherwise correct the comment to name the histories that are asked once.
- **Left-shift gate:** those four assertions. The history H1 adds should be asked twice in the same way.

## Order of repair

1. H1 and M1 together. Both change how check 23 reads the landing, and both read the run-state file as it stood at an earlier commit.
2. M4 and L2 next. They add arms to the same block of the same suite, and M4's arm must match the walk as M1 leaves it.
3. M2 and M3 as one pass, since they edit the same recovery texts.
4. M5 and L1 each touch one suite and can go in any order.

review-shape kind=diff-review round=2 intensity=full at=synth raw=13 confirmed=9 refuted=3 merged=1 unverified=0 blocker=0 high=2 medium=5 low=2 agents=11 out-tokens=124618 trigger=owed shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=6 count=2 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/unattended/check-unattended.sh@b48e2225:4609 | high | high | confirmed | Observed in the code: scan_held_writes drops a sibling row only through read_closed_units, whose awk matches ^(CLOSED\|WONTDO)$. read_open_passes, which --check-commit and pass-tree.sh --merge reach through read_sibling_declarations, also drops a unit for which check_unit_deferred answers yes. The older release lookup in check 23 does not cover the case. It reads the unit's status from the README as it stands now. Once the unit is dispatched again and CLOSED it searches only for a CLOSED row in G1..G2, finds none, and leaves the window end at G2, which is not in P's history. I ran the shipped functions in memory with GIT and resolve_landing_parent stubbed and window end G2. Spec DEFERRED at P gave held=[work/p (declared by T-t-2)] free=[]. Spec CLOSED at P gave held=[] free=[work/p]. I did not run the history end to end, because the role guard refuses a scratch repo. Reachable: help/parallel-passes.md itself prescribes the sequence under 'When two passes wait for each other' (defer one, merge the other, dispatch the first again). UNDECLARED_WRITE_BUDGET is "0", so the run fails over committed history. It is narrow because the deferred pass must leave no pass commit in its first window. Scope: the same probe on the base version of scan_held_writes also answers held, so the behaviour for this one sequence is not new. I confirm it as a defect in the H3 repair. The diff's new filter implements half of the rule while its new comment calls it 'the status rule of the commit check's read_open_passes'. The new help sentence says the status, deferral included, is read where the write joins the run's line. No header limit or deviation record I read (27-30, 37-42) names the deferred case; deviation 38 speaks of CLOSED and WONTDO only. The fix applies both halves of the commit check's status rule at P and treats a failed read as held, so it closes the class. | sound | two-answers-to-one-question | class:two-guards-one-question-two-answers |
| 2 | security | tools/unattended/unattended.sh@38a77cea:20781 | high | - | refuted | The mechanics are true. With core.ignorecase true, overlaps docs/New.md docs/new.md returned 1 and check_held_overlap returned 0, and condition 1 of --dispatch calls overlaps. It is out of scope on two named grounds. (1) Pre-existing: condition 1 at the base (84f4ba563b, line 21158) is the same byte-exact overlaps "$p" "$q" loop. Two passes declaring two untracked letter cases of one new file were admitted there in the same way, and this diff neither changed that comparison nor made it reachable. (2) By design: the header of scan_path_spelling lists 'two untracked spellings of one new file' under WHAT IT DOES NOT CHECK, and the task says the limits in that header are not to be reported. One residue is true: the header's clause 'which check_path_held folds instead' holds only where one side is undeclared, so it overstates the cover when both passes declare the path. That is a wording inaccuracy on a listed limit and has no effect on behaviour. The proposed fix would work. check_held_overlap is in the library the driver already uses, and it folds only where the clone ignores case. | sound | two-answers-to-one-question | - |
| 3 | correctness | tools/unattended/check-unattended.sh@b48e2225:4618 | high | - | refuted | duplicate of id=1. It is the same function, the same missing DEFERRED half of the read_open_passes status rule, the same sequence (deferred, sibling writes the path, dispatched again and closed) and the same consequence at budget 0. My in-memory probe of the shipped scan_held_writes gave held=[work/p (declared by T-t-2)] for a spec reading DEFERRED at P, which agrees with this finding's evidence. The claim is true and is carried by id 1. The proposed fix is the same whole-rule-at-P repair, with a failed read counting as held, and is sound for the same reason. | sound | two-guards-one-question-two-answers | - |
| 4 | correctness | tools/unattended/check-unattended.sh@b48e2225:4585 | medium | medium | confirmed | Judged from source. The role guard refused my scratch-repo reproduction, so the finder's run is not independently repeated. check_adv_reaches (tools/unattended/check-unattended.sh@b48e2225:766-775) falls to `merge-base --is-ancestor X "${ADV_HEAD:-}"` when ADV_HEAD_OK is not 1. An empty or missing tip makes that non-zero, so `! check_adv_reaches "$_r"` at 4585 is true for the default branch's tip. If the anchor is the fork point, that tip descends from it, `merge-base --is-ancestor` answers 0, and _lp becomes the default branch's tip. None of the run's commits are in that history, so a sibling that already committed reads as open and the write is counted as held. This is a gap in the new function, not B1 re-raised. The listed blind spots are a pass already on the tip and a tree merged into a line that landed since the dispatch; neither covers an unresolved tip. The suite has the unadvertised arm only over `$G~1` (test line 4600), never over `$G`. aJoinedCanon/RUN.md does have base and first dispatch both at 274aa39b. The effect is contained: it is a false red in a state where the landing needs a fresh observation of the remote anyway, and a fetch or a new prepare clears it. | sound | - | class:fallback-fabricates-the-passing-value |
| 5 | seams | tools/unattended/check-unattended.sh@b48e2225:4597 | high | high | confirmed | Judged from source; the role guard refused a scratch-repo run. read_open_passes (tools/unattended/unattended.sh@38a77cea:20023) skips a unit on CLOSED or WONTDO and also where check_unit_deferred answers 0. The new read_closed_units (tools/unattended/check-unattended.sh@b48e2225:4597-4605) prints only CLOSED and WONTDO units at P. The only deferred release is the lookup at 4742-4767, which takes the status from the README units region and the rows from the run-state file as they stand now. After defer then re-dispatch, the status is no longer DEFERRED, or the last row is a dispatch row, so check_unit_deferred answers 1 and dsrel stays empty. The first row's window then ends at the new anchor B, which is at or after the sibling's commit and so not in P's history. The unit is not in _done, so scan_held_writes reports the path as declared by it. The commit check had admitted that same write. The header at 4557-4558 claims the status rule of read_open_passes and does not list this gap; deviation 38 speaks only of CLOSED and WONTDO. So the new code ports the rule in part. The history is narrow, but at budget 0 it fails over committed history that the run cannot repair. | sound | - | class:two-guards-one-question-two-answers |
| 6 | seams | tools/workflows/unattended-build.template.js@58467bc1:2820 | medium | - | refuted | Pre-existing under the SCOPE rule. The quoted sentence is real, but `git show 84f4ba56:tools/workflows/unattended-build.template.js` carries it byte for byte at the same line 2820. The diff of this file has no hunk in the CONVERGING return: it touches only the dead-disposal route, startOrder and the hand-out's nextAction, startGroup's closing text, and cleanDispatch. The return had no `dispatch` object at the base either, and `dispatch.startGroup` already existed there at line 3698. So the diff neither introduced this wording nor made it more reachable. Round 1's M7 named lines 3786, 3436, 3642, 3648 and 3652, and all of those were repaired. The remaining sentence is a candidate for a separate backlog item, and `--dispatch` still refuses overlapping declarations meanwhile. | sound | - | - |
| 7 | seams | tools/workflows/unattended-build.template.js@58467bc1:3714 | medium | medium | confirmed | Read all four carriers. startGroup says a unit named alone may be built in the run's own tree. A few lines later, for any other unit in flight, it says to look at its pass branch and, where that holds no commit, to `--remove` it, then dispatch again or defer. It never covers a pass that has no branch. The between-dispatches bullet and the two-row table in help/parallel-passes.md have the same gap. Only Resume step 7 (tools/unattended/VERBS.template.md@c8720c3b:1668) says to read the run's tree instead. The base text had no recovery rule, so this diff introduced the split. Reachable: a lone builder that dies mid-session leaves partial edits in the run's tree, and the text being followed never says to look there. cmd_remove_tree does return 0 with a `nothing to take away` NOTE for an absent branch, but check_pass_branch first refuses any name outside the runtime's worktree-* shape. So the run may meet a refusal instead of a NOTE, and neither points at the tree. Spec 39 allows the own-tree build at line 137, and no documented limit I read covers the omission. The effect is contained: the edits stay visible in git status. Fix: it puts the missing case in each of the three carriers that lack it, re-renders both outputs and pins startGroup. | sound | - | class:two-answers-to-one-question |
| 8 | verification | tools/unattended/check-unattended.test.sh@408673e5:4574 | medium | medium | confirmed | The loop at tools/unattended/check-unattended.test.sh@408673e5:4574 stubs four reads: rev-list --ancestry-path, diff --name-only, the range rev-list and grep. No arm stubs merge-base. The only other `exit 128` git stub, at line 7000, is for --first-parent. In the loop's fixture the pass commit is HEAD, so the ancestry list is empty and resolve_landing_parent returns before its merge-base call. I ran the shipped function in memory with GIT stubbed so merge-base returns 128. With a merge above the pass it gave rc=1. With `*) return 1` changed to fall through it gave rc=0 and lp=P^. With an empty list both gave rc=0. So that regression turns a failed read into a landing parent, and no arm reds. The function and the loop are both absent at the base, so this is in scope. Shipped behaviour is correct, so only the guard is missing. Fix: in the ch38 two-tree history the walk stops at a merge whose first parent is the run's line, so merge-base is asked. Shipped code would answer `history could not be read`, while the mutant returns P^, where the side-by-side diff is empty and the write reads UNHELD. The proposed arm therefore separates the two and covers the one unstubbed read that carries a status test. | sound | observed-by-claim-no-arm-discharges | class:refusal-branch-with-no-arm |
| 9 | verification | tools/run-gates/run-gates.test.sh@ac0bc97b:5340 | medium | medium | confirmed | Read tools/run-gates/run-gates.test.sh@ac0bc97b:5333-5354. The foreign copy's line is `x` plus the line just read back, the second case deletes the file, the control restores the same line, and the copy under the run's own pid has no owner file. With PL_OWNER set to a constant, the `x` line still differs, the missing line still differs and the restored line still matches, so every arm stays green while all installs share one owner line. That brings back the M1 defect. No other test file names gate-owner or PL_OWNER. The block's header admits a stand-in for a live process of another install, but not that the composed line goes untested. The `kill -0` half is also true, since every swept copy with the run's own line belongs to a killed process, but that test and its missing arm predate this diff (base tools/run-gates/pass-legs.sh@0767021b:312). The owner-line half is in scope and carries the finding. Shipped code is right, so the effect is a missing guard. Fix: I confirmed that bash keeps an inherited HOSTNAME, so the proposed arm works and reds on a constant. It exercises the host field alone, though. Two shell installs on one Windows machine share a host name and are told apart by the root mount, so dropping `${root:-}` or `$EUID` from PL_OWNER would still leave the suite green. | instance | - | class:staged-break-substitutes-a-synthetic-value |
| 10 | verification | tools/unattended/unattended.sh@38a77cea:20796 | medium | low | confirmed | scan_path_spelling and its one call in verb_dispatch (tools/unattended/unattended.sh@38a77cea:21048) are new in this diff. A grep for `could not list the tracked files` over tools, help and memory finds only the driver line itself. I evaluated the function cut from the driver with git stubbed to return 128. Shipped, it prints the refusal. With `set -o pipefail` neutralised it prints nothing, so --dispatch would go on. The new H1 arms all run over a listing that succeeds, so none would red. The other new fail-closed reads of this pass do have failing-git arms: the staged list, both pass-tree diffs and check 23's four reads. Graded low because the shipped code refuses correctly today; only a later regression would go unseen. On the fix: the stub pattern matches the real argument string, and no other call in unattended.sh has that shape, so the arm would work. It leaves one sibling of the class: check_held_overlap's new rule that an unreadable core.ignorecase folds case. The suites only set that key to true or false and never fail the read. | instance | - | class:refusal-branch-with-no-arm |
| 11 | verification | tools/unattended/check-unattended.test.sh@408673e5:4556 | low | low | confirmed | The block comment added by this diff says every UNHELD history is asked twice, on the run's branch and on its prepared merge. The two closed-unit histories added below it (a unit closed then dispatched again, and a spec closed before its unit's own pass commit) each end in `out=$(run)` with a hit on UNHELD and a miss on FAILED, and neither calls run_prepared_leg. The other UNHELD histories in the block do call it. So the comment is false for these two, and read_closed_units at a P found through the prepare merge has no assertion. Low: by source the walk resolves the same P there, so this is a wrong comment and a missing check, not wrong behaviour. The fix holds: both histories commit the status before or just after the anchor $G, run_prepared_leg takes that anchor and restores the branch after, and two assertions per history make the +4. | sound | - | new:comment-claims-a-check-the-case-does-not-run |
| 12 | intent | tools/unattended/check-unattended.sh@b48e2225:4618 | high | - | refuted | The mechanism is real, but it is PRE-EXISTING and unchanged by this diff, which the scope rule says to refute. I evaluated scan_held_writes cut from the base 84f4ba56 and from 9c0639a9f7, in memory with git and check_path_held stubbed, over the described history: U-2 DEFERRED at P, and sibling rows ending at the second anchor and at the later pass commit. Both versions answer `held=[work/stray.txt (declared by U-2)] free=[]`. The base had no status rule at all, its release lookup already had the same DEFERRED branch, and the help section `When two passes wait for each other` is identical at the base, so the diff neither introduced the defect nor made it reachable. Round 1's H3 was about a unit already CLOSED or WONTDO, and its accepted class-level fix said to drop only those rows and to `Keep the existing release handling for deferred units`; the repair does that. The gap is a genuine candidate for its own filed item, since the help page recommends this sequence. On the fix: asking the deferral predicate over the spec and the run-state file at P, with a failed read held, matches read_open_passes and would cure it. | sound | - | - |
| 13 | intent | tools/unattended/VERBS.template.md@c8720c3b:1665 | medium | medium | confirmed | Read all four texts. Resume step 7 (tools/unattended/VERBS.template.md@c8720c3b:1659-1668), the between-dispatches bullet (:1522-1525), dispatch.startGroup (tools/workflows/unattended-build.js@14ec63e3:3713-3716) and the branch table in help/parallel-passes.md (:43-46) say only to bring a branch that holds a commit back with `pass-tree.sh --merge`. None says to start the pass legs over that commit. The order to run them reaches the main loop in two ways, and both hang on a return: the child's `nextAction` (tools/workflows/unattended-unit.js@71391ce6:867), and startGroup's `When a call returns ... start its pass legs`. A unit with no running call in this session gives neither. The echo/printf lines I listed from pass-tree.sh name the pass legs in no success message; only the held-path refusal, for a rebased commit, does. The generic rules (`Start a check that returned no verdict again`, a consuming unit waits for the unit `under check`) presume a check was started, so a dependent unit has nothing to wait for. The base text had no `holds a commit` route: it said `start: none` with a unit in flight waits for a return. So this diff introduced the route. I found it in none of the limits listed in the pass-legs.sh header, the pass-tree.sh header section I read, or the two help pages. The effect is contained: the closing bar still runs in full over the landed tree, so a red is found late and not lost. The fix cures the cited route, and `--base <fork point> --at <commit>` still resolves after the merge, since the pass commit is the merge's second parent. It leaves a sibling standing: a pass whose commit already reached the run's branch (built in the run's own tree, or merged) when the session died before its legs were started. That unit is no longer in flight, so step 7 skips it, and the proposed resume sentence covers only a check that had been started. | instance | - | new:invariant-held-on-one-admission-path |
