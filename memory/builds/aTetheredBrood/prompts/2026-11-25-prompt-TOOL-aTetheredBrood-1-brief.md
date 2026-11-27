# Brief — aTetheredBrood: every process gov-launched work starts is owned, and ends when its owner ends

**Serves:** research TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-6 TOOL-aTetheredBrood-7
**Caused-by:** TOOL-aTetheredBrood-1

## The prompt

> # Permanently prevent and clean up orphaned processes left by agent work under gov
>
> ## Problem
> Agent sessions, role agents, gate bars and hooks working under gov keep leaving processes running after the work that started them has ended. The `process-monitor` kit, the session hook, the gate runner's own cleanup and the write and spawn guards exist for this and do not stop it. Fix the cause and the class, not one instance.
>
> ## Observed on node a, 2026-11-25 (re-verify; treat as evidence, not conclusions)
> 1. 911 `tail.exe -f /dev/null` processes were alive with dead parents, started in twelve bursts from 09:24 to 15:55 local time, about 4.5 GB summed working set, almost no CPU. Within the first burst they start `5 seconds` apart.
> 2. The bursts' start times line up with wait loops in an unattended session for the build `dTotalRecall`, whose Bash calls use `for i in $(seq 1 N); do grep -q ... && break; read -t 5 < <(tail -f /dev/null); done` as a sleep. Each iteration appears to leave one `tail` behind. The harness blocks a foreground `sleep`, which is probably why this idiom was invented. Not reproduced in isolation.
> 3. `python tools/process-monitor/reap.py --dry-run` reported 0 orphan, 0 targets and "68 unattributable", with a census of `1266 rows`, while the 911 were alive. Likely reasons to check: their command line names no declared root and their ancestry is dead; `PROCMON_AGE_CEILING` is `14400 s`; the session hook only reports, never kills.
> 4. Stopping a background task left its Python child alive in another session the same day.
> 5. Ten trivial Git Bash launches took 3.6 s while two bars ran. Whether the leftovers cause that is NOT proven.
> 6. `tools/hooks/README.md` lists a "P1 tail follow" refusal; the suite shows it admits the main loop's `tail -f`.
> A process snapshot is at `C:/Temp/claude/c72be5a5235193d9/e3282daf-390c-439b-a9f4-1bf8f9ed9630/scratchpad/orphan-tails-2026-11-25.csv` (may be cleared). If you keep it as an instrument, commit only its `IsOrphanTail` rows: the rest lists the owner's other programs.
>
> ## Goals
> - G1 Prevent: gov offers a safe bounded wait, and the known leaking idioms are refused before they run, with a message naming the replacement. Cover the main loop, role agents, unattended runs, workflows, gate legs and the kits' own scripts.
> - G2 Own: every process that gov-launched work starts can be attributed to its owner (session, background task, agent, gate leg or lander) even after its parent has died and when its command line names no repository path.
> - G3 Clean up: when the owner ends in any way, its whole tree ends within a declared bound without an agent or the owner asking.
> - G4 Tell the truth: what cannot be attributed is counted and named where a session reads it; a blind or broken monitor never reads as clean.
> "Permanent" means enforced by gates and hooks, never by advice in a document.
>
> ## In scope
> The `process-monitor` kit, `tools/hooks`, `tools/run-gates`, the unattended and workflow tools, the lander and any other gov script that launches or waits on processes; their docs under `help/`, adopters, and settings fragments; the open backlog rows of the builds `aReapedSpinner` and `aReapedTicket` about process cleanup, each re-judged and either closed by this build or left open with a reason.
>
> ## Out of scope
> - Killing any process of this machine as part of the work, except fixtures the run itself started. Another session handles the 911.
> - The `tags (the resolver's checks)` leg's cost, other suites' performance, and any gate ceiling change.
> - Changing Claude Code itself, its settings outside this repository, or other repositories.
>
> ## Constraints
> - C1 Safety outranks cleanup. A process is killed only on positive evidence that gov-launched work owns it and that owner is gone. Never by name, age or a missing parent alone. Re-check identity (pid plus start time) immediately before each kill, to survive pid reuse. When unsure, report and leave it.
> - C2 Never end: another live session's processes, the owner's programs, anything of another repository, or a tree whose owner is alive. The `PROCMON_ROOTS` temp-directory rule stays.
> - C3 Reuse before building: extend the existing kits; a new kit needs recorded evidence that no seam fits. No new dependency. Delete what the design replaces. Python for logic, shell as a thin shim, JavaScript for hooks.
> - C4 A monitoring fault never blocks a tool call; a deliberate refusal of a leaking idiom may. Refusals must not catch ordinary commands.
> - C5 Windows with Git Bash is the primary target, POSIX must work; say exactly what was not exercised on POSIX.
> - C6 Follow the charter: specs before code, role agents, an adversarial review of everything that kills or refuses, findings gated as classes. Never `--no-verify`, never `GATE_SELFTESTS=1`, never a raised ceiling or weakened guard to get green, no change to an owner-only policy.
> - C7 Do not touch the worktree or branch of the build `dBoundRoles`, `tools/loop/position.py`, or `tools/memory-tree/routed_commits.py`; other sessions own them and land on main in parallel. `dBoundRoles` also changes `tools/hooks/scratch-guard.js`, not landed yet, so keep that diff small. Re-fetch before landing and re-run what moved.
> - C8 The node is shared: no full bar while another session's bar or lander is running, and no leftover from your own work, ever.
> - C9 No owner turn is available. Take the safer reversible choice, record it, and file an ask for what needs the owner, rather than parking a decision that stops the run. Stop only where the protocol requires it.
>
> ## Method, in this order
> 1. Reproduce. Build a catalogue of leak shapes, each with a minimal fixture: process substitution in a wait loop; a `&` background child; a pipeline whose reader exits; a command killed by `timeout`; a stopped background task with a grandchild; a `Monitor` pipeline; `nohup` or `setsid`; a finished or killed role agent or workflow; a killed or closed session; a gate bar hitting its wall or being stopped; a stopped lander. For each record: leaks or not, why the existing tools miss it, and how often it appears in this repository's own scripts and the available local transcripts (counts only, no transcript text).
> 2. Research at least three candidate designs, each with the test that could reject it (for example Windows job objects with kill-on-close, an owner token inherited through the environment plus a launch ledger, refusal hooks with a safe wait helper, end-of-owner sweeps; combinations are fine). Test them on the fixtures and measure, do not argue. Record the losers and why.
> 3. Design, spec and build the winner in small units, then land.
>
> ## Testing criteria (each seen RED on the base first, then GREEN)
> - T1 The observed loop, 20 iterations, leaves 0 processes `60 s` after its call ends, or is refused before starting with a message naming the replacement, and the replacement leaves 0.
> - T2 Every catalogue shape that leaks on the base leaves 0 live members within the declared bound (default `120 s` after its owner ends; a longer bound needs a recorded reason). A shape that cannot be fixed is listed with evidence and an ask, and G4 still names it.
> - T3 Safety: an automatic cleanup run beside a live sibling session's tree, a live background task, a process outside the roots, a desktop program, a reused pid and a tree whose owner is alive kills none of them. Each case is its own fixture, and breaking its guard turns that fixture red.
> - T4 Truth: with planted leftovers, reported = found + named unattributable, with no silent zero; a disabled or failing census prints a failure and never "clean".
> - T5 Cost: the hooks add no process on the throttled path, and the median added time per tool call is at most 50 ms on node a, measured before and after with the method recorded.
> - T6 Soak: a scripted 30-minute mix of at least 200 launches over three owners, with some killed midway, ends with 0 leftovers and a constant process count within the fixture's own tree.
> - T7 False refusals: the new refusal run over this repository's scripts and the commands in available local transcripts (counts only) refuses no legitimate command, or each is fixed or recorded.
> - T8 Adoption: a clean adopter install and removal pass their own checks, and the settings fragments match.
>
> ## Definition of done
> - D1 G1 to G4 hold, evidenced by T1 to T8 with the commands, results and instruments committed beside the specs.
> - D2 The catalogue is a permanent gate leg with a declared ceiling, within the bar's budget, so a new leak shape in gov's scripts turns it red.
> - D3 The review of kill and refusal code has converged, with no open high or medium finding.
> - D4 Docs under `help/`, the kit READMEs and the adopter steps state the behaviour and its limits; the catalogue, bounds and defaults each have one source.
> - D5 The full bar is green and the work is on `origin/main` through the repository's lander, with the sha read back from the remote.
> - D6 A final census of the run's own tree shows no leftovers.
> - D7 The final report states the cause of each shape, what is prevented, cleaned up or only reported, what was not tested, every decision taken without the owner, and every ask filed.
>
> ## Acceptance
> T1 and T2 pass on node a on the landed sha, and T3 has no kill it should not have made.
>
> ## Gates
> The repository's full merge bar at the push boundary, the new catalogue leg, and the suites of every kit touched, each run directly as its kit documents and outside any pass.

Figures with a unit are set in code spans above, the only change to the owner's bytes, so the pinned-facts
arm reads them as quoted.

## Placement

request: 3cdc0e3d5264
placed-utc: 2026-11-25T15:08:53Z
disposition: new
build: aTetheredBrood
playbook: none
reason: the owner asked for a permanent fix of orphaned processes as an unattended handoff build; no live build owns it, and aReapedSpinner and aReapedTicket are closed or carry only open rows
evidence: tools/process-monitor/reap.py reports 0 orphan over 911 live parentless tails; memory/builds/aReapedSpinner/BACKLOG.md
observations: 0
placer: agent
scenarios: scenario.feature
facts: entry=feature
check: pass

## The brief

### Goal
Processes that gov-launched work starts are prevented from leaking, attributable to their owner after their parent died, ended within a declared bound once that owner ends, and otherwise counted and named.

### Items
1. G1 Prevent: a safe bounded wait, and the known leaking idioms refused before they run with a message naming it, for the main loop, role agents, unattended runs, workflows, gate legs and the kits' own scripts [planned TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-4]
2. G2 Own: every process gov-launched work starts is attributable to its owner after its parent died and when its command line names no repository path [planned TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-5]
3. G3 Clean up: when the owner ends in any way its whole tree ends within a declared bound, unasked [planned TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-5]
4. G4 Tell the truth: what cannot be attributed is counted and named where a session reads it, and a blind or broken monitor never reads as clean [planned TOOL-aTetheredBrood-6]
5. Method 1: reproduce, as a catalogue of leak shapes each with a minimal fixture, its cause and its counts; D2 makes it a permanent gate leg [planned TOOL-aTetheredBrood-1]
6. Method 2: at least three candidate designs, each tested on the fixtures against what could reject it, the losers recorded [planned TOOL-aTetheredBrood-3]
7. T1 to T8 evidenced, each seen red on the base first where the base can show it, with the instruments committed beside the specs [planned TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-6 TOOL-aTetheredBrood-7]
8. The open backlog rows of aReapedSpinner and aReapedTicket about process cleanup, each re-judged and closed or left open with a reason [planned TOOL-aTetheredBrood-7]
9. Docs under help/, the kit READMEs and the adopter steps state the behaviour and its limits, and catalogue, bounds and defaults each have one source [planned TOOL-aTetheredBrood-7]

### Acceptance
T1 and T2 of the prompt pass on node a on the landed sha, and T3 has no kill it should not have made.

### Gates
The merge bar `bash tools/run-gates/run-gates.sh` at the push boundary, the new catalogue leg, and the suites of every kit touched, each run directly as its kit documents and outside any pass.

### Non-goals
- Ending any process of this machine except fixtures the run itself started.
- The `tags (the resolver's checks)` leg's cost, other suites' performance, and any gate ceiling change.
- Claude Code itself, its settings outside this repository, and other repositories.

### Limitations
- C1 to C9 of the prompt, whole: a kill needs positive evidence of a gov owner and of its end, with pid and start time re-checked immediately before it; another live session's processes, the owner's programs, another repository's processes and a tree whose owner is alive are never ended.
- Not touched: the worktree and branch of `dBoundRoles`, `tools/loop/position.py`, `tools/memory-tree/routed_commits.py`.
- No full bar while another session's bar or lander runs on this node.

### Reuse
- The seams: `tools/process-monitor/census.py#scan_processes`, `scope.py#build_edges` and `#derive_scope`, `reap.py#run_kill`, the procmon hook, `tools/hooks/scratch-guard.js#checkPollWait` and `#scanCommandHeads`, the gate runner's teardown reap, and the unattended driver's process ledger. No existing seam attributes a process whose parent is dead.
- Records: `TOOL-aReapedSpinner-14`, `TOOL-aReapedSpinner-13`, `TOOL-dDerivedDocket-28`, `TOOL-aReapedTicket-4`.
- Recall terms used: `orphan reap process-monitor census fence unattributable ancestry ledger tail sleep beacon killpg job-object taskkill`.

## Drawn from the session

none

## Owner confirmation

not asked — the brief draws on nothing outside the prompt. The owner's release of the held placement is the disposition record in `build/`.
