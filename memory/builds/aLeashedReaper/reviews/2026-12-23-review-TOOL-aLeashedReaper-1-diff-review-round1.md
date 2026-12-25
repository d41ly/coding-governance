**Serves:** diff-review TOOL-aLeashedReaper-1 TOOL-aLeashedReaper-2
**Caused-by:** TOOL-aLeashedReaper-1

# aLeashedReaper — Tier-2 diff review, round 1

*2026-12-23. The range holds the build's spec commit and its two units: TOOL-aLeashedReaper-1 (a run ends its own wedged leftover, and a pass-leg run that starts no leg says so) and TOOL-aLeashedReaper-2 (the quick check of a pass scans the bar's own files). Five finder lenses ran, then skeptic batches prompted to refute each finding, then this synthesis. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer. Intent: no spec was supplied to the harness; its `context` was the caller's statement, read beside the range's commit messages. The checklist had 67 items, acquired by the harness from `--for-diff 2199c446a025c1c1743a60dfb45e5780cb695556..46f0aa3f9365bfec48d54e7c24467d8665edbf0e`, each assigned to exactly one of 5 lenses: security 14, correctness 14, seams 13, verification 13, intent 13. By design: the caller's byDesign, and 1 invariant from the checklist's by-design block.*

**Range reviewed: `2199c446a025c1c1743a60dfb45e5780cb695556...46f0aa3f9365bfec48d54e7c24467d8665edbf0e`**

**Round: 1.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER, and five items are HIGH.
Two of them break the rule this build exists to keep, that no process is ended without proof that it is the run's own.
The runner force-ends a bare Windows pid that nothing pins (H1), and the residue verb reads a live parent that has called `exec` as no parent (H2).
Both paths are narrow, which is why they are HIGH and not BLOCKER.
H4 is the defect most likely to be met in daily use: the 120 s start limit is shorter than three recorded healthy runs. (PINNED 2026-12-23)
Its cure changes a figure the owner ruled, so it needs the owner's answer.
H3 and H5 are test arms: one set is missing, and one arm is wrong as written.
I recommend folding all five HIGH items before the landing, with M1 folded beside H2, because one change cures both.

## Review shape

Intensity full, raw 25, confirmed 23, refuted 0, merged 2, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 4 | 3 | 0 | 1 | 0 | 0 | 1.00 |
| seams | yes | 5 | 4 | 0 | 1 | 0 | 0 | 1.00 |
| verification | yes | 6 | 6 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 6 | 6 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 15 items (0 blocker, 5 high, 7 medium, 3 low).
Adjudicated tally by raw confirmed finding: 23 (0 blocker, 7 high, 12 medium, 4 low).
The tallies differ because six items each cover two or three findings of one defect.
Every confirmed finding keeps its binding grade.
Two of those grades are the skeptic's and not the finder's: finding 19 rose from LOW to MEDIUM, and finding 21 fell from HIGH to MEDIUM.
Findings 5 and 10 are duplicates of findings 3 and 7, counted as merged; the appendix shows their verdict cell as `refuted` for that reason alone.
No refuted finding was shown and no same-address pair exists, so no twin is flagged.

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 5/5 returned, 0 DIED.
- Verdicts: 0 contradictory demoted to unverified, 0 orphaned duplicate refutations demoted, 2 duplicate refutations counted as merged confirmations, 0 spurious discarded, 0 duplicates.
- Fixes on confirmed findings: 19 judged sound, 1 judged unsound, 3 judged instance-only, 0 none proposed, 0 not judged.
- Severity on confirmed findings: 0 ungraded by the skeptic, 2 re-graded by the skeptic.
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Dispositions: unclassed `refuse`; 67 class slugs and 258 leg names from `tools/gate-legs.json` were handed.

The caller asked that no process be ended, no sweep run, and no bar or self-test suite started.
So no suite result stands behind this report: each claim about an arm comes from reading its source.

## HIGH

### H1 — The runner force-ends a Windows pid it has not pinned (finding 1)

`tools/run-gates/run-gates.sh@46f0aa3f:1392`

**What is wrong.** From its second round on, `remove_group_residue` sends `kill -9 "$p"` to a group member, reads `/proc/$p/winpid` and `pgid`, and then starts `taskkill //F //PID "$w"`.
It holds no handle on the process and compares no creation time.
The group is read again before `taskkill` is spawned, so that check does not cover the time `taskkill` takes to start.

**Consequence.** The `kill -9` can free the Windows pid while `taskkill` is still starting, and Windows can give that pid to any new process.
`taskkill` then ends a process of another session with no proof of ownership.
Calls that ended nothing took 1.2 s to 5.0 s on this node, so the window is wide.
The path needs a member still listed after round one that then dies and has its pid reused, which is unlikely.
The base sent only the msys `kill -9`, so this forced end is new.

**Fix** (judged SOUND by a skeptic). End the member through a handle that pins it, as `tether.py#run_residue_end` does.
Capture the winpid and the creation time before the first signal, open the handle, compare the start, read the member's `/proc` winpid and group again while the handle is held, then terminate.
Where the process-monitor kit is absent, skip the Windows end and leave the pid in `RESIDUE_LEFT`.
At the least, never start `taskkill` in the iteration that has just sent `kill -9`; that narrows the race and does not close it.
Arm 9e1 slices this function out, so it has to change with it.

**Left-shift gate.** In `run-gates canary`, extend arm 9e1 with a stand-in for the Windows end that records its target, and red when the target's creation time is not the one captured from the group member.
A source check that no shipped script passes a bare pid to `taskkill` with the force flag would cover the class.

### H2 — A live parent that has called `exec` reads as no parent (findings 2, 20)

`tools/process-monitor/tether.py@46f0aa3f:1053`

**What is wrong.** `cmd_residue` takes `not edges[row["winpid"]]` as the whole proof that a process has no live parent.
Those edges come from `scope.build_edges`, which drops an edge when the child is older than its parent.
An MSYS `exec` keeps the msys pid but gives it a new Windows process with a later start.
So a live parent that started a child and then called `exec` looks younger than the child, and its edge is dropped.

**Consequence.** A process with a live parent becomes a candidate for the end, against the first of the four conditions that the spec, STOPS section 14 and the help page promise.
Two skeptics reproduced it read-only with a parent that starts a background child and then execs: the parent was live in the msys rows, and the child's parent set was empty.
The shape is common in leg scripts.
The other three conditions still hold, so the process ended would be one of this run's own, past its limit; that is why the path is narrow.

**Fix** (judged SOUND by a skeptic for both findings). In `cmd_residue`, also require that the msys parent is absent: `msys_ppid` is 1, or names no msys pid in the rows read, with no start-time comparison.
A reused msys pid then only leaves a process alone, which is the safe direction, and a true orphan with parent 1 stays a candidate.
Build it together with M1, over the set of every listed msys pid.

**Left-shift gate.** In `process-monitor census selftest`, an arm whose parent forks a child and then execs: the child must be alive after the call and no candidate, red when the new check is removed.

### H3 — The guards that keep the verb off foreign and live processes have no arm (findings 9, 14, 22)

`tools/process-monitor/selftest.py@46f0aa3f:2757`, `tools/process-monitor/tether.py@46f0aa3f:1053`

**What is wrong.** Spec section 7 says this suite covers "each condition of the verb", staged by taking out one condition at a time.
The new tests cover `derive_residue_fault`, `check_own_record`, `read_start_records` and one live end, whose only negative case is a record of another session.
No arm reaches the guards that sit in `cmd_residue` and `read_script`: no live parent, a script of this repository, the caller's own chain, the image list, `PROCMON_KEEP`, modes `report` and `off`, and the refusal of `-c`, `-m` and `-e`.

**Consequence.** Any of these guards can be deleted with no assertion written to notice, on the path that ends processes.
H2 shows that one of them is already defective.
The other guards read correct as shipped, so nothing wrong is ended today because of this gap, but the claimed coverage will mislead the next change.

**Fix.** The proposals of findings 9 and 14 were judged INSTANCE-ONLY: each cures its cited cases alone, leaving other guards untested.
The skeptics' class-level fix is to cover every guard.
Drive `cmd_residue` with stubbed `read_msys_rows`, `read_process_table`, `read_script` and `run_residue_end`, one case per guard: a live parent, a script of another repository, a kept image, mode `report`, mode `off`, an image outside the list, and a parentless ancestor in the caller's own chain that otherwise meets every condition.
Give each case a start record that otherwise proves it, so only the guard under test keeps it alive.
Assert in each that no end was sent and that the output is exactly the expected one, beside one control case that is ended.
Cover `read_script` itself with `bash -c`, `python -m` and `node -e` command lines.
Stage each red by removing that one guard, and never stage a removed guard against the live process table.
Finding 22 proposed the same stubbed approach, judged SOUND for the cases it names.

**Left-shift gate.** These arms belong in `process-monitor census selftest`.
For the class, the spec check could require one named arm or staged break per condition that a `New arm:` line claims to cover.

### H4 — The 120 s start limit is shorter than recorded healthy starts (finding 16) (PINNED 2026-12-23)

`tools/run-gates/pass_legs.py@46f0aa3f:91`

**What is wrong.** `PASS_START_LIMIT_SECONDS` is 120, and the build's record supports it with one start of 42 s. (PINNED 2026-12-23)
Recorded pass-leg runs took 121 s, about 145 s and 162 s to start their first leg, and each then ran its legs. (PINNED 2026-12-23)
Others took 103 s to 118 s. (PINNED 2026-12-23)

**Consequence.** The wrapper would end those healthy runs, record `NOT-STARTED` and exit 1.
This worktree's own record already reads `NOT-STARTED`, `wall_s 120`, for head 46f0aa3f93.
A red from this check therefore does not prove that a run is stuck.
It fails closed: the cost is a false red and a repeated run, never a false green.

**Fix** (the finder's proposal was REJECTED; this is the skeptic's corrected fix). Take the measured starts, up to 162 s, to the owner, whose ruling set the two minutes, and raise `PASS_START_LIMIT_SECONDS` well above them. (PINNED 2026-12-23)
If a clock that resets on progress is wanted instead, key it on a signal the runner emits throughout its preflight, before the run directory and the header exist, and end the run only when that signal stops for the whole limit.
A reset keyed on the run directory or the header does not work: in the slow runs those were written about 120 s, 138 s and 149 s after the start, at or after the kill. (PINNED 2026-12-23)

**Left-shift gate.** A check beside `leg ceilings clear their evidenced maximum` that reads the recorded time to first leg and reds when the start limit is not above the slowest healthy start by a declared margin.

### H5 — An arm runs the real runner under a 3 s start limit (finding 15) (PINNED 2026-12-23)

`tools/run-gates/run-gates.test.sh@46f0aa3f:5497`

**What is wrong.** Arm 14h4 writes the fixture's `pass_legs.py` with a start limit of 3 s at line 5483. (PINNED 2026-12-23)
Its last case restores the real `run-gates.sh` but not that module, which is copied again only in arm 14i.
So the real runner, over one skipped leg, is watched with a 3 s limit. (PINNED 2026-12-23)

**Consequence.** The suite's own comment puts the runner's fixed startup at 19 s on node `a`. (PINNED 2026-12-23)
The watch therefore ends the run at 3 s and the wrapper exits 1 with `NOT-STARTED`, where the assertion wants `0 not-run 0`. (PINNED 2026-12-23)
The arm reds against correct code, and on a faster host it is a race.
The suite is held and was not run, so nothing has shown this yet.

**Fix** (judged SOUND by a skeptic). Restore the module with `cp "$KITDIR/pass_legs.py" "$PLR/$KIT_REL/pass_legs.py"` before line 5497.
It then lands in the first of the case's two commits, outside the `HEAD~1` diff, and the stub cases keep the 3 s limit. (PINNED 2026-12-23)

**Left-shift gate.** `run-gates canary` runs this suite and would catch it, so run that leg before the landing.
A helper that swaps a fixture module and restores it at the end of its own case would prevent the class.

## MEDIUM

### M1 — A parent row that was not read counts as no parent (findings 3, 21)

`tools/process-monitor/tether.py@46f0aa3f:945`

**What is wrong.** `read_msys_rows` drops every row without four fields and checks only the `end` line, although its docstring says it raises when the read is not whole.
`scope.build_edges` then adds no edge for a child whose parent has no row.
It also adds none when the parent's Windows pid is missing from the later Windows table read, as happens when the parent execs between the two reads.

**Consequence.** Missing evidence passes the no-parent condition, against the module's own rule that a failed read ends nothing.
The partial-row half is weaker than first claimed: in 12 s of churn the 258 partial rows seen all belonged to exiting processes. (PINNED 2026-12-23)
The gap between the two reads stands.
The effect is contained, because the group, window, owner and limit conditions must still hold.

**Fix** (judged SOUND by a skeptic for both findings). Keep the msys pid of every listed entry, partial ones included, in a set of known-live pids.
Treat a candidate whose `msys_ppid` names one as having a parent, or leave it with the reason that its parent could not be read.
This also covers H2.

**Left-shift gate.** In `process-monitor census selftest`, an arm that feeds a parent row of three fields, and one whose parent's Windows pid changes between the reads; each expects the child left alone.

### M2 — The Windows end is silently switched off by an inherited MSYS variable (finding 4)

`tools/run-gates/run-gates.sh@46f0aa3f:1392`

**What is wrong.** `taskkill //F //PID` relies on MSYS turning `//F` into `/F`.
An inherited `MSYS_NO_PATHCONV` or `MSYS2_ARG_CONV_EXCL` switches that off, `taskkill` rejects the call, and the redirect with `|| true` hides the refusal.

**Consequence.** In a session that exports either variable the new second end never works.
`RESIDUE_ENDED` still counts the attempt, though `RESIDUE_LEFT` and the health line still name the survivor, so the behaviour falls back to the base's.

**Fix** (judged SOUND by a skeptic). Set the conversion for this one call: `MSYS_NO_PATHCONV=1 MSYS2_ARG_CONV_EXCL='*' timeout 10 taskkill /F /PID "$w"`.
If H1 moves the end to a pinned handle in Python, this defect goes away.

**Left-shift gate.** Run arm 9e1 once with `MSYS_NO_PATHCONV=1` exported.
A `shell hygiene` rule could refuse a double-slash option to a Windows program that does not set the conversion itself.

### M3 — Interrupting a wedged pass-leg run hangs the wrapper (findings 6, 11)

`tools/run-gates/pass-legs.sh@46f0aa3f:603`

**What is wrong.** The new INT, TERM and HUP trap ignores all three signals, sends the runner one TERM, and then runs `wait "$PL_RUNNER"` with no bound.
Bash holds a trapped TERM until its foreground child returns, so a runner blocked on a wedged child does not act on it.
The trap has also left the loop that held the start limit.

**Consequence.** An interrupt during a wedge hangs the wrapper for as long as the wedge lasts, and it then ignores further Ctrl-C and TERM.
`help/pass-legs.md` tells the reader that interrupting ends the runner first.
Under `--at` the outer script stops waiting after ten seconds and removes the copy, while the inner wrapper and runner can live on.
At the base the runner was a plain foreground child, so the hang is new.

**Fix** (judged SOUND by a skeptic for both findings). Bound the trap as `remove_unstarted_run` is bounded.
List the runner's tree, send TERM to the runner, KILL its listed descendants so that its own trap can run, wait at most ten seconds, KILL the runner, and exit 130, 143 or 129.
Split those steps out of `remove_unstarted_run` and call them from both places.

**Left-shift gate.** In `run-gates canary`, a stub runner with a TERM trap over a long foreground child: TERM to the wrapper must give 143 within the grace, with neither process left.

### M4 — A leftover whose script was deleted is neither ended nor named (finding 7)

`tools/process-monitor/tether.py@46f0aa3f:960`

**What is wrong.** `read_script` returns None when the script file no longer exists, and `cmd_residue` then drops the process with no output line.
A `pass-legs.sh --at` run executes its legs from the copy `<common>/gate-pass.<pid>`, which is removed when the run ends.

**Consequence.** A leftover of such a leg stands while the next bar reports no candidate for it.
The verb promises to name each candidate it leaves, and its list of what it does not reach omits this case.
No wrong process is ended.

**Fix.** The finder's proposal was judged INSTANCE-ONLY: it names the `gate-pass` prefix alone, and a removed worktree cannot be recognised in general.
The skeptic's class-level fix goes in `read_script`, before the file test.
There, recognise a path under this repository's common dir in any scratch worktree the kit makes (`gate-pass.<digits>/`, `gate-pm.<digits>/`, `gate-attr.<digits>/`, `selftest-baseline-wt.<digits>/`) as this repository's script without needing the file, and return its path relative to that prefix.
The other proofs then decide as they do now, and each unproved process gets its `residue left` line.
Name any other deleted script path in the `does not reach` lists of the header, the README and the help page.

**Left-shift gate.** In `process-monitor census selftest`, an arm that removes the scratch worktree after the plant starts and expects a line that names the plant.

### M5 — The pass-leg watch and its signal traps have no arm for three stated cases (findings 12, 17, 23)

`tools/run-gates/run-gates.test.sh@46f0aa3f:5478`, `tools/run-gates/pass-legs.sh@46f0aa3f:603`

**What is wrong.** Arm 14h4 is labelled for AC7 and AC8 but leaves out three of their cases.
No stub writes a start record and runs on past the limit.
No TERM goes to a wrapper started without `--at`.
No bystander process is planted beside the runner that is ended.
The older `run_pl_killed` arm passes `--at`, where the outer script signals the whole group, so it stays green without the new traps.

**Consequence.** If the `*.start` watch stopped matching, every healthy pass-leg run longer than the limit would be ended as `NOT-STARTED`, and this arm would stay green.
The same holds if the traps were removed, or if the end reached past the runner's descendants.
The `*.start` watch and the TERM forwarding read correct today, so those are missing checks; the trap's unbounded wait is M3.

**Fix** (judged SOUND by a skeptic for all three findings). Add three cases to 14h4 under the 3 s limit. (PINNED 2026-12-23)
A stub that writes `gate-run/$GATE_RUN_ID/0.start` after one second and outlives the limit keeps its exit code, with no FINDING.
TERM sent to a wrapper without `--at` gives 143 with the stub's pid gone.
A bystander sleeper survives the AC7 run.
Raise `FLOOR_ASSERTIONS` by the count.

**Left-shift gate.** The arms belong in `run-gates canary`; the TERM case can share its stub with M3's.

### M6 — The new whole-path match has no arm (finding 18)

`tools/run-gates/pass_shell.py@46f0aa3f:134`

**What is wrong.** Every kept finding in the suite's scan arms opens with the touched path.
No arm has a touched path later in the line, or inside a longer path, which is what AC3 of TOOL-aLeashedReaper-2 states.
That spec's New arm line lists AC1, AC2 and AC4 only.

**Consequence.** A return to the old prefix test would hide findings about touched files, and a plain substring test would red a pass for another file's finding.
Either would keep the suite green.
The expression itself reads correct today.

**Fix** (judged SOUND by a skeptic). In arm 14h2, point the row at a stub scanner that prints the scanner's findings header, then `other.sh: names fx/s.sh later` and `x/fx/s.sh: longer`, and exits 1.
Assert one FINDING for the first, and the second only in the NOTE.
Raise the floor and the skip count to match.

**Left-shift gate.** The arm belongs in `run-gates canary`.
A spec check could red on a criterion that no `New arm:` line covers.

### M7 — `check_residue_gone` is not run beside a hanging `ps` (finding 19)

`tools/run-gates/run-gates.sh@46f0aa3f:5249`

**What is wrong.** AC1 names three listings that must not hang on `ps`.
The aLR1-AC1 arm slices only `print_process_rows`, `scan_descendants`, `remove_descendants` and `scan_group`, so `check_residue_gone` is never run by it.

**Consequence.** Putting `ps -ef` back at this one site would restore an unbounded listing on the retry path, and the arm written against that would stay green.
The current code is correct.

**Fix** (judged SOUND by a skeptic). Add `check_residue_gone` to the slice, and call it beside the hanging `ps` with a stubbed `WORK` that holds a live pid in the attempt's `.pid` file; assert that it returns.

**Left-shift gate.** The arm belongs in `run-gates evidence`.
A source assertion that the only `ps -e` in the runner's listings is the fallback inside `print_process_rows` would cover every later site.

## LOW

### L1 — An older conf makes every bar print a refusal (findings 8, 13)

`tools/process-monitor/tether.py@46f0aa3f:1038`, `tools/run-gates/run-gates.sh@46f0aa3f:3387`

**What is wrong.** For a conf that assigns no `PROCMON_OWNER_*` key, `cmd_residue` refuses and exits 1.
The kit's README, its adopter's `--check` and `procmon-hook.js` all treat that conf as supported and green.

**Consequence.** Every bar of such an adopter on Windows prints `tether: REFUSED` and a NOTE that the search did not finish.
The feature was only never configured, and the permanent NOTE would hide a real refusal.
No verdict moves.

**Fix** (judged SOUND by a skeptic for both findings). In `cmd_residue`, when none of the keys is assigned, print one line saying that the owner cleanup is not configured and return 0, as mode `off` does.
Keep the refusal for a conf that assigns some keys or a bad value.

**Left-shift gate.** In `process-monitor census selftest`, one case with a conf that has no owner key (exit 0, one line) and one with a partial conf (exit 1).

### L2 — The residue call's arm covers one of its three cases (finding 24)

`tools/run-gates/run-gates.evidence.test.sh@46f0aa3f:1502`

**What is wrong.** The AC6 arm runs only the verb that hangs.
AC6 also names a verb that exits 1, which gives one NOTE, and an absent `tether.py`, which prints nothing.

**Consequence.** A change that prints a NOTE on every bar where the kit has no `tether.py`, or that swallows a refusal, is not caught.
The verdict is unaffected.

**Fix** (judged SOUND by a skeptic). Run the sliced block twice more, over a stub that exits 1 and with the stub removed, and assert one NOTE line and empty output.

**Left-shift gate.** The two cases belong in `run-gates evidence`.

### L3 — The help page's command lists nothing outside a session (finding 25)

`help/process-cleanup.md@46f0aa3f:74`

**What is wrong.** The page says to run `python tools/process-monitor/tether.py residue` to see what a bar would end.
Without `CLAUDE_CODE_SESSION_ID` and without `--cause run:<slug>` the verb returns before it reads any process.

**Consequence.** From an ordinary terminal the reader never sees a candidate, even when the next bar would end one.
The printed line does say why.

**Fix** (judged SOUND by a skeptic). State that the command must run inside the session that ran the bar, or pass `--cause run:<slug>` for an unattended run, and show the line it prints otherwise.

**Left-shift gate.** `help page commands` skips this command because it is marked `run: no`.
A rule that such a mark comes with the command's stated preconditions would cover the class.

review-shape kind=diff-review round=1 intensity=full at=synth raw=25 confirmed=23 refuted=0 merged=2 unverified=0 blocker=0 high=7 medium=12 low=4 agents=11 out-tokens=126482 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=7 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/run-gates/run-gates.sh@b62fa425:1392 | high | high | confirmed | Read run-gates.sh#remove_group_residue, added by this diff. From the second round each member gets `kill -9 "$p"`, then `/proc/$p/winpid` and `pgid` are read, then `timeout 10 taskkill //F //PID "$w"` starts. No handle is held and no creation time is compared. The group re-read comes before taskkill is spawned, so it does not cover the time taskkill takes to start and open the pid. A `taskkill` call that only printed an error took 4.5 s here. The base sent only an msys `kill -9`, so the forced end by a bare Windows pid is new. The path needs a member that is still listed after round one and then dies and has its pid reused inside that window. That is unlikely, but the outcome is a forced end of an unrelated process, which this unit must never do. The verb avoids it through WindowsPin. Fix: a pinned handle with the start compared cures it, and skipping the end where the kit is absent fails safe because the pid stays in RESIDUE_LEFT. The builder should read the member's /proc winpid and group again after the pin is held. Arm 9e1 slices this function out, so it has to change with it. | sound | - | class:invariant-held-on-one-admission-path |
| 2 | security | tools/process-monitor/tether.py@476def75:1053 | high | high | confirmed | Reproduced with my own short-lived scripts: a parent ran `bash child.sh &` and then `exec bash q.sh`. Both were alive. The child row read msys_ppid 487857, and that pid was live as winpid 254164. The parent start was 134425000561510204, later than the child start 134425000548267518. `owner.build_owner_edges` returned `set()` for the child. scope.py#build_edges drops an edge whose child is older than its parent, and cmd_residue takes `not edges[winpid]` as the whole proof of condition (a). So a process with a live parent becomes a candidate, against the ruling's first condition. The path is narrow: the victim must still match a record of this run and be past its limit, so the parent is normally a survivor of the same leg. Fix: testing msys_ppid against the msys table with no age test cures this, because the msys pid survives exec. A reused parent pid only makes it leave a process alone. | sound | - | new:missing-evidence-read-as-proof |
| 3 | security | tools/process-monitor/tether.py@476def75:945 | medium | medium | confirmed | read_msys_rows keeps only lines with four fields and checks only the `end` line, so its docstring's `Raises when the read is not whole` is false. build_edges skips a msys_ppid with no mapped row, and also skips a parent winpid that is not in the Windows table. cmd_residue reads the msys rows first and the Windows table second, so a parent that execs between the two reads leaves its child with no edge. Missing evidence therefore reads as no parent. The partial-row half is weaker than claimed: over 12 s of fork and exec churn the same shell loop gave 258 partial rows, and none was still listed afterwards, so they were exiting processes and not live parents. The gap between the two reads stands by the code. The effect is contained, since the group, window, owner and limit conditions must still hold. Fix: keeping every listed msys pid and treating a candidate whose msys_ppid names one as having a parent covers partial rows, the gap between the reads, and the exec case of id 2. | sound | - | new:missing-evidence-read-as-proof (PINNED 2026-12-23) |
| 4 | security | tools/run-gates/run-gates.sh@b62fa425:1392 | medium | medium | confirmed | Re-run with a pid that cannot exist and no force flag. `taskkill //PID 99999999` answers `not found` by default. With MSYS_NO_PATHCONV=1, or with MSYS2_ARG_CONV_EXCL='*', it answers `Invalid argument/option - '//PID'`. The runner's call discards output and exit code, and a search of tools/run-gates finds no place in run-gates.sh that clears either variable. In such a session the new Windows end never works, while RESIDUE_ENDED still counts the attempt. It is contained: RESIDUE_LEFT and the health line still name the surviving pid, and the behaviour falls back to the base's. Fix: I ran the proposed form, both variables set with `timeout 10 taskkill /?`, and it printed taskkill's usage, so single slashes pass through. This is the only double-slash call in run-gates.sh, and arm 9e1 stubs `kill` and not taskkill, so nothing there depends on the old spelling. | sound | - | new:msys-conversion-inherited-by-a-native-call |
| 5 | correctness | tools/process-monitor/tether.py@476def75:945 | medium | - | refuted | duplicate of id=3. It cites the same line, the same dropped rows, the same exec between the msys read and the Windows table read, and the same consequence at `not edges[winpid]`. The fix differs but holds: the concept test C1 records parent 1 for an orphan, so requiring msys_ppid == 1 proves the condition positively, and any other value only leaves the process alone. Of its two options for partial rows, counting is the usable one. Exiting processes gave 258 partial rows in 12 s of churn, so refusing on any would often switch the verb off on a busy machine. | sound | - | - (PINNED 2026-12-23) |
| 6 | correctness | tools/run-gates/pass-legs.sh@43791e1d:603 | medium | medium | confirmed | Read at 46f0aa3f: `_pl_end` runs `trap "" INT TERM HUP; kill -TERM "$PL_RUNNER"; wait "$PL_RUNNER"; exit`. The wait has no bound, and once the handler runs, the PL_START watch loop is no longer executing. The runner's TERM trap (tools/run-gates/run-gates.sh@b62fa425:2841) is held while bash waits on a foreground child, so a wedge before the first leg holds the wrapper, which now ignores further signals. At the base the runner was a plain foreground child and the wrapper had no such trap, so the diff introduced this. The same file's remove_unstarted_run is bounded, which shows the omission. The effect is contained: a hang on interrupt, and under `--at` the outer script's 10 s bound returns, although it leaves the wedge. I judged this from the source and did not re-run the finder's stub. Fix: a TERM, bounded wait, then KILL of descendants and runner in one shared function cures both paths. Killing the descendants before the runner's grace, as remove_unstarted_run does, also lets the runner's own trap run. | sound | - | new:unbounded-wait-in-a-signal-trap |
| 7 | correctness | tools/process-monitor/tether.py@476def75:960 | medium | medium | confirmed | read_script returns None on `not os.path.isfile(path)`, and cmd_residue appends to `found` only when a script came back, so such a process gets no output line and is not counted. tools/run-gates/pass-legs.sh@43791e1d:349 removes `<common>/gate-pass.<pid>` with `git worktree remove --force` on exit, so a script path of an `--at` leg is gone afterwards. write_copy_records brings the run directory with its .start files back, but no process can be matched to them. The header's and spec's `does not reach` lists omit the case. The tracked design is that an unproved leftover is left and named, and this one is not named. No wrong process is ended, so the effect is a silent miss. Fix: it names only the gate-pass prefix. A removed worktree's metadata is gone too, so `a worktree of this repository that is gone` cannot be recognised in general, and gate-pm (tools/run-gates/post-merge.sh@a492356e:1063) and gate-attr (tools/run-gates/run-gates.sh@b62fa425:5929) copies stay silent. | instance | - | new:skipped-subject-gets-no-line |
| 8 | correctness | tools/process-monitor/tether.py@476def75:1038 | low | low | confirmed | read_owner_conf raises TetherRefused `PROCMON_OWNER_MODE is not declared, and it has no default` when the key is absent. main prints it as REFUSED and returns 1, and run-gates.sh then prints the NOTE `did not finish (exit 1), so one may stand` at every bar on Windows. adopt-process-monitor.sh check_owner_conf and tools/process-monitor/procmon-hook.js@93f7fe99:275 both treat a conf with no PROCMON_OWNER_ key as undeclared, with one line and no failure, and the README says the same. The new call at the bar's start made the disagreement reachable. The verdict does not move and nothing is ended, so it is misleading noise. Fix: returning 0 with one line only when no PROCMON_OWNER_* key is assigned matches the two sibling readers and keeps the refusal for a malformed conf. | sound | - | class:two-answers-to-one-question |
| 9 | seams | tools/process-monitor/selftest.py@54388c0f:2757 | high | high | confirmed | I grepped selftest.py for residue, read_script and cmd_residue. The only tests are the pure derive_residue_fault and check_own_record cases, read_start_records, and one live test in mode reap with a foreign-session record and then an own record. None has a plant with a live parent, a script in another repository, a `-c`/`-m`/`-e` command line, `report` mode or PROCMON_KEEP. The guards in cmd_residue (`not edges[...]`, `script[0] == common`, the keep and report branches) and in read_script could be removed with no new assertion that looks for it. Spec section 7 says this arm covers AC5, `each condition of the verb`, staged by taking out one condition at a time, and AC5 names mode report, live parent and other repository. Neither deviation record of unit 1 mentions the gap. The guards are correct as shipped, so nothing wrong is ended today, but the claim of coverage on a process-ending path will mislead the next change. Fix: the four cases leave the PROCMON_KEEP guard, which the finding itself names, and the caller's-own-chain guard untested. | instance | observed-by-claim-no-arm-discharges | class:observed-by-claim-no-arm-discharges |
| 10 | seams | tools/process-monitor/tether.py@476def75:960 | medium | - | refuted | duplicate of id=7: same line, same isfile test and same deleted `--at` copy. Its facts hold: the records come back, the script path does not exist, no line is printed, and tools/run-gates/post-merge.sh@a492356e:1063 makes `<common>/gate-pm.<pid>` and removes it on exit. Its fix is the better of the two, since deriving the repository from the prefix lets the proofs run, but it leaves out the runner's own `<common>/gate-attr.<pid>` worktree (tools/run-gates/run-gates.sh@b62fa425:5929) and the self-test runner's baseline worktree. | instance | - | - |
| 11 | seams | tools/run-gates/pass-legs.sh@43791e1d:603 | medium | medium | confirmed | Read tools/run-gates/pass-legs.sh@43791e1d:603-620. The trap body ignores INT, TERM and HUP, sends one TERM to PL_RUNNER, then runs an unbounded `wait`. tools/run-gates/run-gates.sh@b62fa425:2839-2842 traps TERM and its own comment (2640 on) says a signal behind a foreground command is held until that command ends, so a runner on a wedged foreground child does not act on it. The start-limit loop is what the trap interrupted, so it no longer bounds anything. At base (line 561) the runner was a foreground child with no wrapper trap outside --at, so the hang is new. Spec section 6 says the wrapper 'waits for it', but nowhere accepts an unbounded wait, and help/pass-legs.md promises the interrupt ends the runner. Under --at, remove_copy_check stops waiting after 10 s and sends no KILL, so the inner pair can outlive the copy. Effect is contained: a stuck wrapper on an interrupt during a wedge. Fix: listing the tree first, as remove_unstarted_run does, then the same bounded steps, cures every signal path through the one shared trap string. | sound | - | new:unbounded-wait-in-a-signal-trap |
| 12 | seams | tools/run-gates/run-gates.test.sh@5e934268:5493 | medium | medium | confirmed | Spec AC8 has three clauses: ends at once, writes a start record and runs past the limit, and TERM to the wrapper gives 143 with the runner gone. The spec's New arm line says run-gates.test.sh covers AC8. Arm 14h4 (lines 5477-5500) stages only the exit-5 stub and the all-skipped run. I grepped 143 over the kit's suites: the only pass-legs hit is line 5434 through run_pl_killed, which always passes --at, where the outer script signals the whole child group. The other hits are for run-gates.sh and run-selftests. So neither the `break 2` on a .start file nor the new traps has an arm. The code itself works today, so this is a missing check. Fix: the two arms match the two unstaged clauses, and the 3 s limit is already in place in that arm. | sound | observed-by-claim-no-arm-discharges | class:observed-by-claim-no-arm-discharges (PINNED 2026-12-23) |
| 13 | seams | tools/run-gates/run-gates.sh@b62fa425:3387 | low | low | confirmed | cmd_residue calls read_owner_conf before its `off` test, and read_owner_conf raises TetherRefused for the first undeclared key; main prints REFUSED and returns 1. run-gates.sh prints the 'did not finish (exit 1), so one may stand' NOTE for anything but exit 0. The process-monitor README and tools/process-monitor/adopt-process-monitor.sh@9ebe0b16:386 treat a conf with no PROCMON_OWNER_ key as supported, with one note and a green check. The spec makes a conf the verb 'cannot read' a refusal, but does not address the supported older conf. No verdict moves, so it is a misleading message only. Fix: mapping 'none assigned' to not-configured with exit 0 matches the adopter's own rule and keeps the refusal for partial or bad confs. | sound | - | class:two-answers-to-one-question |
| 14 | verification | tools/process-monitor/tether.py@476def75:1053 | high | high | confirmed | Read the three residue tests in tools/process-monitor/selftest.py@54388c0f:2757-2844. The first two call derive_residue_fault, check_own_record and read_start_records only, which hold conditions (c) and (d). The live one has a single parentless wedge.sh in the scratch repository, under a reap conf. My grep finds no residue case for report, off, keep, a live parent or a foreign script. Removing `not edges[...]` or the keep, report or off test leaves the expected output unchanged; removing the common-dir test is seen only if the host happens to have another parentless candidate, whose end the test does not isolate. The spec promises 'each condition of the verb ... staged by taking out one condition at a time', and a test is named needs_every_condition. These guards alone keep the kill off live and foreign processes, so the gap would mislead a later edit. The current guards read correct, so not a blocker. The fix omits a case for the own-chain guard the claim itself names: a chain member whose own parent has exited passes the no-parent test, so only that guard protects it. | instance | - | class:observed-by-claim-no-arm-discharges |
| 15 | verification | tools/run-gates/run-gates.test.sh@5e934268:5497 | high | high | confirmed | Line 5483 writes the fixture's pass_legs.py with PASS_START_LIMIT_SECONDS = 3. Line 5496 restores only run-gates.sh, and pass_legs.py is next copied in arm 14i, after the assertion at 5500. So the real runner over a skipped leg is watched with a 3 s limit, writes no .start file, and is ended as NOT-STARTED with exit 1 if it is alive at 3 s. The assertion wants '0 not-run 0'. The suite's comment near line 2303 measures the runner's fixed startup at 19 s on node a, and this build's research note records about 42 s from start to first leg. The arm would red against correct code there, and race on a fast host. That the suite is held and owed does not cover an arm that is wrong as written. Fix: restoring the module before line 5497 lands it in the first of the two commits, so it stays outside the HEAD~1 diff, and the stub cases keep the 3 s limit. | sound | - | gate:run-gates canary (PINNED 2026-12-23) |
| 16 | verification | tools/run-gates/pass_legs.py@f4098bfd:91 | high | high | confirmed | I recomputed the delay from run id to earliest leg start for every recorded pass-* run. 280489 took 121 s, 400811 took 145 s and 402894 took 162 s; others took 118, 116 and 103 s. All three slow runs went on to run their legs. pass-legs.sh ends the runner and exits 1 once PASS_START_LIMIT_SECONDS=120 passes with no *.start file, so this diff would have failed those healthy runs. This worktree's own record already reads NOT-STARTED, wall_s 120, for head 46f0aa3f93. The build's concept-test record justified the limit from one 42 s start. The two minutes is the owner's ruling, but the false red is real. On the fix: raising the limit cures it, but the offered alternative does not. The run directory of 400811 was created about 120 s after its start, and the headers of 400811 and 402894 were written at 138 s and 149 s. A clock reset by those writes would come at or after the kill. | unsound | - | new:limit-set-from-one-sample (PINNED 2026-12-23) |
| 17 | verification | tools/run-gates/pass-legs.sh@43791e1d:603 | medium | medium | confirmed | Arm 14h4 has only three runners: a stub that never writes a start record, a stub that exits 5, and the real runner with its leg skipped. None writes a start record and runs past the limit, and none signals the wrapper. Spec AC8 states both cases. The older run_pl_killed arm passes --at, and remove_copy_check sends `kill -TERM -- -$PL_CHILD` to the whole group, so the runner gets TERM without the new trap. Deleting the trap or breaking the *.start glob would therefore pass these arms. The current code reads correctly, so this is a missing check. On the fix: the first case goes red if the glob breaks. In the second, the surviving stub pid goes red if the trap is cut, even though the exit code would be 143 either way. INT and HUP share the same trap body. | sound | - | class:observed-by-claim-no-arm-discharges |
| 18 | verification | tools/run-gates/pass_shell.py@b5abec79:134 | medium | medium | confirmed | In the diff of run-gates.test.sh, every kept finding opens with the touched path (fx/grow.sh, fx/s.test.sh, fx/s.sh). The only others are a gone file's row and an unparsable ledger line, which contain no touched path. No arm has a touched path later in the line or inside a longer path. The spec's New arm line reads 'covers AC1 AC2 AC4', so AC3 has no committed arm. A return to startswith, or a plain substring test, would stay green. The regex itself reads correctly, so this is a missing check. On the fix: the two stub lines separate both regressions, provided the stub prints the scanner's findings header and exits 1. | sound | - | class:observed-by-claim-no-arm-discharges |
| 19 | verification | tools/run-gates/run-gates.sh@b62fa425:5249 | low | medium | confirmed | The aLR1-AC1 awk slice names only print_process_rows, scan_descendants, remove_descendants and scan_group. A grep over tools/*.sh finds check_residue_gone only in run-gates.sh, at its definition and three callers, so no suite slices it. Spec AC1 names it with the other two and says 'Red when: one of them still calls ps'. Restoring `ps -ef` in it would bring back an unbounded listing on the retry path with that arm green. The current code is correct, so this is a missing check. On the fix: calling the function beside the hanging ps, with a live pid in the attempt's .pid file, reaches the changed line. | sound | - | class:observed-by-claim-no-arm-discharges |
| 20 | intent | tools/process-monitor/tether.py@476def75:1053 | high | high | confirmed | I reproduced it read-only with `bash -c 'sleep 4.5 & sleep 1; exec sleep 4'` and then tether.read_msys_rows plus owner.build_owner_edges. The child, msys pid 494727, had msys_ppid 494723, which was live in the same rows, yet its edge set was empty. scope.build_edges drops an edge whose child is older than its parent, and an exec gives the msys parent a later Windows start. cmd_residue takes `not edges[winpid]` as proof of no parent, so such a process passes condition (a). My probe's child was sleep.exe, which the image filter excludes, but the edge logic does not depend on the image. Ending it still needs the other three conditions, so the path is narrow, but the ruling requires all four proofs. On the fix: requiring msys_ppid to be 1 or absent from the msys rows closes the exec case, and a recycled id errs toward leaving the process alone. A true orphan with parent 1 is still a candidate. | sound | - | new:missing-evidence-read-as-proof |
| 21 | intent | tools/process-monitor/tether.py@476def75:945 | high | medium | confirmed | I fed synthetic rows to the real read_msys_rows and owner.build_owner_edges, with the shell call stubbed. With a whole parent row the child has the parent edge {100}. With the parent row missing its winpid the read is accepted, because only the `end` line is checked, the row is dropped, and the child's parent set is empty. The same happens with whole rows when the parent's Windows pid changes between the two reads, as an exec does: scope.build_edges skips it. build_owner_edges returns only element [0], so the unmapped count is discarded and cmd_residue takes the child as a parentless candidate. Condition (a) then passes on missing proof. The effect is contained: the group and start window, the every-record owner rule and the passed limit must still hold, so the process ended is still this run's own and overdue. The path is a narrow race. The fix is sound: the msys pid is always printed first in a row, so a live-pid set catches partial rows and exec'd parents alike, and a real orphan (ppid 1, or a parent gone from /proc) stays a candidate. | sound | - | new:missing-evidence-read-as-proof |
| 22 | intent | tools/process-monitor/selftest.py@54388c0f:2757 | medium | medium | confirmed | A grep of selftest.py shows three residue tests: derive_residue_fault with check_own_record, read_start_records, and one live plant run twice, with a foreign record and then its own. None plants a live parent, a script of another repository, mode report or off, or a kept image. Those conditions live only in cmd_residue, outside derive_residue_fault, so deleting the edges test, the common-dir test or the mode branches fails no assertion written for them. Spec AC5 names the live-parent, other-repository and report cases, and section 7 declares this arm as covering AC5, 'each condition of the verb'. 'Held suites are owed' covers arms not run, not arms not written. The product code has these guards today, so the harm is lost regression cover. The fix drives cmd_residue through its real branches with the reads and the end stubbed, which covers each missing condition. | sound | - | class:observed-by-claim-no-arm-discharges |
| 23 | intent | tools/run-gates/run-gates.test.sh@5e934268:5478 | medium | medium | confirmed | Arm 14h4 holds five assertions: the finding line, the exit code and verdict, runner and child gone, a stub that exits 5, and the real runner with its one leg skipped. No stub writes a start record and outlives the 3 s limit, no TERM goes to a plain wrapper run, and no bystander sleeper is planted, though AC7 and AC8 state all three. The nearest existing arm, CH37 AC4 at line 5434, sends TERM to an `--at` run. That goes through run_copy_check and its own older traps, so it does not show the new INT/TERM/HUP traps around the background runner working. The other pass-leg fixture runs are short and use the 120 s limit, so a `*.start` watch that never matches would pass them too. The three proposed checks close exactly these gaps. | sound | - | class:observed-by-claim-no-arm-discharges (PINNED 2026-12-23) |
| 24 | intent | tools/run-gates/run-gates.evidence.test.sh@721b906a:1502 | low | low | confirmed | The AC6 arm in run-gates.evidence.test.sh writes one stub tether.py that sleeps with a child holding its output, runs the sliced block once, and makes one assertion. AC6 also names a stub that exits 1 (one NOTE) and an absent tether.py (nothing printed). No other run-gates test drives the residue block: the other tether.py stub, near line 3728, is for the watcher call. The block's `-f` test and its `exit 0` test read correctly today, and neither moves the verdict, so this is only missing cover of an output line. The fix reuses the slice for both cases and asserts the stated output. | sound | - | class:observed-by-claim-no-arm-discharges |
| 25 | intent | help/process-cleanup.md:74 | low | low | confirmed | help/process-cleanup.md says that to see what a bar would end, set the mode to `report` and run `python tools/process-monitor/tether.py residue`, with no `--cause` and no word about the session. cmd_residue takes the session from CLAUDE_CODE_SESSION_ID. When that is unset and the cause does not start with `run:`, it prints 'no session and no run cause, so no process can be proved this run's' and returns 0 before reading any process. So the documented command lists no candidate from an ordinary terminal. The printed line does say why, so this is a documentation gap with no effect on behaviour. Stating the session or `--cause run:<slug>` requirement cures it. | sound | - | class:route-names-an-output-its-actor-never-emits |
