**Serves:** diff-review TOOL-aLeashedReaper-1 TOOL-aLeashedReaper-2
**Caused-by:** TOOL-aLeashedReaper-1

# aLeashedReaper — Tier-2 diff review, round 2 of units 1 and 2

*2026-12-24. The range holds the repair of round 1's findings on TOOL-aLeashedReaper-1 (a run ends its own wedged leftover, and a pass-leg run that starts no leg says so) and TOOL-aLeashedReaper-2 (the quick check of a pass scans the bar's own files). Five finder lenses ran, then skeptic batches prompted to refute each finding, then this synthesis. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer. Intent: 3 spec documents supplied as `specs`, beside the range's commit messages. The checklist had 64 items, acquired by the harness from `--for-diff 46f0aa3f9365bfec48d54e7c24467d8665edbf0e..d73dd9016cfb74ac6154fd30c42f78e6bcf5d4f2`, each assigned to exactly one of 5 lenses: security 13, correctness 13, seams 13, verification 13, intent 12. By design: the caller's byDesign, and 1 invariant from the checklist's by-design block.*

**Range reviewed: `46f0aa3f9365bfec48d54e7c24467d8665edbf0e...d73dd9016cfb74ac6154fd30c42f78e6bcf5d4f2`**

**Round: 2.**

## Verdict: CLEAN WITH FIXES

**One item should stop the push: H1.**
No finding is a BLOCKER, two items are HIGH, six are MEDIUM and two are LOW.

- **H1** is the one confirmed path on which the repair can end a process that the run does not own. An interrupted or never-started pass-leg run can send its last `kill -9` to a pid that nothing proves is still its runner. It needs a pid reused within about ten seconds, so it is unlikely, but the caller's security model ranks that outcome worst. The fix is one small helper.
- **M1** is the other wrong end, inside the same session: the verb can end a helper of a leg that is still running. Its skeptic graded it MEDIUM and says it need not stop the push. It is the next item to fold, and its fix is one condition.
- **H2** is a missing test and not a wrong end: the check that keeps the verb off a reused Windows pid reads correct as shipped. Its finder asked for it before the push. I recommend folding it with H1, and I do not hold the push for it, since nothing wrong ships without it.
- **M2 to M6, L1 and L2** can follow the push.

`pass-legs.sh` has the same blob at the current head as in the reviewed commit, so H1 is still open there.

## Round 1, item by item

"Closed" means that the cited defect is gone from the code or that the missing test now exists, read from the source.

| Round 1 item | State | What was read, and what remains |
|---|---|---|
| H1, a bare Windows pid is force-ended | closed in the code | `taskkill` is gone from the runner, and the verb pins each process. The pin check has no test (H2). The same class now stands in `pass-legs.sh` (H1) |
| H2, a parent that called `exec` reads as none | closed | an msys parent that is listed counts as live, with an arm for it |
| H3, the guards have no arm | closed for the guards it named | two guards this fold added have no case (M6), and the pin check has none (H2) |
| H4, the start limit is too short | closed | the limit is five minutes, recorded as the owner's answer of 2026-12-23 |
| H5, the real runner under the fixture's short limit | closed | the shipped module is copied back first; a new arm has a smaller race of the same kind (M2) |
| M1, an unread parent counts as none | closed | partial rows are listed too, with arms for a partial and a moved parent |
| M2, an inherited MSYS variable | closed | the call it affected is gone |
| M3, an interrupt hangs the wrapper | partly closed | the wait is bounded. Under `--at` the copy can still go first (M3), and the new steps can orphan a leg's processes (M4) |
| M4, a deleted script | closed for scratch copies | the header and the README name the deleted scripts that it does not reach |
| M5, the watch and traps lack three cases | closed | all three cases exist; one of them races its limit (M2) |
| M6, the whole-path match has no arm | closed | two assertions in arm 14h2 |
| M7, `check_residue_gone` beside a hanging `ps` | closed | one arm in the evidence suite |
| L1, an older conf prints a refusal | closed | one line and exit 0, with arms for no key and for some keys |
| L2, the residue call's arm covers one case | closed | the two cases exist; the same rewrite lost the bar-start call's only check (M5) |
| L3, the help page's command | closed | the page now shows the line printed outside a session |

## Review shape

Intensity full, raw 14, confirmed 13, refuted 0, merged 1, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 0 | 0 | 1 | 0 | 0 | 1.00 |
| correctness | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 5 | 5 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 10 items (0 blocker, 2 high, 6 medium, 2 low).
Adjudicated tally by raw confirmed finding: 13 (0 blocker, 2 high, 8 medium, 3 low).
The tallies differ because M2 covers three findings of one defect and M3 covers two.
Every confirmed finding keeps its binding grade.
Finding 6's grade is the skeptic's: it fell from HIGH to MEDIUM.
Finding 1 is a duplicate of finding 3, counted as merged; the appendix shows its verdict cell as `refuted` for that reason alone.
No refuted finding was shown and no same-address pair exists, so no twin is flagged.

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 5/5 returned, 0 DIED.
- Verdicts: 0 contradictory demoted to unverified, 0 orphaned duplicate refutations demoted, 1 duplicate refutation counted as merged confirmation, 0 spurious discarded, 0 duplicates.
- Fixes on confirmed findings: 5 judged sound, 1 judged unsound, 7 judged instance-only, 0 none proposed, 0 not judged.
- Severity on confirmed findings: 0 ungraded by the skeptic, 1 re-graded by the skeptic.
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Dispositions: unclassed `refuse`; 64 class slugs and 258 leg names from `tools/gate-legs.json` were handed.

This synthesis ran no suite, and no finding or verdict it was handed cites a suite result.
The findings rest on reading the source and on small probes that the finders and skeptics ran.

Each citation below pins the file's blob at the reviewed commit `d73dd9016c`.

## HIGH

### H1 — The last KILL can go to a pid that is no longer the runner (finding 2)

**Stops the push.**

`tools/run-gates/pass-legs.sh@d3f460ea:560`

**What is wrong.** `remove_runner_tree` ends the runner and its descendants, waits up to ten seconds, and then sends `kill -9 "$PL_RUNNER"`.
The repair changed that wait from `kill -0 "$PL_RUNNER"` to `kill -0 "${tree[@]}"`, which succeeds while any one member lives.
So the wait goes on after the runner itself has ended, and the KILL then goes to a bare pid that nothing has checked.

**Consequence.** The case is the one the function exists for: a wedged descendant that no signal ends.
The runner takes the TERM, exits and is reaped by the shell, which frees its pid.
Up to ten seconds later the KILL goes to whatever process holds that pid.
Before the repair the wait ended with the runner, so the gap was one iteration.
The new INT, TERM and HUP trap reaches the same line on an interrupted run.
A signal that lands while the function already runs enters it again, and then the whole tree can be listed from the stale pid and its descendants killed.
A skeptic confirmed on this host that `kill -0` over one ended and one live child returns 0.
It is the class of round 1's H1, on a new path.

**Fix** (the finder's proposal was judged INSTANCE-ONLY; this is the skeptic's class-level fix).
Put the test in one helper that asks the shell's own job table, which a reused pid cannot satisfy:

```bash
check_runner_job() { case " $(jobs -pr | tr '\n' ' ') " in *" $PL_RUNNER "*) return 0 ;; esac; return 1; }
```

1. Call it at the top of `remove_runner_tree` and return when it fails, so that a stale pid never seeds the tree, the TERM or the descendants' KILL.
2. Call it again right before the final `kill -9 "$PL_RUNNER"`.

The finder's proposal guards only the TERM and the final KILL, so it cures the cited line alone.

**Left-shift gate.** In `run-gates canary`, an arm in 14h4 with a stub runner that exits on TERM beside a listed descendant whose KILL is a recorded no-op.
Assert that no `-9` goes to the runner's pid after it has ended, and stage the red by removing the second call.

### H2 — The check that keeps the verb off a reused Windows pid has no test (finding 7)

**Fold with H1; does not stop the push.**

`tools/process-monitor/selftest.py@e7564914:2821`

**What is wrong.** `run_residue_end` compares the process's start time with the one it read earlier, and answers `reused` when they differ.
No arm exercises that comparison.
`run_residue_stubbed` replaces the whole function with a stub that ignores `start` and answers `ended`.
The one live arm, `test_residue_ends_its_own_leftover`, reaches the real function only with a matching start.
The suite's `reused` arms cover the separate sweep path.

**Consequence.** Round 1's H1 was closed by making this verb the only end by a Windows pid.
The comparison at `tools/process-monitor/tether.py@a1f0d76b:1042` is therefore the guard between a reused pid and the end of another session's process.
Deleting it turns no arm red.
The comment on arm 9e1 says that the process-monitor self-test "covers the end", which is not true of this check and will mislead the next change.
The shipped code reads correct, so nothing foreign is ended today.
The finder also claimed that passing a wrong start stays green; the skeptic showed that the live arm would catch that.

**Fix** (judged SOUND by a skeptic). Add an arm that calls the real `tether.run_residue_end` on an idle process the test itself started.

- With `start + 1`, and with None, it must return `('reused', False)` and the process must still be listed.
- With the true start it must return `('ended', True)`.

**Left-shift gate.** The arm belongs in `process-monitor census selftest`.
Stage the red by removing the comparison in a copy, and only against the test's own process.

## MEDIUM

### M1 — The verb can end a helper of a leg that is still running (finding 3, with the merged finding 1)

`tools/process-monitor/tether.py@a1f0d76b:1033`, called from `tools/run-gates/run-gates.sh@f7b4fc71:4654`

**What is wrong.** `derive_residue_fault` reads a leg as past its limit at `now > start + limit`.
`start` is cut to a whole second and is taken before the leg's `timeout` is spawned, so the real ceiling fires later.
After it come the five seconds of grace that `timeout -k` gives.
The repair added a second call of the verb, from the worker of a timed-out leg, while other legs of the same bar still run.
Nothing in `cmd_residue` asks whether a leg's `timeout` still lives.

**Consequence.** Leg A times out and leaves a process that no signal ended, so its worker calls the verb.
Leg B, with the same ceiling, is still inside its last moments or its grace.
A background helper of B that runs a repository script and has lost its parent then meets every condition and is ended, which can red leg B.
The merged finding describes the same defect with leg B in a second bar of the same session.
This is a process of a run still alive, which the security model names.
It is MEDIUM because the process is the same session's own and the path is narrow: A needs a member no signal ends, B an orphaned helper, and the gap is a few seconds.

**Fix** (the finder's proposal was judged INSTANCE-ONLY; this is the skeptic's class-level fix).
Ask whether the leg still runs, and do not guess a margin.
In `cmd_residue`, before `derive_residue_fault`, leave the candidate with the reason `its leg still runs` when `group in listed`.
`timeout` leads the leg's group, so its msys pid is the group id.
The runner's own call comes after the `wait` on that `timeout`, so its true leftover is still ended, and a reused id only leaves a process alone.
The finder's fixed margin cures the cited case alone: a slow spawn on a loaded machine reopens the gap, and it holds back the runner's own call.

**Left-shift gate.** In `process-monitor census selftest`, a case in `test_residue_guards_keep_the_verb_off` with the msys rows `90 1 7 900` and `7 1 7 950`, which expects no end sent.

### M2 — A new arm races the fixture's own start limit (findings 4, 9, 13)

`tools/run-gates/run-gates.test.sh@584d7887:5519`

**What is wrong.** The arm for a leg that started in time runs under the fixture's start limit of three seconds.
Its stub must start bash, run `mkdir` and sleep a second before it writes `0.start`.
The wrapper compares whole seconds, so the real allowance can be little more than two.

**Consequence.** The stub's steps took between 1.2 s and 2.5 s in the probes of the finders and skeptics. (PINNED 2026-12-24)
On a loaded machine the record comes too late, the wrapper answers `NOT-STARTED`, and the arm reads `1 1` where it wants `6 0`.
That is a red against correct code in a held suite, the kind of round 1's H5.
No product path is touched.

**Fix** (all three proposals were judged INSTANCE-ONLY; this is the skeptics' class-level fix).

1. In the one `sed` line of arm 14h4, set `PASS_START_LIMIT_SECONDS` to 15, so that all three stub cases get the room: the sleeping stub, the `exit 5` stub and this one.
2. In this stub, drop the `sleep 1` before the record and raise the later `sleep 5` to 20, so that it still outlives the limit. The sleeping stub's 60 already does.
3. Change the arm's comment to the new limit.

Finding 4's skeptic named about 20 for the limit and 25 for the sleep, which works as well.
The finders' proposals widen or reorder this one case and leave its siblings on the short clock.
One of them, writing the record with builtins alone, does not work, because the run directory has to be created first.

**Left-shift gate.** `run-gates canary` runs the arm but catches a race only by chance.
A check that no fixture sets a start limit under a declared floor would cover the class.

### M3 — Under `--at` the copy can be removed while the inner wrapper still works in it (findings 5, 12)

`tools/run-gates/pass-legs.sh@d3f460ea:344`, `tools/run-gates/pass-legs.sh@d3f460ea:559`

**What is wrong.** On an interrupt the outer script's `remove_copy_check` gives its child's group ten seconds and then removes the copy.
The inner wrapper now lists the process tree, then waits up to ten seconds of its own, and then sleeps one more after a KILL.
The outer clock starts first and is no longer than the inner one, so it ends first whenever the inner grace is used up.
A wedged descendant, or a runner whose own cleanup is slow, uses it up.

**Consequence.** `git worktree remove --force` runs on a copy in which the inner wrapper, and possibly the runner, is still alive.
On Windows that can fail and leave the copy with a NOTE.
Round 1's M3 named this very consequence, so that item is closed for the hang and only narrowed here.
A probe of the inner steps over a runner that ignores TERM took 11 s to 12 s. (PINNED 2026-12-24)
No foreign process is ended, and a later `--at` run removes the copy.
Both existing TERM arms miss it: one uses `--at` with a leg that dies at once, and the other runs without `--at`.

**Fix.** Finding 5's proposal was judged INSTANCE-ONLY, and this is the skeptic's class-level fix.

1. In `remove_copy_check`, use `stop=$((SECONDS + 30))`, with a comment that sums the inner bounds: eleven seconds for `ps`, ten of grace, one after the KILL.
2. Correct the comment above the function and the words "ten seconds to empty" in `tools/run-gates/README.md`.

Finding 12 proposed 20 for the same line, judged SOUND for the measured time.
The larger figure is used here because the inner worst case on the `ps` branch is about 22 seconds. (DERIVED from the bounds in the code)
If M4 changes the inner bound, this figure must grow with it.

**Left-shift gate.** In `run-gates canary`, a `--at` case whose stub runner takes longer than ten seconds to answer TERM.
Assert exit 143, no copy left, and no process of the child's group alive when the copy is removed; it must go red with the outer grace back at ten.

### M4 — An interrupt can orphan the processes of a running python leg (finding 11)

`tools/run-gates/pass-legs.sh@d3f460ea:603`

**What is wrong.** The new trap calls `remove_runner_tree` on every interrupt, also once legs are running.
That function walks `/proc` parents alone and sends KILL to all it lists right after the TERM.
A bash that a native python started has parent 1 there, so the walk does not see it.
The runner's own cleanup, `reap.py --kill-msys`, walks the Windows parents too, but it now finds its root already dead.
The runner is also killed after ten seconds, while its cleanup may take up to two minutes.

**Consequence.** A program that such a bash is running goes on after the run has ended, and the NOTE does not name it.
A skeptic rebuilt the leg's shape: the direct bash child died in 7 of 7 runs, and a `sleep` one level below it survived in 10 of 10. (PINNED 2026-12-24)
So the defect is narrower than the finder claimed, but real.
Before the repair the trap sent TERM alone and waited, and the runner's cleanup reached these processes.
It is a new source of the leftovers this build exists to remove.
No process of another owner is ended.

**Fix** (the finder's proposal was judged INSTANCE-ONLY; this is the skeptic's class-level fix).
Cure it inside `remove_runner_tree`, so that the interrupt and the start limit share it.

1. List the tree and send TERM to the runner.
2. Where the process monitor resolves, run `reap.py --kill-msys` under a `timeout` on each direct child of the runner, before any KILL from the `/proc` list. The parent links still exist then, and the runner stays alive to run its own trap.
3. Run the present KILL loop as the fallback, and then the bounded wait.
4. Give the whole step one total bound, and make the wait in `remove_copy_check` longer than that (M3).

The finder's proposal cures an interrupt after a leg has started, and leaves the start-limit and pre-leg paths on the old walk.
This edits the function that H1 edits, so H1's job-table test must stay in front of every signal.

**Left-shift gate.** In `run-gates canary`, a runner whose native python child starts a bash that itself runs a `sleep`: after TERM to the wrapper the `sleep` must be gone.
Testing the direct bash child would prove nothing, because it dies either way.

### M5 — Removing the residue call at a bar's start turns no suite red (finding 6)

`tools/run-gates/run-gates.sh@f7b4fc71:3389`

**What is wrong.** The AC6 arm used to cut the live call out of the runner, so deleting the call made the arm fail.
The repair moved the code into `run_own_residue`; the arm now cuts out only that function and calls it itself.
Arm 9e1 covers only the second call, after a timed-out leg.

**Consequence.** The line that makes a bar end its own leftover at its start can be deleted, and every suite stays green.
The wedge that this build answers would return unseen.
The call is present and in the right place today, and losing it would leave a process standing, which is the safe direction.
The finder asked for this before the push; the skeptic judged that it does not stop it.

**Fix** (judged SOUND by a skeptic, who prefers this one of the two options proposed).
Run a small real bar whose process-monitor directory holds a stub `tether.py` that logs its arguments.
Assert one `residue --root ... --cause ...` call, logged before the first leg starts.
Raise `FLOOR_ASSERTIONS`.
The other option, a slice of the runner's block, would end inside an unclosed `if` as proposed and needs its end line moved.

**Left-shift gate.** The arm belongs in `run-gates evidence`; stage the red by deleting the call in a copy.

### M6 — Two guards the repair added to `read_script` have no case (finding 8)

`tools/process-monitor/tether.py@a1f0d76b:971`, `tools/process-monitor/tether.py@a1f0d76b:976`

**What is wrong.** The first guard returns None when the working directory of a process could not be read.
The test stub always answers a readable directory, so it is never staged.
The second accepts a deleted script only in a scratch copy, `<name>.<digits>/`, under this repository's common dir.
No case has a deleted script under that directory with another shape.

**Consequence.** With the first guard cut, a relative script name is resolved against the verb's own directory, so a process of unknown directory is taken to run this repository's script.
With the second loosened, any deleted path under `.git` counts.
Either change keeps the suite green.
The code is correct as shipped, and the start-record proof must still hold, so the effect is contained.
Round 1's H3 asked for one case per guard.

**Fix** (judged SOUND by a skeptic). Give `run_residue_stubbed` a `cwd` parameter and add two cases to `test_residue_guards_keep_the_verb_off`:

- `cwd unread`: an empty directory with the relative `wedge.sh`, run with the process directory set to `repo`, so that a cut guard goes red;
- `gone under common, no copy`: the command `<repo>/.git/worktrees/x/gone.sh`.

Each expects no candidate and no end.

**Left-shift gate.** Both cases belong in `process-monitor census selftest`, each staged red by cutting its one guard.

## LOW

### L1 — Two behaviours of `remove_runner_tree` have no arm (finding 10)

`tools/run-gates/pass-legs.sh@d3f460ea:559`

**What is wrong.** The wait now covers the whole tree, to stop a false `NOTE still running`, and no test names that text.
The KILL for a runner that ignores TERM is not staged either: both waiting stubs of arm 14h4 exit on TERM at once.

**Consequence.** Undoing either behaviour stays green.
Both work today, by the skeptic's own runs.

**Fix** (the finder's proposal was REJECTED; this is the skeptic's corrected fix).

1. Add a stub with `trap '' TERM` over a loop of short sleeps. TERM to the wrapper must give 143 in under twenty seconds, with the stub's pid gone.
2. For the wait, do not rely on the live race. Cut `remove_runner_tree` out of the script by its function lines, as arm 16 does for another function, and run it with a shell function named `kill` in front of the builtin. That function reports the runner gone at once and one listed descendant alive for about a second longer. Assert that no `NOTE still running` is printed.

With the wait on the runner alone, the second arm is red every time.
Once H1's fix is in, the sliced function also needs `check_runner_job` or a stand-in for it.

**Left-shift gate.** Both arms belong in `run-gates canary`.

### L2 — The module's usage line names one of the verb's two callers (finding 14)

`tools/process-monitor/tether.py@a1f0d76b:13`

**What is wrong.** The line still says that `residue` is "asked at a bar's start".
The repair added a second call after a timed-out leg and corrected the README, the help page and STOPS section 14, but not this line.

**Consequence.** A reader of the header learns of one caller out of two; behaviour is not affected.

**Fix** (judged SOUND by a skeptic). Change the comment to `# a bar's own leftover, asked at a bar's start and after a timed-out leg that left one`.

**Left-shift gate.** None fits one sentence of a docstring; it is an instance of the class `amendment-leaves-its-other-half-standing`, which the checklist already holds.

review-shape kind=diff-review round=2 intensity=full at=synth raw=14 confirmed=13 refuted=0 merged=1 unverified=0 blocker=0 high=2 medium=8 low=3 agents=11 out-tokens=195389 trigger=opt-in shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=- count=2 state=-

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/run-gates/run-gates.sh@f7b4fc71:4654 | medium | - | refuted | duplicate of id=3. Both name one defect: `derive_residue_fault` in tether.py answers past-limit at `now > start + limit`, with `start` floored to a second and taken before `timeout` is spawned, and the new mid-run `run_own_residue` call in runleg reaches it while another leg is still inside its real bound or its `-k 5s` grace. I read that code and the mechanism is real. This item differs only in putting the victim leg in a second bar of the same session. That variant was already partly reachable at the base, where the verb ran at each bar's start and read every worktree's records; the diff adds the mid-run calls. Its fix is the better of the two. `timeout` leads the leg's group, so its msys pid is the group id. `listed` already holds every msys pid. In the runner's own call `timeout` has been waited for, so the true leftover is still ended. No case in the existing guard test lists a pid 7, so none would break. It is not a reason to stop the push. | sound | - | - |
| 2 | correctness | tools/run-gates/pass-legs.sh@d3f460ea:560 | high | high | confirmed | Read at d73dd901 lines 555-560 and at the base. The base loop waited on `kill -0 "$PL_RUNNER"` alone, so it ended with the runner and the KILL followed at once. The fold waits on `kill -0 "${tree[@]}"`. I ran this on this host's bash 5.3.15: with one ended and one live child, `kill -0 $a $b` returned 0 and `kill -0 $a` returned 1. So when a wedged descendant survives its KILL while the runner takes TERM and exits, the shell reaps the runner, the loop runs on for up to 10 s, and line 560 sends `kill -9` to a bare pid that nothing proves is still the runner. The new INT/TERM/HUP trap reaches the same line. Harm needs that pid to be reused by a process this user may signal within about 10 s, which is very unlikely. The consequence is an unproved end of a foreign process, which the stated security model ranks worst, so it grades high for a narrow path. By that model it should be fixed before the push, and the fix is small. The proposed `jobs -pr` test works: in my probe it listed only the live child from inside a command substitution. It guards only the TERM and the final KILL, though. On re-entry through the trap after the runner has ended, the tree is still seeded from the stale pid, and the loop at line 557 would send KILL to the descendants of whichever process now holds it. | instance | - | new:signal-sent-to-an-unproved-pid |
| 3 | correctness | tools/process-monitor/tether.py@a1f0d76b:1033 | medium | medium | confirmed | Read in the code. runleg takes `s` before it spawns `timeout -k 5s "$bound"`, `write_start_record` stores `s / 1000000000` floored, and `derive_residue_fault` accepts at `now > start + limit`. The real deadline is therefore later by the floored fraction plus the spawn delay, and the 5 s `-k` grace follows it. The diff adds `run_own_residue` in the worker of a timed-out leg that kept a member, while sibling legs of the same bar run. At the base the verb ran only at the bar's start. A sibling's record has the same session, and with no `.leg` row its window closes at the run directory's last write, which the rewritten start record has just refreshed. A parentless repository-script helper of that sibling then meets every condition and is ended. No check in `cmd_residue` asks whether the leg's `timeout` still lives. The path is narrow: a leg must time out and leave an unkillable member, a sibling must have an orphaned helper, and the gap is a few seconds. The harm stays inside the same session's own run, so medium, and it need not stop the push. The proposed margin only guesses at the delay: a spawn slower than the margin on a loaded machine reopens the gap. It also holds back the runner's own mid-run call, whose leg has no `.leg` row yet, unless an added wait or exemption is built. | instance | - | new:missing-evidence-read-as-proof |
| 4 | correctness | tools/run-gates/run-gates.test.sh@584d7887:5519 | medium | medium | confirmed | Read run-gates.test.sh@d73dd901:5503 and 5519-5522. The module with the 3 s limit is still installed when the new stub runs, and the real pass_legs.py is only restored on line 5522. The stub starts bash, spawns mkdir, sleeps 1 s, and only then writes 0.start. tools/run-gates/pass-legs.sh@d3f460ea:611-618 looks for *.start and then compares whole-second SECONDS, polling once a second. The usable time is therefore between a little over 2 s and about 3 s. I re-timed the same stub body five times on this node: 2096, 2503, 2163, 1495 and 1542 ms. That is worse than the finder's figures and already at the edge of the window. A late write gives NOT-STARTED with exit 1, so the arm reads '1 1' where it wants '6 0'. The diff adds this arm, so it is in scope: it is a defect in the M5 fix, not a repeat of H5. It is a false red in a held test leg, with no product effect, and does not stop the push. On the fix: it cures this case, but two sibling stub cases stay under the 3 s limit. AC7's stub must fork, write its pids and exec sleep within 3 s. The 'exit 5' stub must start and end within 3 s. | instance | - | new:fixture-limit-its-own-startup-can-exceed |
| 5 | seams | tools/run-gates/pass-legs.sh@d3f460ea:559 | medium | medium | confirmed | Read pass-legs.sh@d73dd901. remove_copy_check (343-351) sets its 10 s deadline before it sends TERM to the child's group. When the deadline passes it calls remove_scratch_worktree, with no KILL and no check that the group is empty. The inner trap now runs remove_runner_tree. That walks /proc (or runs ps, bounded at 10 s plus 1 s), and only then starts its own 10 s deadline, and then sleeps 1 s after a KILL. Whenever the inner grace is used up, the inner wrapper must outlive the outer deadline. I checked that `kill -0` with several pids returns 0 when any one is alive, so one unkillable descendant holds line 559 for the full 10 s. Round 1's M3 named this --at consequence, and the fold bounded only the inner side, so this is a gap in the fix and not a repeat. The tests miss it: run_pl_killed uses --at with a leg that dies at once, and the new TERM case runs without --at. The effect is contained: the copy is removed or left with a NOTE while the inner side finishes a second or more later. No foreign process is ended and a later run sweeps the copy. It does not stop the push. On the fix: the direction is right, but its example of 20 s is shorter than the inner worst case on the ps branch, which is about 11 + 10 + 1 = 22 s. | instance | - | class:amendment-leaves-its-other-half-standing |
| 6 | verification | tools/run-gates/run-gates.sh@f7b4fc71:3389 | high | medium | confirmed | Searched run_own_residue and _pm_tether at both commits. At the base, tools/run-gates/run-gates.evidence.test.sh@a5a4c399:1495 sliced the live call block out of the runner from `_pm_tether=` to `fi`. Deleting that block emptied the slice, and the arm that wants a NOTE went red. At the head, line 1505 slices only the function body and line 1507 calls it itself. Arm 9e1 (tools/run-gates/run-gates.test.sh@584d7887:4125) slices only the runleg call at tools/run-gates/run-gates.sh@f7b4fc71:4654. No other test names the residue verb through a real bar, so deleting tools/run-gates/run-gates.sh@f7b4fc71:3389 turns no suite red. The fold introduced that loss of coverage. The base arm did not check the call's position either, so only the deletion half is new. I grade it medium, not high: the call is present and in the right place today, nothing shipped is wrong, and losing it would leave a leftover standing, which is the safe direction under the stated security model. It is worth one arm but does not by itself stop the push. On the fix: the second option, a real bar with a stub tether.py that logs its argv and one residue call asserted before the first leg, goes red on deletion and covers the call end to end. Prefer it. The first option's slice would end inside an unclosed `if`, so it would need its end line moved. | sound | fold-text-is-unreviewed-surface | class:fold-text-is-unreviewed-surface |
| 7 | verification | tools/process-monitor/selftest.py@e7564914:2821 | high | high | confirmed | At d73dd901, `git grep run_residue_end` over tools finds only the definition (tools/process-monitor/tether.py@a1f0d76b:1036), the call (1093) and the stub (tools/process-monitor/selftest.py@e7564914:2821). The stub ignores `start` and answers ('ended', True). The one live arm, test_residue_ends_its_own_leftover, reaches the real function only with a matching start. The `reused` arms target the sweep's text at tools/process-monitor/tether.py@a1f0d76b:463 and 491. So deleting the comparison at tools/process-monitor/tether.py@a1f0d76b:1042 turns no arm red. The function is unchanged from the base, but the gap is in scope: this fold removed the runner's taskkill and made the verb the only Windows-pid end. It also added the 9e1 comment 'the process-monitor kit's self-test covers the end', which is not true of the pid-reuse check. One sub-claim is wrong: passing a wrong start would turn the live arm red, because it would answer `reused`. The shipped code reads correct, so nothing foreign is ended today. The grade rests on the false coverage claim over the worst-outcome guard misleading the next change. The proposed arm, on a process the test started with start+1, None and the true start, goes red when the comparison is cut and touches nothing foreign. | sound | rule-stated-with-no-check-that-fails | class:rule-stated-with-no-check-that-fails |
| 8 | verification | tools/process-monitor/tether.py@a1f0d76b:971 | medium | medium | confirmed | Both guards are new text in this fold: the diff replaces `path = join if cwd else ""` with `if not cwd: return None` and adds the `<name>.<digits>/` match. The stub's read_windows_identity always returns `repo` as the directory, so the empty directory is never staged. read_windows_identity does return "" on a refused open, a start mismatch or a failed memory read. With guard 1 cut, join('', 'wedge.sh') resolves against the verb's own directory. For guard 2, `script gone` resolves to <repo>/gone.sh, outside .git, and `other copy gone` lies in another repository. No case has a missing path under this common dir with another shape, so loosening the regex turns nothing red. The effect is contained: the code is correct as shipped, and the start-record proof must still hold. The two proposed cases each reach exactly one guard and would go red when it is cut: the first because the process directory is set to repo, the second because `worktrees` does not match `<name>.<digits>`. | sound | rule-stated-with-no-check-that-fails | class:rule-stated-with-no-check-that-fails |
| 9 | verification | tools/run-gates/run-gates.test.sh@584d7887:5519 | medium | medium | confirmed | The new stub at tools/run-gates/run-gates.test.sh@584d7887:5519 must start bash, run mkdir and finish `sleep 1` before it writes 0.start, under a fixture limit of 3 s. tools/run-gates/pass-legs.sh@d3f460ea:605-612 takes _pl_t0 from whole SECONDS and ends the run once the difference is >= 3, so the real allowance can be just over 2 s. That leaves about 1 s for starting bash, mkdir and sleep. The round 1 report records calls of 1.2 to 5.0 s on this node. A late record gives exit 1 and NOT-STARTED where the arm wants `6 0`, so correct code turns the suite red. The effect is contained to a flaky test. The fix is instance-only. Its first option still leaves the bash start and mkdir under a limit of about 2 s. Its second widens this one case only. Sibling arms under the same 3 s limit have the same race: the AC7 stub must have written its pids and exec'd `sleep` before the limit, and the `exit 5` stub must have ended before it. | instance | - | new:fixture-limit-its-own-startup-can-exceed |
| 10 | verification | tools/run-gates/pass-legs.sh@d3f460ea:559 | low | low | confirmed | At d73dd9016c, `git grep` over tools/ and help/ finds the text `still running after the run was ended` only at tools/run-gates/pass-legs.sh@d3f460ea:562, so no test names it. The two waiting stubs of 14h4 are one file (stub.sh, copied back for the TERM case). It traps TERM with `exit 143` over one sleeping child, so the KILL after ten seconds is never reached. The wait over the whole tree came in with 1732286e82, whose message gives the false NOTE as its reason. The interrupt path also reaches the escalation for the first time in this diff. Both are missing checks over code that works: I ran the extracted function over a runner that ignores TERM, and it was ended in 11 s and 12 s with no NOTE. Effect: a regression would stay green, and nothing is wrong today. This does not stop the push. On the fix: the stub that ignores TERM is good. The NOTE assertion does not catch the regression it is meant for. I put the old wait back in a copy of the function and ran it 8 times over the 14h4 stub shape, 5 times over a nested tree, and 15 times over three other shapes. It never printed the NOTE, because the false NOTE is a timing race. That half of the arm would stay green with the wait reverted. | unsound | - | class:rule-stated-with-no-check-that-fails |
| 11 | intent | tools/run-gates/pass-legs.sh@d3f460ea:603 | medium | medium | confirmed | The defect is real, but its mechanism is narrower than claimed. The trap at 603 calls `remove_runner_tree`, which walks /proc ppid only and sends KILL to every listed descendant right after the TERM. I rebuilt the leg shape (runner, worker, timeout, bash, python, bash). The walk listed `bash bash timeout bash python` and never the bash that python started, whose ppid reads 1. That direct bash child did NOT survive: it was gone in 7 of 7 runs, because on this host the msys `kill -9` of a native python also ends its direct bash child. The finder showed only that the walk missed it, not that it lived on. One level deeper the claim holds: a `sleep` started by that bash survived in 10 of 10 runs. A python leg whose bash child is running a program therefore leaves that program running, and the NOTE does not name it. At 46f0aa3f the trap sent TERM alone and waited. The runner's `cleanup` then ran `run_outstanding_reap`, and `reap.py --kill-msys <worker>` walks both parent graphs (`build_walk`) and would reach it. Now the worker is already dead, so reap.py refuses with `resolves to no census row`. The runner is also killed after 10 s, against a reap bound of 120 s. So the diff introduced this. The effect is a leftover; no process of another owner is ended. This does not stop the push. On the fix: it cures an interrupt after a leg has started. Its fallback, and the start-limit and pre-leg paths, still use the /proc-only walk and orphan the same processes. Its proposed test stub has no reap of its own, so it would fall through to that same walk and fail. | instance | amendment-leaves-its-other-half-standing | class:amendment-leaves-its-other-half-standing |
| 12 | intent | tools/run-gates/pass-legs.sh@d3f460ea:344 | low | low | confirmed | Read at d73dd9016c: `remove_copy_check` (line 344) sets `stop=$((SECONDS + 10))` before its group TERM, then removes the copy. The inner wrapper gets that TERM, first lists the process tree, then sets its own `SECONDS + 10`, and only after that sends KILL to the runner and sleeps 1 s. The outer clock starts first and is no longer than the inner one, so it ends first whenever the runner stays alive for the full grace. I ran the extracted function over a runner that ignores TERM: it took 11 s and 12 s, which matches the 12 s in the acceptance ledger. A runner whose own reap takes over ten seconds reaches the same overlap. On scope: line 344 is unchanged and the base was worse, since its inner wait had no bound. I still count this as a flaw in the repair, because the diff chose an inner grace equal to the outer one, and M3 names this very consequence. M3 is therefore closed for the hang and only narrowed for `--at`. The remaining window is one to a few seconds. The result is at worst a `git worktree remove --force` that fails and prints a NOTE, or a copy removed under a runner about to be killed. No process of another owner is touched. This does not stop the push. The fix is sound for the code as it stands: 20 s covers the measured 12 s. If the longer wait proposed in id=11 is adopted, this figure must grow with it. | sound | amendment-leaves-its-other-half-standing | class:amendment-leaves-its-other-half-standing |
| 13 | intent | tools/run-gates/run-gates.test.sh@584d7887:5519 | medium | medium | confirmed | The arm is new in this diff, at tools/run-gates/run-gates.test.sh@584d7887:5519, so it is in scope. It is a new arm and not a repeat of H5, which was the real runner under the 3 s limit. The fixture's pass_legs.py still sets PASS_START_LIMIT_SECONDS = 3 when the arm runs; the shipped module is copied back only afterwards. The wrapper takes `_pl_t0=$SECONDS` before it starts the stub, polls about once a second, and ends the runner at the first poll that finds no `*.start` and a whole-second difference of 3 or more. That can be little more than 2 s of real time. In that window the stub must start bash, run an external mkdir, sleep a full second and only then write 0.start. A read-only copy of that process shape (bash, one mkdir process, sleep 1) took 1.17 to 1.34 s here in five runs. It passes on a quiet node, but less than about 2 s is left, and slow process starts under load use that up. Correct code would then read `1 1` where the arm wants `6 0`. The effect is a false red in a held suite, with no product path touched, so it does not stop the push. On the fix: its second option, a 15 s limit with a stub that outlives it, cures this arm. Its first option does not work as written: the record goes in gate-run/<run id>, the id holds the wrapper's time and pid, and builtins cannot create that directory. Both options also leave the AC7 arm just above on the same 3 s clock. That arm's stub must start bash, fork and exec `sleep` before the limit, or the finding names bash and not `sleep`. | instance | - | new:fixture-limit-its-own-startup-can-exceed |
| 14 | intent | tools/process-monitor/tether.py@a1f0d76b:13 | low | low | confirmed | tools/process-monitor/tether.py@a1f0d76b:13 at the head still reads `# a bar's own leftover, asked at a bar's start`, unchanged from the base. This diff made it incomplete: runleg in run-gates.sh (about line 4654) now also calls run_own_residue when a timed-out leg's group keeps a member. The process-monitor README, the help page, the run-gates README and STOPS section 14 all state the second call, and the rest of the module header does not. It is a comment with no effect on behaviour, and it does not stop the push. The fix is sound: a search of tools, skills and help found no other text that names only the bar's start, and the help page's usage fingerprint is computed from the row in tools/govkit/usage.toml and not from this docstring, so the edit makes no anchor stale. | sound | amendment-leaves-its-other-half-standing | class:amendment-leaves-its-other-half-standing |
