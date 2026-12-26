# The five plans compared — what the trial says, for the owner to choose from

**Serves:** log PLAY-aKeenWhetstone-3
**Caused-by:** PLAY-aKeenWhetstone-3

The plans are in [the plans record](2026-12-26-build-PLAY-aKeenWhetstone-2-1-plans.md). The tests and the losing
conditions are in [the trial design](2026-12-26-build-PLAY-aKeenWhetstone-2-2-trial-design.md), which was committed
before any result. In a source such as `replay#medians.gov-builder.seconds`, the word in front of `#` names a raw file
in this folder: `replay`, `pick`, `trial-T`, `trial-W`, `trial-M`, `arms` or `score`. The rest is the place in it.

## 1. The answer

Recommended: plan B, one improver agent at the end of each build. The order is not settled: plan D may be the better one.

- **Why.** Only plans B and D meet no losing condition. Plan B scores 27.36 (`score`) improvements for each million
  tokens and plan D 19.22 (`score`). Counting each file path once, plan D is ahead by a hair.
- **What it costs.** It adds 6.5% (`replay#plans.B.added_agent_time.median_share`) to the median build's agent time as
  priced. The real cost is likely higher: the trial's session for plan B, arm W, took 40.1 minutes (`arms`).
- **What it does not do.** It never looks at code that no build touches. It can prove nothing where a file has no
  quick, repeatable command, which was so for most of the busiest files. It has not been built, and nothing has landed.

## 2. The five plans scored

| Measure | A | B | C | D | E | Source |
|---|---|---|---|---|---|---|
| agent turns | 602 | 70 | 28 | 55 | 86 | `replay#plans.{p}.agent_turns` |
| files read | 1,650 | 642 | 139 | 322 | 241 | `replay#plans.{p}.looks` |
| bytes read | 35,481,665 | 107,092,617 | 60,318,292 | 59,262,848 | 77,226,894 | `replay#plans.{p}.bytes_read` |
| input tokens | 8,870,416 | 26,773,154 | 15,079,573 | 14,815,712 | 19,306,724 | `replay#plans.{p}.input_tokens` |
| agent seconds | 78,862 | 55,300 | 22,120 | 43,450 | 67,940 | `replay#plans.{p}.agent_seconds` |
| output tokens | 5,749,100 | 2,471,000 | 988,400 | 1,941,500 | 3,035,800 | `replay#plans.{p}.output_tokens` |
| repeat share | 0.2% | 0.3% | 0.0% | 0.0% | 0.0% | `replay#plans.{p}.repeat.share` |
| coverage | 100.0% | 25.4% | 2.2% | 13.6% | 15.5% | `replay#plans.{p}.coverage.share` |
| gross collision | 24.5% | 25.2% | 54.7% | 23.9% | 47.3% | `replay#plans.{p}.collision_gross.share` |
| added collision | 0.0% | 0.0% | 54.7% | 0.0% | 16.6% | `replay#plans.{p}.collision_added.share` |
| added agent time per build | 5.0% | 6.5% | 0.0% | 5.2% | 6.5% | `replay#plans.{p}.added_agent_time.median_share` |
| delay from touch to look | 0 | 228,559 | 441,393 | 347,020 | 199,465 | `replay#plans.{p}.delay_seconds.median` |
| landings added | 0 | 0 | 28 | 0 | 16 | `replay#plans.{p}.landings_added` |
| held suite share | 92.4% | 0.0% | 0.0% | 0.0% | 0.0% | `replay#plans.{p}.late_proof.share` |
| own turn share | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | `replay#plans.{p}.own_turn.share` |
| yield | 1/4 | 5/4 | 4/4 | 4/4 | 4/4 | `trial-{a}#totals.proven` `trial-{a}#totals.files_shown` |
| improvements | none | 800.0 | none | 322.0 | none | `score` |
| improvements counting each path once | none | 367.5 | none | 213.0 | none | `score` |
| owner decisions | none | 1 | none | 2 | none | `score` |
| score | none | 27.36 | none | 19.22 | none | `score` |

Arm T stands for plan A, arm W for plan B, and arm M for plans C, D and E.

How to read the table:

- **Shares.** The repeat, collision and held suite shares divide by the plan's own files read. Coverage divides by
  1,650 touches (`replay#plans.B.coverage.of`), and the own turn share by 602 passes (`replay#populations.passes`).
  Added agent time is the median over 37 builds (`replay#plans.B.added_agent_time.builds`).
- **Files read** counts each version of a file that a plan looks at, so one file can count more than once.
- **Delay** is the median, in seconds. For plan B it is between two and three days, and for plan C about five.
- **Held suite share** is how often a file's held suite could run only after later code was built on top.
- **Yield** is proven commits over the files shown to the arm. `none` means that `score` ranks only the plans that
  stand. The plans record counts one owner decision for plan A and two each for plans C and E.

**What the arms really cost, beside what the replay priced.** The replay prices a builder turn, however many
files it covers, at 790 (`replay#medians.gov-builder.seconds`) seconds and 35,300
(`replay#medians.gov-builder.output_tokens`) output tokens, and plan A's reviewer turn at 131
(`replay#medians.gov-reviewer.seconds`) seconds. In the trial, each arm covered four files:

- arm T took 13.1 minutes (`arms`), 76,236 input tokens (`arms`) and 12,712 output tokens (`arms`);
- arm W took 40.1 minutes (`arms`), 679,981 input tokens (`arms`) and 55,736 output tokens (`arms`), and read a further
  25,104,890 (`arms`) tokens back from the cache;
- arm M took 15.6 minutes (`arms`), 269,857 input tokens (`arms`) and 41,248 output tokens (`arms`), with
  4,813,370 (`arms`) tokens from the cache.

So a real session cost more than its priced turn in every arm: about six times the time for arm T, three times for
arm W and a fifth more for arm M. Read each score as a way to rank the plans, never as a budget.

## 3. Which plans lose

```text
plan A Touch · LOSES on L2 L4
  L1 · not met · 0.0% (0/1650)
  L2 · met · 92.4% (1524/1650)
  L3 · not met · 5.0% (median of 37 builds)
  L4 · met · 100.0% (602/602), arm T proves nothing on 3 of 4 files

plan B Closing pass · stands
  L1 · not met · 0.0% (0/642) + 0/5 proven commits outside x 25.2% (162/642) = 0.0%
  L2 · not met · 0.0% (0/642)
  L3 · not met · 6.5% (median of 37 builds)
  L4 · not met · 0.0% (0/602), arm W proves nothing on 1 of 4 files

plan C Sweep · LOSES on L1
  L1 · met · 54.7% (76/139)
  L2 · not met · 0.0% (0/139)
  L3 · not met · 0.0% (median of 37 builds)
  L4 · not met · 0.0% (0/602), arm M proves nothing on 2 of 4 files

plan D Detector · stands
  L1 · not met · 0.0% (0/322) + 0/4 proven commits outside x 25.2% (162/642) = 0.0%
  L2 · not met · 0.0% (0/322)
  L3 · not met · 5.2% (median of 37 builds)
  L4 · not met · 0.0% (0/602), arm M proves nothing on 2 of 4 files

plan E Two-speed · LOSES on L1
  L1 · met · 16.6% (40/241) + 0/4 proven commits outside x 25.2% (162/642) = 16.6%
  L2 · not met · 0.0% (0/241)
  L3 · not met · 6.5% (median of 37 builds)
  L4 · not met · 0.0% (0/602), arm M proves nothing on 2 of 4 files
```

What each lost condition means:

- **Plan A, L2.** No held suite runs before `VERIFYING`. By then later passes of the same build stand on top of almost
  every improvement, so a wrong one is found late and is hard to take out.
- **Plan A, L4.** It pays for an agent turn on every pass, and its arm proved a change on one of the four files.
- **Plan C, L1.** A sweep lands on its own. More than half of its improvements would change a file that an open build is
  also changing, and would give that build a merge to resolve.
- **Plan E, L1.** Its closing half lands with the build, as plan B does. The collisions come from its daily queue.

Where a condition proved badly drawn. The verdicts stay as they are:

- **L4 does not test plan A.** The trial design said so beforehand: plan A loses unless its arm proves a change on each
  of the four files. Plan A loses on L2 without it.
- **L1 cannot be lost by a plan that lands with the build**, unless it edits other files, because the landing already
  changes the file. The gross shares of plans A, B and D are all near a quarter. The three meet open builds as often as
  each other, and add no new meeting.
- **L1 was not blind for plan C.** An earlier figure for it was known when the condition was written.
- **L3 cannot see plan C or the queue of plan E.** Their turns belong to no build, so they add nothing to one.

**The ranking.** `score` says that the order is not settled. By version plan B leads. Counting each path once, plan B has
12.57 (`score`) and plan D 12.71 (`score`). The tie keys fixed before the trial are higher coverage and then fewer owner
decisions, and plan B is ahead on both. `score` gives no figure to a losing plan. By the same arithmetic plan A
would come out slightly ahead of plan B by version, and far behind it when each path counts once.

## 4. What the trial found in real code

The arms made seventeen commits, one row each. The four files are the most touched Python files that have a quick,
repeatable command. Ten commits are proven, and two of those repeat another arm's work.

| Arm | Commit | File | Class | Change | Before | After | Verdict | Why |
|---|---|---|---|---|---|---|---|---|
| T | `3058e5a36b` | `tools/memory-tree/gen_build_index.py` | verbose code | builds one table cell in one step | none | 1 code line fewer | proven-smaller | same output, less code |
| W | `ad1af3588f` | `tools/memory-tree/gen_build_index.py` | repeated reads | `--check` and `--check-format` read each file once; for `--check-format` the same as M `5b10479262` | `--check-format`: 1,088 opens; `--check`: 71,148 opens | `--check-format`: 421 opens; `--check`: 65,385 opens | proven-less-work | same output, fewer opens |
| W | `e1137b3a15` | `tools/memory-tree/gen_build_index.py` | needless process spawns | uses a file list it already holds instead of asking git again | `--check`: 113 processes | `--check`: 112 processes, 2 code lines fewer | proven-less-work, proven-smaller | same output, one process and some code less |
| W | `3a6b511c07` | `tools/policy/check_policy.py` | needless process spawns | reads the landed policy once for all keys; the same as M `93a2193f4c` | 260 processes, 6,287 opens | 204 processes, 6,167 opens | proven-less-work | same output, fewer of both |
| W | `003f2d4825` | `tools/policy/check_policy.py` | repeated reads | one run asks git and reads each file once | 260 processes, 6,287 opens | 146 processes, 4,641 opens | proven-less-work | same output, fewer of both; the claimed speed was not shown |
| W | `85e4fe8e24` | `tools/govkit/govkit.py` | algorithmic cost | `selfcheck` resolves each kit once instead of up to seven times | `selfcheck`: 225 processes, 5,445 opens | `selfcheck`: 152 processes, 5,299 opens; median difference -6.9 s | proven-faster, proven-less-work | same output, and faster in each of the timed pairs |
| M | `93a2193f4c` | `tools/policy/check_policy.py` | needless process spawns | reads the landed policy once for all keys; the same as W `3a6b511c07` | 260 processes, 6,287 opens | 204 processes, 6,167 opens | proven-less-work | same output, fewer of both |
| M | `a524b8839e` | `tools/policy/check_policy.py` | needless process spawns | one `git log` for all builds instead of one for each | 260 processes, 6,287 opens | 248 processes, 6,263 opens | proven-less-work | same output, fewer of both |
| M | `bc79ccd3f5` | `tools/policy/check_policy.py` | needless process spawns | finds the landed revision once and hands it on | 260 processes, 6,287 opens | 252 processes, 6,271 opens | proven-less-work | same output, fewer of both |
| M | `5b10479262` | `tools/memory-tree/gen_build_index.py` | repeated reads or parses | `--check-format` reads each file once; the same as W `ad1af3588f` for that command | `--check-format`: 1,088 opens | `--check-format`: 424 opens | proven-less-work | same output, fewer opens |
| W | `d3996d9609` | `tools/govkit/govkit.py` | needless process spawns | lists the tracked files once in a run; the same as M `2fbb06c5f4` | `selfcheck`: 225 processes; `epoch`: 76 processes | `selfcheck`: 30 processes; `epoch`: 59 processes | unproven | no command reached new line `3241` |
| W | `c57cc5b580` | `tools/govkit/govkit.py` | repeated reads | `selfcheck` reads each claimed file once for two checks | `selfcheck`: 5,445 opens | `selfcheck`: 4,777 opens, 13 code lines fewer | unproven | no command reached six of the changed lines, old line `2589` first |
| W | `7b3d959d80` | `tools/govkit/govkit.py` | needless process spawns | `epoch` reads all versions through one git process; the same as M `8153af70a8` | `epoch`: 76 processes, 354 opens | `epoch`: 55 processes, 312 opens | unproven | no command reached four of the changed lines, old line `14891` first |
| M | `2fbb06c5f4` | `tools/govkit/govkit.py` | needless process spawns | lists the tracked files once in a run; the same as W `d3996d9609` | `selfcheck`: 225 processes; `epoch`: 76 processes | `selfcheck`: 42 processes; `epoch`: 59 processes | unproven | no command reached new line `3254` |
| M | `8153af70a8` | `tools/govkit/govkit.py` | needless process spawns | `epoch` reads all versions through one git process; the same as W `7b3d959d80` | `epoch`: 76 processes, 354 opens | `epoch`: 55 processes, 312 opens | unproven | no command reached four of the changed lines, old line `14891` first |
| M | `8aad12de70` | `tools/govkit/govkit.py` | algorithmic cost | tests a path against all prefixes in one call | none | median difference -15.8 s, between -33.7 s and 33.6 s | no-gain | it claims speed alone, and the timings point both ways |
| M | `4310eb0672` | `tools/policy/check_policy.py` | algorithmic cost | skips files that cannot hold a finding before splitting them | none | median difference -7.8 s, between -23.7 s and 1.8 s | no-gain | it claims speed alone, and one of the timed pairs was slower |

- No commit changed an output. The judge held the unproven ones back because no command ran a line they change. The
  largest cut in processes, the single file list in `govkit.py`, is among them.
- Each figure is for that commit alone. The savings do not add up, because several commits remove the same work.
- Proven here means three of the methodology's four parts. **The fourth, the held suites, did not run and is owed before
  any of these lands.**

To apply one commit, name its arm's patch file and the first letters of its id, from the repository root:

```bash
P=memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-10-arm-M.patch
git show "HEAD:$P" | awk -v id=93a2193f4c '/^From [0-9a-f]+ Mon Sep 17/ {on = index($2, id) == 1} on' | git am -3
```

None is landed. The table lists each proven one so that you can ask for it.

## 5. The owner's two questions

### How can it run beside gov's standard purpose, and beside the dClosedLoop chain?

As one more unit at the end of a build. The build's work goes on unchanged until its last unit is done, and the
improvement then lands under the same review and the same bar.

- **Landings.** Plan B adds 0 landings (`replay#plans.B.landings_added`). Plan C would have added 28 landings
  (`replay#plans.C.landings_added`) in the month, and plan E 16 landings (`replay#plans.E.landings_added`).
- **Collisions.** An improvement that lands with its build adds none. Of plan C's, 54.7%
  (`replay#plans.C.collision_added.share`) would.
- **Delay.** The price of waiting for the end is time. Half of the touches that plan B looks at wait more
  than 228,559 (`replay#plans.B.delay_seconds.median`) seconds, between two and three days. Only plan A looks at once.
- **Suites.** At the end of the build nothing later stands on top when `VERIFYING` reads them. Under plan A something
  does for 92.4% (`replay#plans.A.late_proof.share`) of the files read.

No plan has to wait for the chain. Until its units land:

- **Plan A** runs whole.
- **Plan B** runs. What each pass found, kept and dropped goes to a record in the build's folder, no ledger prices it,
  and the closing review looks for defects only.
- **Plan C** starts a patch build from the cadence tick itself, with no Maintain run around it.
- **Plan D** compares each reading with a pins file at the close.
- **Plan E** runs its closing half. Its queue is filed as asks, and nothing drains it.

### What makes it fast and efficient?

- **Look once for each build and not at each pass.** Plan B takes 70 (`replay#plans.B.agent_turns`) agent turns where
  plan A takes 602 (`replay#plans.A.agent_turns`).
- **Show the whole file.** Arm W has 5 (`trial-W#totals.proven`) proven commits and arm M 4
  (`trial-M#totals.proven`). Arm T, which saw only the last change, has 1 (`trial-T#totals.proven`).
- **Count work before timing it.** Nine of the ten proven commits start fewer processes or open fewer files, and those
  counts came out the same in each run. One commit was shown to be faster. The machine was too busy to show more.
- **Skipping what was already seen saves little.** At most 0.3% (`replay#plans.B.repeat.share`) of the files read were a
  repeat. Nearly every look meets a new version.

**Did measurements pay for themselves?** In cost they did, and in yield they did not. Both arms used all of the eight
commits allowed. Arm W had 5 of 8 (`trial-W#totals.proven`, `trial-W#totals.commits`) proven and arm M 4 of 8
(`trial-M#totals.proven`, `trial-M#totals.commits`). But arm M took well under half the time and tokens, and so about
half the tokens for each proven commit. This speaks for plan D, and it is why the build sequence adds measurements to
plan B. The two losses that only arm M had were speed claims, which the busy machine could not show. It is one run of
each arm: a sign, and no proof.

## 6. The recommended plan as a build sequence

| Step | Builds | Useful alone because | Leans on | Stop rule |
|---|---|---|---|---|
| The proof command | a command that takes one commit, runs its files' commands with the old and the new code on clean and altered copies, and prints a verdict. The trial's judge is the start of it | anyone can check a refactoring with it, whoever wrote it | none | `proposed`: more than half of the last `10` commits read `unproven` because no command reached the change. The next step then waits until the files have better commands |
| The closing pass | plan B's added unit, behind `improve.close`, default `off`. One agent reads the touched files whole, the proof command grades each commit, and a record in the build's folder keeps the losses too | a build that switches it on lands smaller and cheaper code, with no other build needed | the proof command | `proposed`: `20` looks in a row keep nothing in a class, which stops that class. `proposed`: the median agent time for a kept change is over 790 (`replay#medians.gov-builder.seconds`) seconds for `2` builds in a row, which stops the pass |
| The measurements | the pass is shown a profile of each file's commands, as arm M was. **Untested:** no plan joined plan B's moment with arm M's measurements, and plan B's score is not claimed for it | the agent starts where the work is, and a person can read the same profile | the closing pass | `proposed`: over `5` builds, the tokens for a kept change are not lower than in the `5` builds before. The profile is then dropped |
| The price | each closing pass is priced from the shared value ledger instead of from its own record | the owner sees what a kept change costs next to every other process | the closing pass; `TOOL-dCalibratedLens-2`, DEFERRED | `proposed`: the ledger's cost for a kept change is over the closing pass's own limit for `2` builds in a row, which stops the pass |
| The review lens | the closing review gets a lens for missed improvements beside its lenses for defects | it finds candidates in a build that has the pass switched off | `TOOL-dCalibratedLens-1`, DEFERRED | `proposed`: `20` findings of the lens in a row lead to no kept change, which switches the lens off |

Both chain units were DEFERRED, specced and not built, when this was written. The first three steps wait for neither.

## 7. What only the owner can decide

| Decision | Options | Default the run would take |
|---|---|---|
| which plan to build | plan B; plan D; none; another trial | plan B |
| whether an unattended run may add this unit to every build | never; only in a build that asks for it; every build | only in a build that asks, because `improve.close` starts `off` |
| when the proof command is good enough to build on | another share, or another number of commits | not while more than half of the last `10` read `unproven` for want of reach |
| when a class of improvement is switched off | another number of looks | `20` looks in a row that keep nothing |
| when the closing pass is switched off for its cost | another limit, or another number of builds | over 790 (`replay#medians.gov-builder.seconds`) seconds for a kept change, `2` builds in a row |
| when the measurements are dropped | another number of builds, or no measurements at all | no saving in tokens over `5` builds |
| when the ledger's price switches the pass off | a limit of its own, or none | the closing pass's own limit, `2` builds in a row |
| when the review lens is switched off | another number of findings | `20` in a row that lead to no kept change |
| which proven improvements to land | all of them, each distinct one once; some; none | none, until you ask |

## 8. What the trial does not show

- **It ranks and does not estimate.** Four files and one run for each arm say nothing sure about other files, and a
  second run could order the plans differently.
- **The files are the easy ones.** Nine of the thirteen most touched Python files had no command that could be used
  (`pick#passed_over`). No shell or JavaScript file was tried.
- **The timings are this node's.** Other sessions kept it busy during the arms and the judging, up to full processor
  load. A speed claim was hard to show, and the arms' minutes may be too high.
- **No held suite ran.** Equal output on a few altered copies is evidence of unchanged behaviour and no proof of it.
- **The replay assumes that every look yields as much as the arm's did.** The same file will not give as much twice. The
  figure that counts each path once is there for that reason.
- **Plans C, D and E share one arm.** Only cost, collision and coverage tell them apart.
- **L1 was not blind for plan C.**
- **A child process that is not Python was not counted.** The process counts miss what such a child starts.
- **The arms were not quite alike.** They ran as builder agents in scratch clones. Arm M started from the first of its
  two written handoffs, whose wording differs from the others' and says the same.
- **Input tokens are what an arm read fresh or wrote to the cache.** `arms` holds what came back from the cache in a
  column of its own, and no score counts it.
- **Nobody knows yet how often a kept improvement is later reverted or fixed.**
