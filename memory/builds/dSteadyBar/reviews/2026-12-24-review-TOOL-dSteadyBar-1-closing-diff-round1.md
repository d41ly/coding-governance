**Serves:** diff-review TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11
**Caused-by:** TOOL-dSteadyBar-1

# Closing diff review, round 1: dSteadyBar, eleven units

Tier-2 · 2026-12-24 · on `branch/bar-lander-highs-4a37de` · 5 finder lenses (`gov-reviewer`), 4 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). Units 1 to 9 repair nine held self-test suites that grade the merge bar, the push lander and the pre-push hook. Unit 10 bounds the census's `ps -ef` read and stops the `govkit.py shipped` child writing bytecode. Unit 11 adds arms for the shipped `lexicon.py --merge-losses` check. Each line ref below is `<path>@<blob sha8>:<line>`, the blob being the file's at the reviewed sha `1f557695`.

**Reviewed range:** `e0f261ed0881e844cc78e86d48ed93c4bbf94519...1f557695cdf00481735168959652b861f54451c1`. **ROUND 1.**

## Verdict: CLEAN WITH FIXES

No item is a blocker or a high.
Two of the five MEDIUM items are behaviour defects in shipped code: the profiler reads a job's process list after its scan (M1), and a hung `ps` outlives the census sampler that was bounding it (M2).
The other three MEDIUM items are checks that cannot fail on new code whose behaviour is correct today (M3, M4, M5).
The two LOW items are an unarmed diagnostic line and a false sentence in the build README.
No whole suite and no merge bar has run on this branch, so this verdict rests on source reading and scratch probes.

## Review shape

Intensity **full** · raw **7** · confirmed **7** · refuted **0** · merged **0** · unverified **0** (0 uncertain) · precision **1.00**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| correctness | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |

No two confirmed findings describe one defect, so the 7 findings form **7 items**. Findings 2 and 4 both concern the kill of a hung `ps` and stay apart: 2 is a kill that never happens once its caller is stopped, 4 is a suite that never checks the kill at all.

Adjudicated, by item: **0 BLOCKER · 0 HIGH · 5 MEDIUM · 2 LOW** (7 items).
Adjudicated, by raw confirmed finding: **0 BLOCKER · 0 HIGH · 5 MEDIUM · 2 LOW** (7 findings).

Every finding keeps its binding grade.
No refuted finding and no same-address pair was shown, so no twin flag is raised.

## Run integrity

- Lenses **5/5** returned, **0 DIED**. Skeptic batches **4/4** returned, **0 DIED**.
- **0** contradictory verdicts demoted to unverified, **0** orphaned duplicate refutations demoted to unverified, **0** duplicate refutations counted as merged confirmations, **0** spurious verdicts discarded, **0** duplicates.
- Fixes on confirmed findings: **5** judged sound, **0** judged UNSOUND, **2** judged INSTANCE-ONLY (curing the cited instance and leaving its class standing), **0** none proposed, **0** NOT JUDGED.
- Severity on confirmed findings: **0** UNGRADED by the skeptic, **0** RE-GRADED by the skeptic.
- Unverified findings: **0** answered UNCERTAIN by a skeptic, **0** with no usable verdict.
- Lens notes were supplied for verification, correctness and seams.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: 12 spec documents supplied as `specs`, beside the range's commit messages.
- Checklist: 101 items, acquired by the harness from `--for-diff e0f261ed0881e844cc78e86d48ed93c4bbf94519..1f557695cdf00481735168959652b861f54451c1`, each assigned to exactly one of 5 lenses: security 21, correctness 20, seams 20, verification 20, intent 20.
- By design: the caller's byDesign, and 2 invariants from the checklist's by-design block.
- Refuted findings shown: 0. Same-address pairs shown: 0.
- Dispositions: unclassed refuse. 101 class slugs handed, and 258 leg names read from `tools/gate-legs.json`.

Every lens and skeptic batch returned, so the run is complete and the security lens's zero is a finished lens's zero.

## Items

### M1 — MEDIUM — the profiler reads a leg's process list after the scan it is joined with (id 1)

**Where:** `tools/run-gates/measure_legs.py@b38b32e9:1458`.

**What is wrong:** Unit 4 excludes a leg's own processes from the foreign-work count by joining the process scan with the list held by the leg's Windows job.
`scan_census_tick` (line 1211) takes the scan on a worker thread, then runs a spawn-cost sample and the turnstile read.
Only after the worker finishes does `derive_tick_readings` call `read_job_pids`.
A leg that ended in between is still in the overlap set and its job handle is still open, so the query succeeds with an empty list.
No error is raised and no `JOB LIST UNREAD` line prints.
Any of that leg's processes whose parent has gone are then counted as foreign gate work.
A process of a still-running leg that exits between the scan and the read is lost the same way.

**Evidence:** The skeptic drove the real `derive_tick_readings` with an ended leg and a parentless `run-gates.sh` row. The list as of the scan gave `foreign` 0, and the empty list gave 1.

**Consequence:** One such tick marks this leg, any leg beside it and the next serial legs as contended, and the ceiling reader sets those readings aside. If the ended bar held the turnstile slot, its pid is also recorded as a foreign holder. The base counted these orphans as foreign on every tick, so this is an incomplete fix and not a new wrong number. The AC15 arm cannot see it, because it inspects only ticks whose ticket already resolved to the leg.

**Grade:** medium, the binding grade.

**Fix (judged SOUND by the skeptic):** Have the worker call `read_job_pids` for the admitted legs just before and just after `scan_processes`. Store the union as `tick['members']`, and have `derive_tick_readings` use that. The skeptic adds that an `OSError` must be caught per leg there, because `run_census_worker` turns any raise into a refused tick. As a second source, join ids already in `lg['procs']` whose recorded `start` matches the row's age. Add an arm with a leg whose `end_m` falls between `m0` and the derive call, an orphan row in the scan and an empty live job list. It must read `foreign` 0, and it is red on the current code.

**Left-shift gate:** That arm in the `measure-legs selftest` leg. No existing class names the pattern, so it takes a new checklist entry: a snapshot joined with a second reading taken at a later moment, where the later reading has silently lost its subject. **Disposition:** `new:snapshot-joined-with-a-later-read`.

### M2 — MEDIUM — a hung census `ps` is never killed once the shell waiting on it is stopped (id 2)

**Where:** `tools/run-gates/run-gates.sh@88661b97:4994`, with the only kill at line 4996.

**What is wrong:** `measure_foreign` now bounds `ps -ef` with `read -t 10` in the calling shell, and that same shell runs the `kill -9` on a breach.
`remove_census_watcher` (line 5061) sends TERM to the detached sampler when the bar ends or is interrupted, and the sampler sets no trap.
If the sampler is inside the read, it dies before the kill, and the `ps` and the shell waiting on it are orphaned with no bound.
At the base the bound was a separate `timeout -k 1s 10` process, which outlived the sampler and killed the `ps`.

**Evidence:** The skeptic repeated the finder's probe with the bound cut to 2 s, a hanging `ps` stub and a TERM after 1 s. About 5 s later the base's `ps` was gone and this diff's `ps` was still alive (PINNED 2026-12-24).

**Consequence:** This is a regression on hosts where `timeout` works. On a host whose `ps -ef` hangs, each bar that ends during a periodic sample can leave another `ps` and shell running. On Windows the leftover `ps` holds `$WORK/census.ps` open while `cleanup` removes `$WORK`. No verdict changes. It needs a hung `ps` at the moment the bar exits, so it is contained.

**Grade:** medium, the binding grade.

**Fix (judged INSTANCE-ONLY by the skeptic; this is the skeptic's class-level fix):** Put the bound in the process that starts `ps`, not in its reader. Inside the process substitution, start `ps -ef > "$snap"`, wait for its exit code with a builtin timed read, and on a breach `kill -9` the `ps` there. The bound then holds for the detached sampler and for the runner's own first sample, however that caller dies. Keep the caller's `read -t` as the guard on its own wait. Add evidence arms that start `measure_foreign` with the hanging stub, stop the calling shell inside the bound, once with TERM and once with KILL, and assert the logged `ps` pid is gone once the bound has passed.

The finder's proposal cures the cited instance alone. Its first option is a TERM trap in the sampler subshell, which misses the first sample taken in the runner's own shell and any reader stopped by KILL. Its alternative, the bound inside the process substitution, is the fix above, but it armed only the TERM case.

**Left-shift gate:** The two caller-stopped arms in the `run-gates evidence` leg. The class takes a new checklist entry: a bound enforced by the waiter dies with the waiter, so list every way the waiter can be stopped and check the bounded process afterwards. **Disposition:** `new:bound-dies-with-its-waiter`.

### M3 — MEDIUM — no arm fails if the census ignores the exit code of `ps` (id 3)

**Where:** `tools/run-gates/run-gates.evidence.test.sh@0a2bdccd:1283`, the AC3 stubs. The `ps-fail` stub itself is the line above, 1282.

**What is wrong:** Unit 10 rewrote the exit check as a relay: `wait "$!"`, print `$?`, `read rc`, then `[ "$rc" != 0 ]` at `tools/run-gates/run-gates.sh@88661b97:4995`.
The `ps-fail` stub is only `exit 1`, so the snapshot is empty and awk prints `unknown` by itself.
Weakening the test to `[ -z "$rc" ]` therefore leaves all five AC3 cases green, and no other arm covers it.
This was judged from source; no mutant was staged.
The unit's own acceptance ledger and deviation 16 saw that this stub cannot show the red, and used a stub that prints rows and then exits 1 in the scratch probe. That stub never reached the suite.

**Consequence:** The shipped function is correct today. If the check regresses, a `ps` that prints some rows and then fails records a number, often 0, from a truncated census, and the legs' `foreign` field reads as trusted.

**Grade:** medium, the binding grade.

**Fix (judged SOUND by the skeptic):** Add a `failrows` case to the AC3 loop. Its stub runs the real `ps -ef`, so this runner is listed, and then exits 1. Expect every leg's `foreign` field to read `unknown`, and raise `FLOOR_ASSERTIONS` by one. Stage it red with the runner's test changed to `[ -z "$rc" ]`.

**Left-shift gate:** The `failrows` case in the `run-gates evidence` leg. For the class, a ledger line that says a suite's own fixture could not show the red should name the suite case that now does. **Disposition:** `class:fixture-passes-by-finding-nothing`.

### M4 — MEDIUM — the suite never checks that a breached `ps` was killed (id 4)

**Where:** `tools/run-gates/run-gates.evidence.test.sh@0a2bdccd:1309`. The unchecked kill is `tools/run-gates/run-gates.sh@88661b97:4996`.

**What is wrong:** Scope item S2 of the TOOL-dSteadyBar-10 spec says a breached `ps` is killed and names AC1 and AC3 as its observers.
The `sleep` and `sleep-notimeout` cases assert only the `unknown` fields, the verdict line and a run under 120 s, then kill the stub's `sleep` children themselves (PINNED 2026-12-24).
`ps-sleep.pids` holds the `sleep` pid and never the stub's own.
Deleting the kill line, or dropping `$pid` from it, leaves the suite green, because `read -t` still returns at 10 s (PINNED 2026-12-24).
Only the spec's scratch probe printed `ps gone`, and the spec's `New arm:` line covers AC1 and AC5 alone.
This was judged from source; no mutant was staged.

**Consequence:** The kill is correct today where its caller survives (M2 covers where it does not). A regression would leak one hung `ps` and one waiting shell per sample, with no wrong census.

**Grade:** medium, the binding grade.

**Fix (judged SOUND by the skeptic):** Have the `ps-sleep` stub log its own `$$` to a second file. In the two sleep cases, after the run and before the cleanup kill, assert with `kill -0` that every logged stub pid is gone and that at least one pid was logged. Raise `FLOOR_ASSERTIONS`. Stage it red with the kill line removed. If M2's fix lands first the kill moves, so stage the red on the kill in its new place.

**Left-shift gate:** Those assertions in the `run-gates evidence` leg. For the class, every criterion a scope item names as its observer should be in the spec's `New arm:` line or be stated there as observed by hand. **Disposition:** `class:observed-by-claim-no-arm-discharges`.

### M5 — MEDIUM — the promise that the runner writes no bytecode has no check that can fail (id 5)

**Where:** `tools/run-gates/run-gates.sh@88661b97:3523`, and the `-B` spawns at lines 2572, 2575 and 3366 of the same file.

**What is wrong:** The `govkit.py shipped` child now takes `PYTHONDONTWRITEBYTECODE` in its environment.
Canary section 13 is the only place that runs `GATE_SELFTESTS=changed`, and its `govkit` stub imports no sibling and starts no child, so it writes no bytecode with or without the variable.
The `-B` on the three process-monitor spawns is unarmed too, because no canary fixture carries a process-monitor kit.
Section 7 of the TOOL-dSteadyBar-10 spec says no arm covers AC7.

**Consequence:** The shipped code is correct today. Removing the `env=`, or going back to the `-B` the owner rejected, leaves every suite green. `GATE_SELFTESTS=changed` would then exit 3 (TREE MOVED) in a repository that does not ignore `__pycache__/`, which the kit README promises adopters cannot happen. This repository ignores `__pycache__/`, so its own bar would never show it.

**Grade:** medium, the binding grade.

**Fix (judged INSTANCE-ONLY by the skeptic; this is the skeptic's class-level fix):** Add two canary arms, both run with `env -u PYTHONDONTWRITEBYTECODE -u PYTHONPYCACHEPREFIX`.

1. The govkit arm: a fixture with no ignore file, and a `govkit.py` stub that imports `sib.py` and spawns a `kid.py` that imports `far.py`, run with `GATE_SELFTESTS=changed`. Assert exit 0 and no untracked `.pyc`. Stage it red once with the `env=` removed and once with `-B` alone.
2. The process-monitor arm: a fixture with no ignore file that carries a `.process-monitor.conf` and a process-monitor kit whose `scope.py` and `reap.py` stubs each import a sibling module. `scope.py` prints `IN SCOPE`, so `PROCMON_OK` becomes 1, and one leg is driven through `run_leg_reap`. Assert that both stubs ran and that no untracked `.pyc` is left. Stage it red by removing `-B` from each spawn in turn, the bounded and the unbounded reap call both. Where the host has no `ps -W`, print a named skip and not a pass.

The finder's proposal is the first arm without the `PYTHONPYCACHEPREFIX` unset, and it cures the cited instance alone.

**Left-shift gate:** Both arms in the `run-gates canary` leg. **Disposition:** `class:rule-stated-with-no-check-that-fails`.

### L1 — LOW — the `JOB LIST UNREAD` path has no arm (id 6)

**Where:** `tools/run-gates/measure_legs.py@b38b32e9:1462`.

**What is wrong:** When a leg's job list cannot be read, `derive_tick_readings` catches the `OSError`, latches it per leg and prints one `JOB LIST UNREAD` line.
`test_leg_trees` checks that `read_job_pids` raises and that `scan_leg_trees` accepts a leg with no list, but nothing drives the handler, the latch or the print between them.
`help/measure-legs.md` and the kit README both document the line.

**Consequence:** The handler reads as correct. If it were narrowed, silenced or printed on every tick, the selftest would stay green. The operator would then see orphaned processes counted as foreign with no reason given, or lose a profile run to an uncaught error.

**Grade:** low, the binding grade.

**Fix (judged SOUND by the skeptic):** Add an arm that calls `derive_tick_readings` twice over planted rows for one overlapping leg, with `ctx["api"]` a stub whose `QueryInformationJobObject` fails with `ERROR_INVALID_PARAMETER`. Assert that stdout holds exactly one `JOB LIST UNREAD  <leg>` line and that the leg's tree is the walk alone. Stage it red by removing the print or the `job_list_unread` latch. M1's fix moves the list read to the worker, so build this arm on the path as M1 leaves it.

**Left-shift gate:** That arm in the `measure-legs selftest` leg. For the class, extend `harness arms (fail branches armed or pinned)` to diagnostic lines a kit's help page documents. **Disposition:** `class:refusal-branch-with-no-arm`.

### L2 — LOW — the build README says no case of the merge-loss ask was armed, and one was (id 7)

**Where:** `memory/builds/dSteadyBar/README.md@870f9bce:19`.

**What is wrong:** The README says the self-test of `lexicon.py --merge-losses` "arms none of the ask's cases".
At the base, `tools/lexicon/selftest.py` already asserted that the merge keeping both sides exits 0 with `losses=0`. It also asserted that the losing merge exits 1 naming `a.sh: fb` and `parent 2`.
Section 4 of the TOOL-dSteadyBar-11 spec marks the ask's three cases "in part", "yes" and "no", which contradicts the README.

**Consequence:** Prose only. A later reader would believe the shipped check had no coverage before this build.

**Grade:** low, the binding grade.

**Fix (judged SOUND by the skeptic):** Reword README lines 17 to 19 to match the spec's section 4. The self-test did not read the merge's hash in the loss line, and it had no arm for a definition deliberately removed after the merge. The both-sides-kept case was already armed.

**Left-shift gate:** No leg can grade the truth of this sentence. The checklist question is whether a build README's problem statement still agrees with its units' specs once they are written. **Disposition:** `class:two-answers-to-one-question`.

## Fold order

Fold M2 before M4, and M1 before L1, because each first fix moves the code the second one's arm must turn red. M3's case holds on either side of M2, but its staged break belongs on the exit test as M2 leaves it.

review-shape kind=diff-review round=1 intensity=full at=synth raw=7 confirmed=7 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=5 low=2 agents=10 out-tokens=144305 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=3 prior=- count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | correctness | tools/run-gates/measure_legs.py@b38b32e9:1458 | medium | medium | confirmed | Read at 1f557695cd: scan_census_tick takes rows on the worker, then runs the spawn sample and the turnstile read. derive_tick_readings calls read_job_pids only after the main loop sees the worker finished. The overlap filter keeps legs with end_m >= m0, and the job handle is still open for an ended leg, so an empty list comes back with no OSError and no JOB LIST UNREAD line. I drove the real derive_tick_readings with an ended leg and a parentless run-gates.sh row: a list as of the scan gave foreign 0 [], and the empty list gave foreign 1 [(9000102, 'run-gates.sh')]. Scope: the base also counted this orphan as foreign, on every tick, so the wrong number on this tick is not new. The mistimed read is new code, though, and it breaks the exclusion that unit 4's S2 and the new docstring promise, so I judge it an in-scope incomplete fix. The effect is contained: a few legs are marked contended and their readings set aside. Fix: a union of lists read just before and after the scan covers both the ended leg and a process that exits between scan and read. The handles stay open for the worker. An OSError must still be caught per leg there, because run_census_worker turns any raise into a refused tick. | sound | - | new:snapshot-joined-with-a-later-read |
| 2 | seams | tools/run-gates/run-gates.sh@88661b97:4994 | medium | medium | confirmed | Re-run independently: I cut measure_foreign from both commits, cut the bound to 2 s, put a hanging ps stub on PATH and sent TERM to the background subshell after 1 s. About 5 s later the base's ps was gone and the 1f557695cd ps was still ALIVE. In the code, the only kill is in the calling shell after `read -rt` returns, and remove_census_watcher sends a plain TERM to a sampler subshell that sets no trap. The base used a separate `timeout -k 1s 10`, which outlived the sampler, so this is a regression where CEILINGS_LIVE=1. The evidence test kills the pids in ps-sleep.pids itself and never asserts that they are gone. It needs a hung ps at bar exit or interrupt, and leaks processes without changing a verdict, hence medium. Fix: the first option, a TERM trap in the sampler subshell, leaves two cases of the class. The first sample runs in the runner's own shell, whose TERM/INT/HUP trap runs cleanup and exits without killing that ps, and a kill -9 of the reader runs no trap. The alternative, a bound inside the process substitution, covers all of them. (figures PINNED 2026-12-24) | instance | - | new:bound-dies-with-its-waiter |
| 3 | verification | tools/run-gates/run-gates.evidence.test.sh@0a2bdccd:1283 | medium | medium | confirmed | Judged from source; I staged no mutant. At 1f557695 the `ps-fail` stub is only `exit 1`, so the snapshot is empty. With `[ "$rc" != 0 ]` weakened to `[ -z "$rc" ]`, awk finds no PID column and its END block prints `unknown` anyway. `nocol` and `noself` exit 0 and read `unknown` through awk. Both sleep cases still take the empty-rc breach path. All AC3 assertions therefore stay green. No other arm covers it: V3 uses the real and the sleeping `ps`, AC11's slow stub execs the real one, and the parity test in measure_legs.py shims a `ps` that succeeds. The unit's own ledger (AC4) and deviation 16 record that this stub cannot show the red, and that a `ps` printing rows then exiting 1 makes the broken function print a number. The stub line is unchanged from the base, but the status relay it should guard (background `ps`, `wait`, `printf "$?"`, `read rc`) is new in this diff and shipped with no arm that can fail. The shipped function is correct today, so the effect is a missing regression check. The fix is sound: a stub that lists this runner and then exits 1 gives a number under the mutant and `unknown` under the real code, and it adds exactly one assertion to the loop. | sound | - | class:fixture-passes-by-finding-nothing |
| 4 | verification | tools/run-gates/run-gates.evidence.test.sh@0a2bdccd:1309 | medium | medium | confirmed | Judged from source; I staged no mutant. The hand-written `kill -9 "$!" ${pid:+"$pid"}` is new in this diff; at the base `timeout -k 1s 10` did the killing where it ran. The `sleep` and `sleep-notimeout` cases assert only the `unknown` fields, the verdict line and a run under 120 s, then kill the logged `sleep` children themselves. `ps-sleep.pids` holds the `sleep` pid, never the stub's own. V3's sleep case checks only that census.ps is present and empty. Without the kill, `read -t` still returns at 10 s and the snapshot is still truncated, so every one of these stays green. The ledger shows `ps alive` when the `ps` pid is dropped from the kill, but only from the scratch probe, and the spec's `New arm:` line covers AC1 and AC5 alone. The consequence is contained: a regression would leak a hung `ps` and its waiting shell per sample, with no wrong census. The fix is sound: the stub's `$$` is the pid the function kills, and checking it before the cleanup kill reds both a deleted kill line and a dropped `$pid`. The at-least-one-pid check stops an empty pass. The census period is 60 s and the ledger times this run at 13 s, so a second sample is not normally in flight when the check runs. (figures PINNED 2026-12-24) | sound | - | class:observed-by-claim-no-arm-discharges |
| 5 | verification | tools/run-gates/run-gates.sh@88661b97:3523 | medium | medium | confirmed | At the pinned head, tools/run-gates/run-gates.sh@88661b97:3523 passes env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"} to the `govkit.py shipped` child. A grep of the committed tree finds no arm that tests it. Canary section 13 (tools/run-gates/run-gates.test.sh@f1821e14:4996 on) is the only place that runs GATE_SELFTESTS=changed. Its govkit stub does only `import os, sys` and reads a tsv: no sibling import and no child program, so it writes no bytecode with or without env=. run_sc_bar also does not unset an inherited PYTHONDONTWRITEBYTECODE. Section 14 (line 5146) does unset the variable, but it drives pass-legs.sh and never uses `changed`. Spec -10 section 7 says 'No arm covers AC7' and that the suite reads the same with S6 and without it. This repo's .gitignore covers __pycache__/ and *.pyc, so its own bar cannot show the regression. The gap is not on the known-and-tracked list, which covers owed runs and not missing arms. The -B half also holds: the diff adds -B to the reap.py and scope.py spawns. The run-gates arms that lift run_leg_reap set PROCMON_OK=0, the runlog arm plants only the conf with the kit not found, and section 14 copies no process-monitor kit. The shipped code is correct today, so the effect is an unguarded regression path. On the fix: it cures the govkit child, because the kid.py/far.py pair tells env= from -B alone. It leaves the process-monitor -B spawns named in the same claim unarmed, so it cures an instance and not the class. | instance | - | class:rule-stated-with-no-check-that-fails |
| 6 | verification | tools/run-gates/measure_legs.py@b38b32e9:1462 | low | low | confirmed | At the pinned head, derive_tick_readings (tools/run-gates/measure_legs.py@b38b32e9:1433) wraps read_job_pids in `except OSError`, sets lg["job_list_unread"] and prints the JOB LIST UNREAD line at 1462. The diff introduced all of this. A grep for `JOB LIST UNREAD`, `job_list_unread` and `derive_tick_readings` across tools/ finds no test reference: only the docstring, the handler, the two calls in the run loop (2119, 2151) and the README and help text. test_leg_trees calls read_job_pids and scan_leg_trees directly and never derive_tick_readings. The live fixture runs use real jobs whose query succeeds, so the handler is not entered. Removing the print, the latch or the handler would leave the selftest green. The handler reads correct, so this is a coverage gap on a rare diagnostic path of a profiler, with no wrong behaviour today. On the fix: the arm is workable. derive_stall_window also calls the stubbed QueryInformationJobObject through read_job_accounting, but it catches OSError there, so the two calls complete. Two ticks on one leg grade the latch, the count of exactly one line grades the print, and an uncaught error reds a narrowed handler. | sound | - | class:refusal-branch-with-no-arm |
| 7 | intent | memory/builds/dSteadyBar/README.md:19 | low | low | confirmed | README lines 16-19 at 1f557695, a file this diff adds, say the check's 'self-test arms none of the ask's cases'. That is false at the base. In e0f261ed:tools/lexicon/selftest.py, lines 6318-6319 assert that the 'keep' merge exits 0 with losses=0, which is the ask's both-sides-kept case in full. Lines 6315-6317 assert that the 'lose' merge exits 1 with 'a.sh: fb' and 'parent 2', which is the one-side-taken case without the merge's hash. Section 4 of the unit 11 spec marks the three cases 'in part', 'yes' and 'no', which contradicts the README. The diff of selftest.py agrees: it tightens the 'lose' arm and adds 'later' and 'again'. This is prose only, with no effect on behaviour. The proposed rewording matches the base code and the spec table. A grep of the build folder and the top-level memory/*.md files for the claim's wording ('arms none', 'none of the ask') finds only this line. | sound | - | class:two-answers-to-one-question |
