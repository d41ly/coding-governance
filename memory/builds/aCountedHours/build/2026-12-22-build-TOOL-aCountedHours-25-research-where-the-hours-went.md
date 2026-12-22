# Where the hours of dWellOiledMachine and dLinkedLibrary went

**Serves:** research TOOL-aCountedHours-25 TOOL-aCountedHours-26 TOOL-aCountedHours-27
**Caused-by:** TOOL-aCountedHours-25

kind: research-return

W is dWellOiledMachine and L is dLinkedLibrary. The period is 4 December to each landing. The owner's
pause, 8 December 11:46Z to 13 December 03:41Z, is left out of every figure. "Fixed" means the repair
is on `origin/main`, read at `743781bdbf`. Times are UTC. Every count and hour here is PINNED,
measured on node a on 2026-12-22, unless it is marked ESTIMATED.

Twelve investigators each took one question and reported 142 findings. Five skeptics then tried to
break every one: 140 stood, many with a corrected cost or state, and 2 fell. The 142 are listed with
their verdicts in `2026-12-22-build-TOOL-aCountedHours-1-findings.tsv` beside this record, each
mapped to the row below that holds it.

## The answer

Agents were working for about a third of the build phase. For the rest, one session waited on its own
checks and bookkeeping, one step at a time.

| Period | W | L |
|---|---|---|
| Building | 232.0 h | 122.9 h |
| Closing-review fixes after the build | inside the landing | 11.2 h |
| Landing | 69.5 h | 93.9 h |
| Total without the owner's pause | 301.5 h | 228.0 h |

The build phase, each moment counted once:

| Where the time went | W | L |
|---|---|---|
| An agent was running | 87.2 h | 41.2 h |
| Waiting for the pass legs, no agent running | 40.1 h | 16.0 h |
| Waiting for `--dispatch`, no agent running | 36.7 h | 19.8 h |
| Records: commits, hooks, index writes, checks | 22.4 h | 19.4 h |
| Orientation card and handoff rendering | 11.4 h | 3.5 h |
| Everything else | 34.2 h | 23.0 h |

A skeptic measured dispatch from the driver's own clock and got 34.3 h for W and 18.7 h for L.

## The five questions

**What happened at the start?** W took 208 minutes to its first productive builder, L 92. W lost most of
it to specs that were not ready: open forks, a deferred status, then three hand-backs. L lost most of it
to dispatches of about eight minutes each, several refused. Preflight and kickoff passed first time.

**Did agents start their task directly?** Yes. The median builder made its first product edit after 2.0
minutes in L and 3.3 in W. Spec writers made theirs after 5.2 to 5.9 minutes, spent checking the spec
against the code. The waste was around the agents: a third of builder runs, 85 of 258 in W and 48 of 130
in L, returned with nothing committed.

**Why was everything sequential?** Two or more builders ran for 5.0% of W's builder hours and 5.9% of
L's. No rule forbids parallel units, and `doc.build-method#m6-passes-commits-parallelism` requires them where units
are disjoint. Three things prevented it. One main session does every dispatch, check, record and merge
in turn. The order gate holds a unit until every earlier step is dispatched. No tool named a ready unit
that could run beside the current one, so neither run tried before the owner objected on 6 December.
More builders alone would have saved about 15% (W) and 25% (L), ESTIMATED.

**What happened after the last unit?** L spent 51.1 of its 93.9 hours waiting for the owner. Its product
was on main after 63.8 h; the rest was two policy values only the owner may write. W waited on machines:
20.9 h on a departures report that took 81 to 106 minutes a run, repeated because main moved 12 times.
Neither build had run a full bar before its last unit, so the reds came in layers at the end.

**Which errors repeated?** Not crashes. The repository's own checks refused finished work late, one
reason at a time: 153 of 208 pass-leg runs were red, and 582 commit attempts failed. Of 158 red-fix
records, about 21 name a product or portability defect, ESTIMATED by reading them.

## Findings and fixes

Hours overlap between rows, so they must not be added. OWNER marks a fix that changes the charter, a
protocol rule or a policy value. "Not timed" means the repair is on main and no run on this node has used
it yet.

### Between units

| # | Cause | Cost | State on main | Fix |
|---|---|---|---|---|
| 1 | The build stands still while the pass legs run, about 15 minutes a unit. Most of that was naming who grew each oversized file. | W 40.1 h, L 16.0 h | Partly fixed: `56c1cb6249` speeds the naming, 4 to 6 minutes expected, not timed. The wait is still the rule. | OWNER: start the next disjoint unit while the legs run, and treat a red as a fix pass. The policy key `pass.fast-legs` can also switch them off with no code. |
| 2 | Every `--dispatch` rendered the packets of all live builds, twice, for a cache that never hit. Median eight minutes. (PINNED 2026-12-22) | W 34.3 h, L 18.7 h | Mostly fixed: `5edb09ebd7`. The check it waited for took 14 s here on 22 December. A whole dispatch is not timed, and it still calls `read_open_passes`, the slow reader of row 5. | Batch that reader, then time one dispatch on a build of 100 units. |
| 3 | Each unit made three (W) to six (L) commits, and each one paid the hooks and an index write. (PINNED 2026-12-22) | W 22.4 h, L 19.4 h | Partly fixed: the faster index write of dLightToll shows little here. Three writes on 22 December took 30, 43 and 61 s, against a median of 58 s before. The number of commits is unchanged. | One records commit per unit. Then profile the index write and the staged hygiene leg on this node. |
| 4 | The orientation card is rewritten for every unit, about 100 seconds each. (PINNED 2026-12-22) | W 6.1 to 11.4 h, L 3.5 to 4.1 h | Open | Let `--dispatch` write the card. |
| 5 | The claim falls due on every third tick, and each of those ticks runs a full resume and audit. The audit grew from 4 s to 217 s, and to 382 s after the 21 December merge. (PINNED 2026-12-22) | W 5.1 h alone and 27.6 h in all, L 1.6 h and 10.6 h | Open and growing | Renew the claim inside `--wake` with the existing `--beat` write. Read history once for all units in the audit. |
| 6 | The chain packet was rendered again after each spec change and blocked dispatch while stale. (PINNED 2026-12-22) | W 6.7 h | Fixed: `70e4d30ffa`, used at 21 s. The duty remains. | OWNER: render it on demand and stop committing it. |
| 7 | The session retyped every handoff prompt in full. | L 5.9 h, W 2.5 h | Partly fixed: handed by reference, still 8,000 to 9,000 characters typed per spawn | Spawn by the marker line alone, see The prompt writer |
| 8 | The pass-leg runner hung, three times on 18 December with no leg started. | W 2.6 h, plus 1.6 h | Partly fixed; the 18 December cause is unknown | Fail after two minutes with no leg started, naming what it waits on. |

### Rework

| # | Cause | Cost | State on main | Fix |
|---|---|---|---|---|
| 9 | One wrong line in a spec sent the whole unit back: new spec, new commit, new dispatch. | W 31 h, L 17 h with no builder running | Fixed: `05a6b317eb`. Builders record the mismatch and go on; 11 later builds hold 146 such records. The saving was never timed. | Keep it. Count uncommitted returns per build. |
| 10 | Finished work could not be committed because a needed file was missing from the declared write set, mostly files a tool generates. | W about 27 runs, 12.7 h plus 16.4 h turnaround; L 12 runs, 9.4 h | Open; five later re-dispatches show it recurring | Derive the stamp, manifest, map, ledger and generated files at dispatch. Let a builder with no sibling widen its own set. |
| 11 | October's spec audits turned each finding into a unit, then audited those: 61 planned units became 126 in W, 25 became 91 in L. | W about 64 h, L 59 h of build slots | Partly fixed: local findings now fold. Old rosters are not swept. | Before a run starts, fold old audit units into their target spec. |
| 12 | 30 of those W units only amended other specs and changed no product line. | W about 13 h, inside row 11 | Fixed for new units: `5699553e8a` | The same sweep. |
| 13 | 25 L units in a row refined one parser file. | L 25.7 h of slots for 5.0 h of building | Partly fixed, as row 11 | Merge ready units that name the same single module. |
| 14 | Full specs were written five to six weeks ahead and went stale, so most were revised before building. | W 8.4 h, L 13.6 h of agent time | Open; row 9 softens it | OWNER: spec in full only the next few units. Until then, drop the realignment pass and let builders record departures. |
| 15 | Units opened after the start: 48 in W and 9 in L. Repairs of just-built units went through the full unit procedure, and scope merged from main joined the running build. | W 62.7 h, L 12.6 h of slots | Open | OWNER: a repair of a just-built unit is a fix pass, and scope that lands on main later joins a later build. |
| 16 | Two raters labelled the same 258 decision rows four times to reach an agreement score. | L 2.8 h | Open: `PASS_KAPPA` in `decision_rubric.py` | Accept the rows both agree on after round one and send only the split rows to a tie-break. |

### Repeated errors

| # | Cause | Cost | State on main | Fix |
|---|---|---|---|---|
| 17 | Pass legs were red in 153 of 208 runs, about half of W's on record wording alone. The wording rules run only after the commit. | W 8.1 h of re-runs | Partly fixed | Run the text checks once over the pass's own files, before the builder commits. |
| 18 | Commits were refused one reason at a time, each after a full hook run: W 430 attempts, L 152. | 12.2 h in failed attempts | Partly fixed: the hook renders the index, not the map | One preflight that renders the map and index and prints every refusal at once. |
| 19 | Upkeep of citation and number pins took about 1,600 calls. `positional.py check` takes a file name and ignores it, so each check reads the whole tree. (PINNED 2026-12-22) | W 11.2 h, L 12.7 h | Open | Honour the file name. OWNER: stop grading frozen prompt logs. |
| 20 | Builders declared extra files from inside the pass, each a full dispatch. | W 15.9 h, L 3.7 h, inside row 2 | Partly fixed, as row 2 | Row 10's fix removes the need. |
| 21 | `git commit -- <paths>` switches off the hook's own index render. | W 4.4 h, inside row 18 | Open | Tell builders to stage the paths and commit without them. |
| 22 | The driver refused ordinary work while the card read "item none". | 2.7 h | Partly fixed: `010b47ce80` | Exempt the session scratchpad. |
| 23 | After a compaction the card named the wrong folder and blocked the commit. | 2.2 h | Partly fixed: `b4bebdf2d3` | Confirm it on one compaction. |
| 24 | Agent launches were refused over small mismatches in the prompt. | 2.8 h | Open | Let the guard take the description from the marker. |
| 25 | 239 of 264 spec-writer replies were sent back because their role never says the answer must be JSON. | 1.0 h | Open | One line in each role's Return section. |
| 26 | Two instructions name different co-author lines, and the hook accepts one. | W 1.1 h | Open | Align the setting with the charter's line. |
| 27 | The builder prompt orders a status change that the write guard refuses, 88 times. | L 1.3 h | Open: `scratch-guard.js` | Take the change out of the prompt. |
| 28 | A prompt-writer agent ran before nearly every spec writer and mostly restated the brief. | W 4.4 h, L 7.3 h, only part of it avoidable | Open | OWNER: set `prompts.author` to `requesting-worker-rendered`. |
| 29 | Four separate spec checks took about 18% of spec-writer time. | W 4.2 h, L 3.4 h of agent time | Open | One command for all four. |
| 30 | Builders ran slow fixtures again and again. | W 9.4 h, L 3.1 h of agent time, part of it needed | Partly fixed: the CI census fixture | Build a fixture's world once and reuse it. |
| 31 | A new read hook added about two seconds to every shell, read and search call from 18 December. | W 3.9 h | Fixed and used: `8065d7cf83` | None |
| 32 | Small refusals: the end-of-turn format check, guards that ignore `cd`, compound git commands, a `--help` that runs the whole check, a stale generated list. | About 4 h in all | Open | Text and usage fixes. |

### Why units ran one after another

| # | Cause | Cost | State on main | Fix |
|---|---|---|---|---|
| 33 | One main session takes every unit through dispatch, checks, records and merge. No builder ran for most of the time. | W 180.6 of 256.9 h, L 103.5 of 132.1 h | Open | Rows 1 to 5 first. They pay with one lane. |
| 34 | The order gate refuses a unit until every earlier step is dispatched, even with no dependency between them. Known since 21 September as `TOOL-dDerivedDocket-59`. | With two lanes, W 58 h and L 14 h, ESTIMATED | Open: `unattended.sh`, check 49 | OWNER: hold a unit only for a declared dependency or a shared file. Write the missing dependencies first. |
| 35 | A few shared files make about a third of unit pairs collide: `help/runtime.md` in W, `adopt_program.py` in L. | About 8 h in W until row 34 changes, ESTIMATED | Open | After row 34, settle append-only help pages at the merge. |
| 36 | Nothing tells the run which ready unit could go beside the current one. A comment in `unattended-build.js` still says dispatch is strictly sequential, and the kickoff note names a different worktree route from the harness. | W 6 h, L 10 h, ESTIMATED | Open | Have `--plan` print the next disjoint group. Delete the comment and correct the note. |
| 37 | Overlap refusals over the build README, merges waiting for a clean tree. | About 2 h | Open | Tell passes not to declare the README. |

### Landing

| # | Cause | Cost | State on main | Fix |
|---|---|---|---|---|
| 38 | No full bar ran before the last unit, for 16 days in W. The reds then came in layers: L ran 20 bars for one green. | W 11.8 h, L up to 20.6 h | Open: `doc.build-method#m6-passes-commits-parallelism` | OWNER: run one bar in the background every so many units, and let nothing wait on it. |
| 39 | The push grades the run's own pushed fixes under a rule with no waiver. The close never shows it, so a green close was refused at the push. | L 13.7 h waiting for an override | Open: `commit-msg` says it does not check the limits | Check the limits before a red-fix commit is pushed. Give the close's bar the push base. |
| 40 | Two policy values only the owner may write turned the bar red after the product was on main. | L 24.3 h, after landing | Open | Grade a new policy key at its own unit. List every owner-only write before the run starts. Settle on the product merge. |
| 41 | A 1.6 MB argument wedged one shell process. It hung the bars on the host, and the run may not end it. | L 10.5 h, up to 19.8 h with the bar queue and a hold | Partly fixed: the script and the census. An old process turned a bar red again on 21 December. | OWNER: let a run end a parentless process that runs this repository's own script. |
| 42 | The run asked the owner what it was allowed to decide itself, then sat idle. | W 7.6 h | Fixed: `5fedb10051`, not seen used | None |
| 43 | A green close was refused over four suites the run may not start. | L 4.8 h | Fixed: `f9545eae`, not seen used | None |
| 44 | The departures report read the history of all 22 chain builds. No gate or driver reads the report, and L landed without one. (PINNED 2026-12-22) | W 20.9 h | Fixed and used: `fe19ac9e`, 67 s | OWNER: drop it from the close, and print the loosening changes once. |
| 45 | Any move of main, even one record file, voids a prepared merge, and nothing queues landings. | W 16.8 h, mostly row 44's runs; L 2.3 h | Open: `push-main.sh` | A landing ticket held from prepare to push. |
| 46 | Ten items of scope approved on 4 December reached the run only when it merged main on 19 December. | W 8.6 h | Open | On each full resume, show what main changed under the build's own folder. |
| 47 | Closing-review findings became units with a spec, a dispatch and pass legs each. | W 5.9 h, L 9.7 h | Partly fixed: minor findings are batched | OWNER: fix everything below a blocker in one pass from the review report. |
| 48 | Bars at the close were red on records, merge results and the host. | W 4.6 h | Partly fixed: a close now takes about 30 minutes, was 86 | Before the next close, run the legs whose files the fix touched. |
| 49 | The fast report worked 18 hours before it reached main. It waited 6.5 h for the owner, then about 7.4 h for a re-pin only the owner may run. | W 18.2 h of delay, inside row 44 | Partly fixed | OWNER: drop the console-only rule where the output is byte-identical. |
| 50 | An expired login stopped the run for 5.7 h, and a usage limit for 0.5 h more. | W 6.6 h with the restart | Open; outside the repository | A watcher outside the session that tells the owner. |
| 51 | The first prepare hung in an upgrade step. | W 2.9 h | Fixed and used: `d2061657` | None |
| 52 | L ended its turn after each fixed red and slept until the next tick. | L 1.7 h | Open | Have `--wake` print the next open item. |
| 53 | Seven builds landed on an owner override between 14 and 22 December, and each can hand its unseen reds to the next. | Not measured | Open | File the owed reds with each override, against the build that skipped the bar. |
| 54 | Slow grading after each bar, and a leak check red under load. | L 2.6 h | Fixed and used: `4f51636a`, `5302ee21` | None |

### Start

| # | Cause | Cost | State on main | Fix |
|---|---|---|---|---|
| 55 | Specs reached the run with open forks: 20 in W and 17 in L. | W 91 min, L 17 min | Open: `--check-specs` does not name them | Have it list forked and deferred specs. |
| 56 | W launched its first builder on a deferred spec, which the write gate refuses. | 8 min | Open: `--dispatch` refuses no deferred spec | Refuse it before the slow check. |

## The owner's rulings, 22 December 2026

| Rows | Ruling | Ask |
|---|---|---|
| 1 | Do not wait for the pass legs. The next unit starts at once where it shares no file with the one being checked. A red is fixed before anything builds on that unit. | 3 |
| 38 | Declined. The full bar stays once, at the end. | 10 |
| 34 | Hold a unit only for a unit it declares it depends on, or one it shares files with. The order number stops holding units. | `TOOL-dDerivedDocket-59` |
| 41 | A run may end a process itself when the process has no parent, runs this repository's own script, is past its declared limit and was started by that same run. Every kill is logged. | 13 |
| 15, 47 | A repair of a just-built unit, or a closing-review finding below a blocker, is a fix pass with a short record and no spec. A blocker still gets a unit. Scope that lands on main later joins a later build. This changes the charter's `[spec]` practice. | 17 |
| 14 | Spec in full only the units whose parents are built or being built. Later units keep a short scope. | 16 |
| 6 | Stop committing the chain packet. It is still generated. | 18 |
| 44, 49 | Keep the departures report and the re-pin. Neither may ever wait for the owner, or need a command the owner types. | 18 |
| 19 | Stop grading citations and numbers inside saved prompt logs. | 24 |
| 28 | Keep the prompt writer and repair it. It must act at once on the context it is handed, and hand on a complete prompt. | 24 |

Two consequences follow. With row 38 declined, a red that only the full bar sees still surfaces at the close.
The pass legs still run after each unit, so the quick checks are not lost.

The owner took the re-pin to be already free of the owner on main. At `dcfa927097` it is not.
`derive_caller` in the packet instrument still refuses `--repin` during a live chain run unless a person
types yes at a console. The last re-pin of that kind was recorded on 21 December, at `f22ad51b82`. The
report's own speed is fixed, and nothing in the report waits for the owner.

## The prompt writer

The agent is quick and the hand-offs around it are slow. Measured over 126 cycles in W and 117 in L:

| Step | W | L |
|---|---|---|
| Rendering the writer's work order | 1.5 h | 1.2 h |
| The main session typing that prompt into the spawn | 1.2 h | 3.0 h |
| The prompt writer working | 0.3 h, median 8 s (PINNED 2026-12-22) | 0.3 h, median 10 s |
| Rendering the next role's prompt | 0.6 h | 0.5 h |
| The main session typing that prompt into the spawn | 1.2 h | 2.7 h |

The typing time follows the prompt's length almost exactly: 3.0 seconds per 1,000 characters, correlation
0.97 to 1.00. The spawn guard causes it. It admits a spawn only when the prompt repeats the rendered task
word for word, although that task is already in a file whose hash the guard checks.

The writer also adds little, by design. Its role file tells it to compose from the driver's details and
the work order alone. Of 243 runs, 29 looked at anything else and none opened a spec with the read tool.
It refused 3 times. One of those was checked and was sound: it caught an order to edit a closed spec.

The repair has three parts. None is built.

1. **Spawn by the marker line.** The guard admits a prompt that is the marker line alone, and checks the
   file and its hash as it does now. The agent's first act is to read that file. This serves every direct
   spawn, not only the prompt writer's, and removes nearly all of the 2.4 h (W) and 5.7 h (L) of typing.
2. **The writer finishes the job.** It renders the next role's prompt itself and returns only that marker
   line. A framing the renderer refuses is corrected by the writer, not by the main session. The main
   session makes two short spawns and one render.
3. **The writer orients the prompt.** It is handed the spec, the brief and the previous agent's return by
   path, and reads them. It adds what the next role would otherwise find out for itself: the files and
   symbols to open first, each checked to exist; what changed since the spec was written; the known bug
   classes for those files. A spec line that no longer matches the tree goes back to the spec writer
   before a builder starts. It has a declared limit on calls and time.

Part 3 costs agent time and its gain is not measured. It is worth having if it cuts the hand-backs of row
9, so the first build that uses it should count them.

## Asks filed

Each open row has an ask in `BACKLOG.md` in this build's folder, by the last number of its id.

| Ask | Rows | Ask | Rows | Ask | Rows |
|---|---|---|---|---|---|
| 2 | 1, 2, 5 | 10 | 38, 48 | 18 | 6, 44, 49 |
| 3 | 1 | 11 | 39 | 19 | 46 |
| 4 | 10, 20 | 12 | 40 | 20 | 25, 26, 27, 32, 36, 55, 56 |
| 5 | 18, 21 | 13 | 8, 41 | 21 | 29 |
| 6 | 3 | 14 | 45, 53 | 22 | 50 |
| 7 | 4 | 15 | 11, 12, 13 | 23 | 36, 52 |
| 8 | 5 | 16 | 14 | 24 | 19, 28 |
| 9 | 17, 19 | 17 | 15, 47 | | |

Row 34 is `TOOL-dDerivedDocket-59`, already open. Rows 16, 22, 23, 24, 30, 35 and 37 have no ask: each is
small, spent, or waits on another row.

## What it would save

ESTIMATED with a schedule model that charges the measured step times. It predicts 319 h for W and 146 h
for L as run, against 257 h and 132 h measured, so read the ratios. It charges no rework for a red found
after the next unit has started.

| Change | W, one lane | W, two lanes | L, one lane | L, two lanes |
|---|---|---|---|---|
| As run | 319 | 272 | 146 | 109 |
| Dispatch at a tenth of its cost | 269 | 226 | 123 | 89 |
| Nobody waits on pass legs | 250 | 223 | 125 | 98 |
| Both | 200 | 174 | 103 | 77 |
| Both, and the order gate dropped | 200 | 140 | 103 | 67 |

For W, one lane with both waits gone beats two lanes with only the order gate gone, at 214 h.

## Checked and rejected

- **Agents wander before starting.** Rejected by the time to the first edit.
- **Context compactions.** About 1.6 h of pause in each build.
- **The two builds slowed each other.** Commits took 75 s on a quiet machine and 84 s beside a bar. (PINNED 2026-12-22)
- **The run waited on its timer for finished work.** It picked up finished work within seconds.
- **The closing reviews were slow.** Each round took 4 to 11 minutes, and their findings were real.
- **The agent's belief that the card routes one unit at a time.** Refuted: the order gate had refused those units.
- **The format check returned 409 turns in L.** Refuted: it was 157 in the build window.

## Windows or governance

There is no clean split, because no run on another platform exists to compare with. One process start
costs 0.04 to 0.14 s here. The slow steps started them by the hundred or thousand, and batching alone took
the departures report from about 90 minutes to one on this same machine. Governance sets how often each
step runs, and makes the build wait for it.

## Limits

- No whole dispatch and no pass-leg run has happened on this node since their repairs landed. Rows 1 and 2
  are the first thing to time on the next build. The 22 December timings are single runs beside other sessions.
- Slot hours in rows 11, 13 and 15 run from one builder start to the next and include normal overhead.
- The cause of the 18 December runner hang is not known.
- 136 commit failures have no readable reason, because their output was piped away.
- No product file was changed for this record, and no bar and no suite was started.
