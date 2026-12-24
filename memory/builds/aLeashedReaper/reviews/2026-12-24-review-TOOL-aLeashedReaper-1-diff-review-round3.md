**Serves:** diff-review TOOL-aLeashedReaper-1
**Caused-by:** TOOL-aLeashedReaper-1

# aLeashedReaper — Tier-2 diff review, round 3 of unit 1

*2026-12-24. The range holds the repair of H1, M1 and H2 of round 2 on TOOL-aLeashedReaper-1, in the one commit 4fe77d2718. Five finder lenses ran, then skeptic batches prompted to refute each finding, then this synthesis. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer. Intent: 4 spec documents supplied as `specs`, beside the range's commit messages. The checklist had 46 items, acquired by the harness from `--for-diff b35b9a589c..4fe77d27180290ed149763a67d881ffbfd867cc6`, each assigned to exactly one of 5 lenses: security 10, correctness 9, seams 9, verification 9, intent 9. By design: the caller's byDesign, and 1 invariant from the checklist's by-design block.*

**Range reviewed: `b35b9a589c4bcc2c749b22c9da2e2f2bf4ce1e6c...4fe77d27180290ed149763a67d881ffbfd867cc6`**

**Round: 3.**

## Verdict: CLEAN WITH FIXES

**No item should stop the push.**
The review confirmed three defects: two MEDIUM and one LOW.

| Item | Stops the push | Why |
|---|---|---|
| **M1**, the new job check calls a live runner ended when its file fails | no | It leaves the run's own runner alive or unwatched. It sends no signal to an unproven process. Fold it first. |
| **M2**, no test covers a runner that ends right at the start limit | no | The shipped code is correct, and only the test is missing. |
| **L1**, one case of the new residue test cannot fail | no | The shipped guard is correct, and its only caller cannot pass the value in question. |

No confirmed finding shows a signal or an end sent to a process that is not provably the run's own.
M1 is a regression of this repair: the `kill -0` it replaced needed no file.
M1 also needs care when it is fixed, because one of the proposed fixes would bring back round 2's H1.

## What the review was asked to look for

| Question | Answer |
|---|---|
| A path that still signals an unproven pid | No finding reports one. |
| A wrong answer of the job check that leaves a wedged runner unended or the start limit unwatched | Yes, M1. |
| A true leftover that the new leader check never ends | No finding reports one. |
| A new test arm that stays green with its guard removed | Yes, L1 for one case of an arm, and M2 for a rule that the new arms do not reach. |

All five lenses returned, so the two "no finding" answers come from a full run.
They still mean that nothing was reported, and they are no proof that nothing exists.

## Is each repaired item of round 2 closed?

"Closed" means that the cited defect is gone from the code, or that the missing test now exists, read from the source.
The item names in this table are round 2's.

| Round 2 item | State | What was read, and what remains |
|---|---|---|
| H1, the last KILL can go to a pid that is no longer the runner | closed | `remove_runner_tree` asks bash's job table before it lists the tree, before the TERM and before the last KILL. A finder cut each of the three checks alone, and each cut turned an assertion red. The way the check reads the table has a defect of its own (M1 below). |
| M1, the verb can end a helper of a leg that still runs | closed | `cmd_residue` leaves a candidate whose group id is still a listed pid, with the reason `its leg still runs`. Three cases cover it. |
| H2, the check that spares a reused Windows pid has no test | closed | A new arm calls the real `run_residue_end`, and its `born + 1` case goes red when the comparison is cut. The None case beside it proves nothing (L1 below). |

The other items of round 2 are outside this repair and were not judged again.
Its M3, the copy removed too early under `--at`, matters here because it opens one of the two paths of M1 below.

## Review shape

Intensity full, raw 10, confirmed 9, refuted 0, merged 1, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 0 | 0 | 1 | 0 | 0 | 1.00 |
| correctness | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 3 items (0 blocker, 0 high, 2 medium, 1 low).
Adjudicated tally by raw confirmed finding: 9 (0 blocker, 0 high, 5 medium, 4 low).
The tallies differ because M1 covers four findings of one defect, M2 covers two and L1 covers three.
Every confirmed finding keeps its binding grade.
Finding 1 is a duplicate of finding 2, counted as merged; the appendix shows its verdict cell as `refuted` for that reason alone.
No refuted finding was shown and no same-address pair exists, so no twin is flagged.

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 5/5 returned, 0 DIED.
- Verdicts: 0 contradictory demoted to unverified, 0 orphaned duplicate refutations demoted, 1 duplicate refutation counted as merged confirmation, 0 spurious discarded, 0 duplicates.
- Fixes on confirmed findings: 5 judged sound, 1 judged unsound, 3 judged instance-only, 0 none proposed, 0 not judged.
- Severity on confirmed findings: 0 ungraded by the skeptic, 0 re-graded by the skeptic.
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Dispositions: unclassed `refuse`; 46 class slugs and 258 leg names from `tools/gate-legs.json` were handed.

No self-test suite was run for this review, and the fix commit says "The suites were not run".
The findings rest on reading the source and on small probes that the finders and skeptics ran over functions cut from the scripts and processes they started.

Each citation below pins the file's blob at the reviewed commit `4fe77d2718`.

## MEDIUM

### M1 — The new job check calls a live runner ended when its scratch file fails (findings 2, 4, 5, 8, with the merged finding 1)

`tools/run-gates/pass-legs.sh@8211d2c3:535`

**Stops the push:** no. It fails towards sending no signal.

**What is wrong.** `check_runner_job` writes bash's job table to a file in the git dir and reads the runner's pid back from it.
It answers 1 both when the runner has ended and when that file did not work.
Three failures give the wrong answer:

- the file cannot be opened, because the directory is gone or the open is refused;
- the disk is full, where `jobs -pr` still returns 0 and leaves the file empty, as a probe over `/dev/full` showed;
- the file cannot be read back after it was written.

The skeptics ran the function over their own live child.
With a missing directory it answered 1, while `kill -0` and `$(jobs -pr)` in the same shell still found the child.

**Consequence.** Every caller takes that 1 as proof that the runner has ended, and nothing is printed about it.

- **The watch**, `tools/run-gates/pass-legs.sh@8211d2c3:621`. One failed check ends the loop, and line 630 then waits on the runner with no limit. The start limit is no longer watched, so a wedged runner hangs the pass, which is what this unit exists to prevent.
- **The INT, TERM and HUP traps**, line 614. `remove_runner_tree` returns at line 548, so the wrapper exits and leaves its runner and the runner's processes standing.
- **An interrupt under `--at`**, line 571. The outer script removes the copy ten seconds after its TERM, and the copy's git dir is where the inner script keeps this file. The inner ten seconds start later, after the process walk. So the last check can fail, and a runner that ignores TERM never gets its KILL. This path was read from the code and not run end to end.

The grade is MEDIUM because each path needs a failed file in the git dir, or an interrupted `--at` run whose runner outlives its TERM.
Only the run's own processes are affected.

**Fix.** The file may prove only that the runner is alive, and only when this very call wrote it.
Every "ended" must come from the job table itself:

```bash
check_runner_job() {
  local p
  if { jobs -pr > "$PL_GD/gate-pass-legs.$$.jobs"; } 2>/dev/null; then
    while read -r p; do [ "$p" != "$PL_RUNNER" ] || return 0; done < "$PL_GD/gate-pass-legs.$$.jobs"
  fi
  case $'\n'"$(jobs -pr)"$'\n' in *$'\n'"$PL_RUNNER"$'\n'*) return 0 ;; esac
  return 1
}
```

It forks only when the file does not show the runner.
The comment above the function says that it "forks nothing", so that sentence changes with it.

A simpler form was judged SOUND too: drop the file and ask `$(jobs -pr)` every time, with a whole-line match.
It removes every file failure and costs one fork per check, about one a second while the watch waits for the first leg.

How the skeptics judged each proposal:

| Finding | Verdict on its fix | What that means here |
|---|---|---|
| 2 | SOUND | Its first option is the simpler form above. |
| 4 | REJECTED | The function above is the skeptic's corrected fix. |
| 5, 8 | INSTANCE-ONLY | They ask the job table again only when the write reports a failure. That cures a missing directory and leaves the full disk and the failed read. The class-level fix is the function above. |

**Do not read the file after a failed write.**
That is what finding 4 proposed.
When a later open is refused, the file still holds the runner's pid from the check before.
A skeptic ran that form, and it answered "running" after the child had ended.
TERM and KILL could then reach a pid that names another process, which is round 2's H1.

**Left-shift gate.** In `run-gates canary`, arm 14h4, over the functions cut from the script and a child the arm started:

1. The directory is missing: expect 0 while the child runs and 1 after it has ended. A live runner must still get its TERM.
2. The file opens and stays empty with status 0: expect 0 while the child runs.
3. The file already lists the child and is then made read-only: expect 1 after the child has ended. This case guards against the rejected form.

The first two are red on the present code.
The checklist class is `missing-evidence-read-as-proof`, which round 2 named for its own M1: a check that could not read its evidence must not answer as if it had.

### M2 — No test covers a runner that ends right at the start limit (findings 6, 9)

`tools/run-gates/pass-legs.sh@8211d2c3:624`, over the tests from `tools/run-gates/run-gates.test.sh@a14619ff:5534`

**Stops the push:** no. The shipped code is correct.

**What is wrong.** Deviation 11 states that "the watch asks the same table, and a runner that ends by itself right at the limit keeps its own code".
Two pieces of new code carry that rule: the `return 1` at the top of `remove_runner_tree` (line 548), and the `|| break` in the watch (line 624).
No assertion covers either.
The three new H1 assertions compare printed text alone, never a return code, and never run the watch loop.
The older stubs miss the line as well: the one that exits 5 ends long before the limit, and the sleeping one is still alive at it.

**Consequence.** A skeptic ran the new test block over changed copies of the script.
It stayed green with `return 1` made `return 0`, and green again with `|| break` removed.
After either change, a runner that finished right at the limit is recorded as `NOT-STARTED` with exit 1, in place of its own code.
By the finding's account the watch can also go back to `kill -0` unseen.

**Fix.** Finding 6's proposal was judged SOUND for the first two changes.
Finding 9's was judged INSTANCE-ONLY: it cures those two and misses the third.
This is the class-level fix of finding 9's skeptic, which covers all three.

1. In the `held` case, record the return code of the second call (`remove_runner_tree 3 > "$PL/end.2"; echo "rc $?" >> "$PL/end.2"`) and expect `rc 1`.
2. Add a case over the watch loop, cut from the script by a pattern that does not depend on the loop's own condition. Its runner must still be alive when the watch first asks, and then exit by itself, for example `sleep 2; exit 5`. Stub `check_runner_job` to answer 0 once and then 1, and set the start limit to 0. Expect an empty `PL_VERDICT` and `PL_RC` 5.
3. Raise `FLOOR_ASSERTIONS` by what is added.

A stub that exits 5 at once is not enough: a watch on `kill -0` still passes with it.

**Left-shift gate.** The cases belong in `run-gates canary`.
Stage the red three times: `|| break` removed, `return 1` made `return 0`, and the watch condition put back to `kill -0`.
The checklist class is `rule-stated-with-no-check-that-fails`.

## LOW

### L1 — The None case of the new residue test cannot fail (findings 3, 7, 10)

`tools/process-monitor/selftest.py@e1f9bdf0:2892`, over the guard `tools/process-monitor/tether.py@e03593b4:1142`

**Stops the push:** no. The shipped guard is correct.

**What is wrong.** `run_residue_end` spares a process when `start is None or pin.read_start() != start`.
`test_residue_end_spares_a_reused_pid` passes None for a live process, whose start reads as a number.
A number always differs from None, so the answer is `reused` even with `start is None or` deleted.
That half decides only when the pinned read gives None as well, and no case stages that.
The docstring says the test covers a start that "was never read".

**Consequence.** The guard can be deleted with the suite green.
Nothing would be ended wrongly today, because the only caller, `cmd_residue`, does arithmetic on the start at line 1186 before it calls this function.
The `born + 1` case does test the comparison, so round 2's H2 stays closed.

**Fix** (judged SOUND by a skeptic in all three findings).
Make the pinned read fail for the None case: run it under `mock.patch.object(tether.WindowsPin, "read_start", lambda self: None)`.
Expect `("reused", False)` and the process still alive.
Keep it before the call with the true start, on the idle process that the test itself started inside its kill job.

**Left-shift gate.** The case belongs in `process-monitor census selftest`.
Stage the red by cutting `start is None or` in a copy, against the test's own process.
The checklist class is `observed-by-claim-no-arm-discharges`.

review-shape kind=diff-review round=3 intensity=full at=synth raw=10 confirmed=9 refuted=0 merged=1 unverified=0 blocker=0 high=0 medium=5 low=4 agents=11 out-tokens=74458 trigger=- shape=- efforts=- role-sha=-
review-round round=3 limit=- prior=- count=0 state=-

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/run-gates/pass-legs.sh@8211d2c3:535 | medium | - | refuted | duplicate of id=2. Same line, same cause (`\|\| return 1` at tools/run-gates/pass-legs.sh@8211d2c3:535 reads a failed write as 'the runner has ended') and the same two paths, the `--at` interrupt and the watch loop. The claim itself is true; see id=2 for what I observed. On the fix: a fallback taken only when the redirect fails cures the cited case. It leaves two others of the class: a read at line 536 that fails because the directory went between the write and the read, and a file that opens but stays empty on a full disk. Both still answer 'ended'. | instance | - | - |
| 2 | correctness | tools/run-gates/pass-legs.sh@8211d2c3:535 | medium | medium | confirmed | I cut check_runner_job from the script and ran it over my own `sleep` child on bash 5.3.15 cygwin. With a writable directory it gave 0. With a missing directory it gave 1, while `kill -0` on the same pid gave 0. The diff shows that the loop test and the last KILL were plain `kill -0` and `kill -9` before, so the file dependency is new. Watch loop: a false 1 at line 621 leaves PL_VERDICT empty, and line 630 then waits with no limit. A later TERM reaches line 548, which returns 1 and sends nothing if the directory still cannot be written. Interrupt under `--at`: remove_copy_check fixes its 10 s stop before it sends TERM, while the inner stop at line 569 is set only after the /proc walk. `git worktree remove --force` on the copy also removes its git dir, which is the inner PL_GD, so the check at line 571 can fail and skip the KILL. I read that path from the code and did not run it end to end. It is a race of about a second or more. The tracked M3 covers only the early removal of the copy; the lost KILL is new here. The effect is contained: it needs an unwritable git dir, or an interrupted `--at` run whose runner outlives TERM. It leaves the run's own runner alive or unwatched and sends no signal to an unproven pid. This should NOT stop the push. On the fix: I ran its first option, `$(jobs -pr)` with a whole-line match. It answered 'live' for a running child and 'ended' for a finished one. It removes every file failure from the answer at one fork per ask. | sound | - | new:missing-evidence-read-as-proof |
| 3 | correctness | tools/process-monitor/selftest.py@e1f9bdf0:2893 | low | low | confirmed | DOES NOT STOP THE PUSH. run_residue_end (tether.py) tests `start is None or pin.read_start() != start`. In the new arm the process is live and opened by its own parent, so owner.read_start returns an integer and `integer != None` already gives 'reused'. Cutting `start is None or` leaves all three expected answers unchanged. Only a pinned read that is also None would reach run_terminate, and no arm stages that. The effect is limited to coverage: the shipped guard is right. The one caller, cmd_residue, computes `row["start"] / 1e7` before the call, so it cannot pass None today. The arm's `born + 1` case does go red when the whole comparison is cut. The fix is sound: with read_start patched to None and start None, cutting the guard makes None != None false, so the end is sent and the case goes red. It uses only a process the test started, inside its kill job. | sound | - | class:observed-by-claim-no-arm-discharges |
| 4 | seams | tools/run-gates/pass-legs.sh@8211d2c3:535 | medium | medium | confirmed | DOES NOT STOP THE PUSH. I cut check_runner_job from the script and ran it over my own `sleep` child. With PL_GD missing, or the jobs file unwritable, it answered 1 while the child was alive; with a writable dir it answered 0 alive and 1 after the end. From the source, that 1 ends the watch loop with PL_VERDICT empty, so the script goes to an unbounded `wait "$PL_RUNNER"` with the start limit unwatched. In the signal trap, remove_runner_tree returns 1 at its first check, so the runner and its tree are left. The base used `kill -0`, which needs no file, so this diff introduced it. It needs a failed write in the git dir, and it signals nothing unproven, so the effect is contained. THE FIX IS UNSOUND as written: it drops `\|\| return 1` but still reads the file for a 'yes'. The watch rewrites that file every second and removes it only at the end, so when a later open is refused the file still holds the runner's pid from the previous check. I ran the proposed form with the file made read-only after one good check: after the child had ended it still answered 0, 'running'. That would let remove_runner_tree send TERM and KILL to a pid that may already name another process, which is the H1 defect this diff repairs. The same probe, reading the file only when its write succeeded, answered 0 alive and 1 ended in every case. | unsound | - | new:missing-evidence-read-as-proof |
| 5 | verification | tools/run-gates/pass-legs.sh@8211d2c3:535 | medium | medium | confirmed | Should not stop the push. I evaluated the two functions as shipped over a TERM-ignoring runner I started. With PL_GD present, check_runner_job returned 0. With PL_GD absent, it returned 1; remove_runner_tree 3 then returned 1, printed nothing on stdout, and kill -0 still found the runner alive, while $(jobs -pr) still listed it. The base has no such dependency: it used kill -0 and sent TERM and KILL unconditionally, so this diff introduced the defect. The --at path holds by reading only: remove_copy_check sets its 10 s stop at the signal and then removes the copy, whose git dir is the inner PL_GD, while the inner 10 s stop is set only after the tree walk. The last check can therefore find the directory gone and skip the KILL. The watch loop also exits into an unbounded wait on a false 'no'. The path is narrow and no foreign pid is signalled, so the effect is contained. No arm stages it. Fix: the fallback cures the missing-directory case, but it triggers only on a non-zero status. I ran `jobs -pr > /dev/full` with a live job and it returned 0, so on a full disk, which the finding itself names, the file is empty, the fallback never runs and the answer is still 'ended'. A failed read of the file has the same result. | instance | - | new:missing-evidence-read-as-proof |
| 6 | verification | tools/run-gates/pass-legs.sh@8211d2c3:624 | medium | medium | confirmed | Should not stop the push. I ran the new H1 arm block, taken from run-gates.test.sh, over scratch copies of pass-legs.sh. The unmutated copy gave 3 PASS. The copy with `check_runner_job \|\| return 0` at line 548 gave 3 PASS. The copy without `\|\| break` at line 624 gave 3 PASS. The block compares only the text in end.1, end.2 and end.3, never a return code, and it never runs the watch loop. By reading, the other 14h4 arms miss the line too: the `exit 5` stub ends before the 3 s limit, the sleeping stub is alive at it, and the start-record stub leaves by `break 2`. Deviation 11 states that a runner ending right at the limit keeps its own code, and this diff added that rule, so it ships without a check that can fail. The shipped code is correct, so the effect is a test gap. Fix, judged by reading: end.2 would record rc 1 as shipped and rc 0 under the first mutation. A cut watch loop with the check answering 0 then 1 reaches `wait` and yields 5 with an empty verdict, where the line without `\|\| break` yields 1 and NOT-STARTED. Both halves of the rule are then covered. | sound | - | class:rule-stated-with-no-check-that-fails |
| 7 | verification | tools/process-monitor/selftest.py@e1f9bdf0:2892 | low | low | confirmed | Should not stop the push. `run_residue_end` (tools/process-monitor/tether.py@e03593b4:1142) guards with `start is None or pin.read_start() != start`. The arm at tools/process-monitor/selftest.py@e1f9bdf0:2892 passes None against a live process whose pinned `read_start` returns an integer FILETIME, so with `start is None or` deleted, `integer != None` is still true and the answer stays ('reused', False). The None case therefore cannot go red on that guard. This was judged from the source; the suite was not run. The arm is new in this diff, and the guard line is unchanged from the base. No wrong end ships: the only production caller, `cmd_residue`, computes `row["start"] / 1e7` at line 1186 before it calls the end, and the `born + 1` case does test the re-read that H2 asked for. The proposed fix cures it: `WindowsPin.__init__` does not call `read_start`, so patching the method to None makes the guard the only thing between the call and `run_terminate`, and removing the guard would end only the test's own process. | sound | - | class:observed-by-claim-no-arm-discharges |
| 8 | intent | tools/run-gates/pass-legs.sh@8211d2c3:535 | medium | medium | confirmed | Should not stop the push. I cut `check_runner_job` from tools/run-gates/pass-legs.sh and ran it over my own live `sleep`: with a writable dir it returned 0, with a missing PL_GD it returned 1, while `$(jobs -pr)` in the same shell still listed the pid. The callers read that 1 as 'ended': the watch at line 621 leaves its loop and falls to an unbounded `wait`, and `remove_runner_tree` returns before any signal, so the INT, TERM and HUP traps send nothing. The base used `kill -0`, which needs no file, so the diff introduced this. It needs a failed write in the git dir after gate-pass-legs.json was written there moments earlier, and it fails toward sending no signal, so the effect is contained. I did not reproduce the `--at` variant. The proposed fix works for a redirect that cannot open, including inside a trap, but not for the full disk the finding itself names: `jobs -pr > /dev/full` returned 0 here, so the `\|\|` fallback never fires, the file reads empty, and the proposed function still answered 1 over a live runner. | instance | - | new:missing-evidence-read-as-proof |
| 9 | intent | tools/run-gates/pass-legs.sh@8211d2c3:624 | low | low | confirmed | Does not stop the push: the shipped code at tools/run-gates/pass-legs.sh@8211d2c3:621-630 is correct. The test gap is real and this diff introduced it, since `check_runner_job`, `return 1` and `\|\| break` are all new here. In arm 14h4 the calls at tools/run-gates/run-gates.test.sh@a14619ff:5554 and 5557 redirect output only and no return code is read. The `exit 5` stub ends at once under a 3 s limit, so it never reaches line 624. The never-starting stub is alive at the limit, so it takes the 0 path. I ran a small model of the watch loop with the job check answering 0 once and then 1. The shipped form gave an empty verdict and rc 5. Without `\|\| break` the verdict was NOT-STARTED. No existing assertion would see that change. The fix is graded `instance`: it catches the first two mutations but does not secure the third one the claim names, the watch going back to `kill -0`. In the model, with a runner that had already exited, the `kill -0` watch still gave an empty verdict and rc 5, so the case stays green. Only a runner still alive when the watch asks turned it red. | instance | - | class:rule-stated-with-no-check-that-fails |
| 10 | intent | tools/process-monitor/selftest.py@e1f9bdf0:2892 | low | low | confirmed | Does not stop the push. tools/process-monitor/tether.py@e03593b4:1142 reads `if start is None or pin.read_start() != start`. The new arm passes None for a live, openable process, so `pin.read_start()` returns an integer. With `start is None or` cut, integer != None still answers `('reused', False)` and the arm stays green. The None case therefore does not test the guard it appears to cover; `born + 1` does cover the start comparison. The finder's impact is overstated. The only product caller, `cmd_residue`, computes `row["start"] / 1e7` at line 1186 before the call at 1197, so a None start raises TypeError there and never reaches `run_residue_end`. Deleting the guard would cause no wrong end today, so this is only a weak test case for a defensive check. The fix works: with `WindowsPin.read_start` patched to None and start None, the shipped code answers `reused`, while the cut code finds None != None false and terminates the test's own idle process, which turns the arm red. `mock` is already imported in selftest.py, and the call sits before the true-start call. | sound | - | class:observed-by-claim-no-arm-discharges |
