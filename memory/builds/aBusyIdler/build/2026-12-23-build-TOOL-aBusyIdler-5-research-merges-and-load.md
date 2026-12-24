# Sibling merges and machine load: neither batching nor a load queue is worth building

**Serves:** research TOOL-aBusyIdler-5
**Caused-by:** TOOL-aBusyIdler-5

kind: research-return

Outcome: none

## Reason

ROWS
TOOL-aBusyIdler-5 · 85 pass-tree merges since 1 December, 14 of them timed by phase, four pairs replayed · none · batching would have saved about 1.5 min per unit in dFurnishedOrders, or 28 s at quiet cost, and lands one merge commit without its hooks. (PINNED 2026-12-23)
TOOL-aBusyIdler-6 · 1095 rows of gates.log, both health logs, 82 run records and 7 load samples · none · the per-host queue is already built, and extending it adds far more waiting than it removes. (PINNED 2026-12-23)

Paths are relative to C:\projects\coding-governance\.claude\worktrees\gallant-mccarthy-4a9d30 at HEAD c98353bda3. Times are local.

UNIT 5: WHERE A MERGE'S TIME GOES
driver.log has no pass-tree rows. I timed the phases from the run's HEAD reflog and commit-witness.log, and the whole command from its transcript.

| Unit | Regeneration | Hooks | Both | Gate runs beside it |
|---|---|---|---|---|
| 25 | 43 s | 53 s | 96 s | none (PINNED 2026-12-23) |
| 40 | 43 s | 55 s | 98 s | none (PINNED 2026-12-23) |
| 42 | 43 s | 52 s | 95 s | bar (PINNED 2026-12-23) |
| 48 | 110 s | 251 s | 361 s | bar (PINNED 2026-12-23) |
| 50 | 194 s | 420 s | 614 s | pass legs (PINNED 2026-12-23) |
| 52 | 204 s | 265 s | 469 s | bar and pass legs (PINNED 2026-12-23) |
| 57 | 281 s | 353 s | 634 s | bar and pass legs (PINNED 2026-12-23) |

- The whole command took about 510, 642 and 699 s for units 52, 50 and 57. Those are the only 3 of 14 in the reported 8 to 12 minutes. Units 25 and 40 took about 103 s. (PINNED 2026-12-23)
- The same steps cost 96 s quiet and 634 s loaded, so load explains the long merges better than the number of steps does. (PINNED 2026-12-23)
- Hooks that run: pre-commit (staged hygiene, the frozen-spec check when a spec is staged, then the derived legs codebase-map, kickoff ratchet, skill wiring and template size, plus gate coverage when tripped), then commit-msg (--check-commit and the transition audit). commit-msg took 5 to 14 s in ten merges and 22 to 61 s in the four slowest. (PINNED 2026-12-23)
- Process starts: I did not count a whole merge, because that means running the hooks. The recorded spawn-budget leg counts 193 forks for memory hygiene and 76 for the kickoff check, both in their bar forms. Regeneration adds 17 writer commands and their children.
- The timings carry to HEAD. pre-commit, precommit.py and regen.py are unchanged between the run's fork point and HEAD; commit-msg and the hygiene script differ by one line each.
- The run's branch already changes regen.py (8706d5083e, 60026aef46), so candidate C would meet that edit.
- Unit 37 of aCountedHours removed the wait for pass legs before a merge. Unit 39 starts at most two units at once, so a batch could never exceed two. Unit 38 added check_pass_paths to the merge. None of them changes the regeneration or hook cost.
- If the owner still wants something here, C is the better one to spec, after its rows declare inputs. D helps every commit but needs its timing first.

UNIT 6: WHAT THE LOGS SHOW
- Since 16 December there were 218 heavy runs (20 or more legs, over 60 s). 64 overlapped a run in another worktree. Hours with one, two, three and four running: 30.4, 4.6, 1.2 and 0.4. (PINNED 2026-12-23)
- The 63 overlapping pairs were 43 bar with pass legs, 15 pass legs with pass legs, 4 push with pass legs and 1 bar with bar. gates.log names no session, so I used the worktree. Some pairs may belong to one session.
- Same legs, overlapped against alone: across 27 pass legs the median ratio was 1.31. Across 111 bar legs it was 0.86, which mixes different commits and shows no clear effect.
- The memory pause fired in 6 runs across both health logs, and the queue bound expired 6 times.
- Load samples, 16 logical processors: queue length 23, 11, 16 and 2 from 23:57 to 23:58, then 53, 44 and 18 with CPU at 100% from 00:01 to 00:03. They were 25 to 50 s apart, not a full minute. (PINNED 2026-12-23)
- An earlier A/B (TOOL-aPairedSlots-9) already supports one bar at a time: two bars in turn took 8440 s, and two at once had passed 8945 s when stopped. Its runs were beside other sessions' work. (PINNED 2026-12-23)

LIMITS
- Overlap and load rose together on 23 December, so the 577 against 102 s figure cannot be read as the cost of overlap. (PINNED 2026-12-23)
- I did not identify what caused the load that no gate run explains.
- I ran no gate, suite or hook, and changed nothing in the repository.

## Candidate: unit 5, A. One octopus commit for both siblings

- **mechanism:** git merges both pass branches into one commit with three parents. One regeneration and one hook run cover the combined tree.
- **files:** tools/unattended/pass-tree.sh, its suite, the unattended verbs guide and template
- **losing test:** Siblings with disjoint write sets still conflict in some file. Git's octopus strategy refuses a merge that needs conflict resolution.
- **result:** LOST. I replayed the four real pairs that could have been batched (52/57, 49/48, 42/41, 38/39) with git merge-tree. All four conflict between the siblings in memory/builds/dFurnishedOrders/README.md. The octopus refusal is git's documented behaviour; I did not run an octopus merge.
- **before:** Same as B
- **saving:** Same as B at best
- **must hold:** The conflict rule in check_pass_paths and check_resolvable_path. One --no-ff merge per pass. A red that names its unit.

## Candidate: unit 5, B. Chain two --no-ff merges, with regeneration and hooks on the last only (PINNED 2026-12-23)

- **mechanism:** Merge sibling 1 as a provisional commit, merge sibling 2 on top, then regenerate and run the hooks once. A red undoes both and falls back to one merge at a time.
- **files:** tools/unattended/pass-tree.sh (cmd_merge_tree, run_pass_tree_regen, remove_merge_attempt), its suite, the verbs guide and template
- **losing test:** It loses if the second sibling was rarely ready before the first merge began, or if any commit would land without its hooks.
- **result:** LOST on both. Frequency: since 1 December 85 pass trees were merged. 14 followed another within 15 minutes, and in 10 the second sibling was already committed before the first merge (dFurnishedOrders 4 of 14, dLinkedLibrary 6 of 62, dSettledFork 0 of 8, dEarlyRed 0 of 1). Contract: the first merge commit would land with stale generated files, no hook run and no commit-witness line. tools/unattended/pass-tree.sh@9db328f6:49-50 promises 'hooks running and never --no-verify'.
- **before:** Regeneration plus hooks, 14 merges of dFurnishedOrders: 95 to 634 s, median about 207 s (PINNED 2026-12-23)
- **saving:** The second merges of the four pairs cost 179 + 125 + 361 + 634 = 1299 s. Over 14 units that is 93 s, or 1.5 min per unit, under that day's load. At the quiet cost of 97 s it is 4 x 97 / 14 = 28 s per unit. Ceiling if every unit were paired and ready: half a merge, 0.8 min quiet and 5.3 min at the worst load seen. (PINNED 2026-12-23)
- **must hold:** What survives: the --no-ff join, and pass_commit, which reads the builder's own commit by its Pass: trailer. What is lost: a red names two siblings, not one, and a red batch pays the full cost again.

## Candidate: unit 5 C. Skip the stage 1 renders when the pass changed none of their inputs

- **mechanism:** regen.py --write runs 17 writes on every merge, 11 of them stage 1 renders from kit templates. Each row would declare its inputs, and a merge would run a stage 1 row only when an input moved.
- **files:** tools/run-gates/regen.py, the kit.toml of each kit with a stage 1 row, tools/unattended/pass-tree.sh, their suites
- **losing test:** It loses if merges usually touch render inputs, or if an undeclared input could leave a stale output unseen.
- **result:** Survives the first half only. By a rough path pattern, 13 of 14 merges touched no template, descriptor, conf or adopter. The second half fails today: the rows declare no inputs, so a wrong list would leave a stale render in the merge until a later check. Test a build must run: change each real input of each stage 1 row in turn and see its render run.
- **before:** Regeneration in 14 merges: 43 to 281 s, median about 99 s. Quiet full writes: mostly 38 to 49 s. (PINNED 2026-12-23)
- **saving:** ESTIMATED from check times, because write times per item are not logged. The longest stage 1 item has a median of 17 s, about 40% of a 42 s write. That gives 0.3 min per unit quiet, 0.7 min at the median and 1.9 min at the worst. (PINNED 2026-12-23)
- **must hold:** --regen-check before the bar still checks all 17 rows. A failed write still undoes the merge. (PINNED 2026-12-23)

## Candidate: unit 5 D. Run the derived pre-commit legs side by side

- **mechanism:** precommit.py runs its rows one after another. A small thread pool, as regen.py already has, would overlap them.
- **files:** tools/run-gates/precommit.py and its suite
- **losing test:** It loses if one step outside the pool, or one leg, takes most of the hook time.
- **result:** NOT SETTLED, and small. Quiet pre-commit took 47 to 49 s. In quiet pass runs the codebase-map leg took 14 s and the kickoff ratchet 6 s, using their bar commands, not their commit-time ones. The staged hygiene leg runs outside this list. Test a build must run: time each commit-time leg alone, then the pool, quiet and loaded. (PINNED 2026-12-23)
- **before:** Pre-commit in 14 merges: 47 to 359 s, median about 106 s (PINNED 2026-12-23)
- **saving:** ESTIMATED at 6 to 10 s per commit when quiet. It applies to every commit, not only merges. (PINNED 2026-12-23)
- **must hold:** Every tripped leg runs, any red refuses the commit, and output stays in manifest order.

## Candidate: unit 6 E. Queue bars across sessions

- **mechanism:** One heavy bar per host at a time.
- **files:** None
- **losing test:** It loses if it already exists.
- **result:** ALREADY BUILT. tools/run-gates/run-gates.sh@5231a691:1740 keys the turnstile on GATE_TURNSTILE_DIR or ~/.gov/gate-turnstile, so it is per host, not per repository. Slots default to 1 (tools/run-gates/run-gates.sh@5231a691:1002). One bar-with-bar overlap is logged since 1 December: on 23 December a bar waited 7201 s, passed the 7200 s bound and ran beside another for about 55 minutes. (PINNED 2026-12-23)
- **before:** Since 1 December 7 of 34 timed bars started more than 120 s after their run id, 7.6 h in all (PINNED 2026-12-23)
- **saving:** 0
- **must hold:** The FIFO queue, the fail-open bound, nesting and the docs-only lane

## Candidate: unit 6 F. Make pass-leg runs queue too

- **mechanism:** pass-legs.sh drops GATE_TURNSTILE=0 and takes a ticket, with or without a load test.
- **files:** tools/run-gates/pass-legs.sh, tools/run-gates/run-gates.sh, their suites
- **losing test:** It loses if the wait it adds exceeds the slowdown it removes.
- **result:** LOST. Since 16 December 40 of 177 pass runs started during a bar. Queued, they would have waited a median of 1847 s, 26.1 h in all. The most it could give back is 48 overlapped runs x (577 - 102 s) = 6.3 h, and that blames all their slowness on the overlap. The cleaner comparison is far smaller: from 22 December to noon on the 23rd, a run beside another took 118 s (11 runs) against 98 s alone (88 runs). (PINNED 2026-12-23)
- **before:** 28-leg pass run: 98 s quiet and alone (PINNED 2026-12-23)
- **saving:** Negative: about 20 s saved per overlapped run against a median wait of about 31 min (PINNED 2026-12-23)
- **must hold:** tools/run-gates/pass-legs.sh@d57055ba:39-41 bypasses the queue on purpose, so its time budget stays its own

## Candidate: unit 6 G. Admit a heavy run only when processor load is low

- **mechanism:** The head ticket tests a load figure before resolve_free_slot in the turnstile loop. /proc/loadavg works here and needs no process start; it read 48, 49 and 42.
- **files:** tools/run-gates/run-gates.sh, tools/run-gates/gate-profiles.txt, the turnstile suite
- **losing test:** It loses if the load comes from work the turnstile does not hold, because then waiting does not lower it.
- **result:** LOST. After noon on 23 December, nine pass runs with no logged gate run beside them took a median of 317 s, against 98 s that morning. So much of the load was not gate runs. A load test would hold a landing for load that no queue ends. No deadlock follows, because the 7200 s bound fails open, but the landing starves for up to two hours and then runs loaded anyway. (PINNED 2026-12-23)
- **before:** Same as F
- **saving:** None shown. It moves the wait.
- **must hold:** FIFO order, the fail-open bound, and no leg skipped

## Candidate: unit 6 H. Turn on the existing spawnpause knob

- **mechanism:** check_dispatch_pause (tools/run-gates/run-gates.sh@5231a691:848) can already hold a bar's next leg while a process start costs over N times this clone's floor. It releases when nothing is running, or at the first leg to finish after 300 s, so it cannot deadlock.
- **files:** tools/run-gates/gate-profiles.txt
- **losing test:** The A/B owed by TOOL-aSparedSpawn-30: six bars, which the owner runs or authorises.
- **result:** NOT RUN, and owned elsewhere. Every row ships spawnpause=0, and all 82 run records I read show 0.
- **before:** Not measured
- **saving:** Unknown until that A/B runs
- **must hold:** The knob may slow a bar but never skip or pass a leg
