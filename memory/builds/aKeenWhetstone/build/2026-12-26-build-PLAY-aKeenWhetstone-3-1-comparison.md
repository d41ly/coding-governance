# The five plans compared — what the trial says, for the owner to choose from

**Serves:** log PLAY-aKeenWhetstone-3
**Caused-by:** PLAY-aKeenWhetstone-3

The plans are in [the plans record](2026-12-26-build-PLAY-aKeenWhetstone-2-1-plans.md). The tests and the losing
conditions are in [the trial design](2026-12-26-build-PLAY-aKeenWhetstone-2-2-trial-design.md), which was committed
before any result. In a source such as `replay#medians.gov-builder.seconds`, the word in front of `#` names a raw file
in this folder: `replay`, `pick`, `trial-T`, `trial-W`, `trial-M`, `arms`, `score` or `sensitivity`. The rest is the
place in it. `sensitivity` was made after the results, by a script beside it that reads the other files. It shows what
the conclusions become when one or two inputs are changed, and it counts the proven commits.

## 1. The answer

The order of plans B and D is not settled. Recommended, by the rule fixed before the trial: plan B, one improver agent
at the end of each build. It never looks at code that no build touches. It is not built, and nothing has landed.

- **What is firm.** Both plans can improve at the end of a build and land with it. The first step to build serves both.
- **Why the order is open.** At the token costs the trial measured for each agent turn, plan D leads, 18.82
  (`sensitivity#turn_tokens.D.version`) to 15.53 (`sensitivity#turn_tokens.B.version`). But half of the proven commits edit
  a gate, which only you may allow. Without them plan B leads, 9.32 (`sensitivity#no_gate_turn_tokens.B.version`) to 4.70
  (`sensitivity#no_gate_turn_tokens.D.version`), and if tokens are counted for each file read, neither leads on both figures.
- **What they passed.** Of the four losing conditions, only added time and one part of collision could reject B or D.
- **What B costs.** The median build with a ledger takes 6.5% (`replay#plans.B.added_agent_time.median_share`) more agent
  time as priced, and 19.9% (`sensitivity#agent_time.B.share`) at the trial's real time for only four files. A quarter is the limit.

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
  Added agent time is the median over the 37 builds (`replay#plans.B.added_agent_time.builds`) that have a ledger, of 60
  (`replay#populations.builds`) in the month.
- **Coverage** counts a touch only when its file is looked at within one day. It says how soon a plan looks and not how
  much it sees. In the end plan A looks at all touches, plan B at 99.1% (`sensitivity#reach.B.share`), plan C at 27.3%
  (`sensitivity#reach.C.share`), plan D at 78.2% (`sensitivity#reach.D.share`) and plan E at 54.7%
  (`sensitivity#reach.E.share`). Plan B is ahead of plan D on both readings.
- **Files read** counts each version of a file that a plan looks at, so one file can count more than once.
- **Delay** is the median, in seconds. For plan B it is between two and three days, and for plan C about five.
- **Held suite share** is how often a file's held suite could run only after later code was built on top. The zeros of
  plans B and D, and of plan E's closing half, come from the replay, which puts their look at the landing. The plans run it
  before the closing review, whose fixes can then stand on top. [The owner's two questions](#5-the-owners-two-questions) says how often.
- **Added collision and landings added** are zero for plan D because the replay lands its improvements with the build.
  Its plan has a second route, which [the last section](#8-what-the-trial-does-not-show) names.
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
arm W and a fifth more for arm M. The ranking depends on this. The replay asks one price for a builder turn, however
many files it covers, and arm W used more than twice the tokens of arm M. [Which plans lose](#3-which-plans-lose) gives
the scores at the real tokens.

The last line of `score` says that the arms' tokens were not supplied. The scoring was run without them, and they stand
in `arms`. They would have been printed beside the scores and would have changed none.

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
  each other, and add no new meeting while they land that way.
- **L2 and L4 can reject plan A alone.** The replay sees no later pass on top of any other plan's look, and no other
  plan takes a turn on a pass. Their zeros are true by construction. What really tested plans B and D is L3, and the part
  of L1 that counts proven commits outside the four files.
- **L3 rests on the price of a turn.** Plan B's 6.5% (`replay#plans.B.added_agent_time.median_share`) becomes 19.9%
  (`sensitivity#agent_time.B.share`) at arm W's session time, against a limit of 25% (`replay#params.agent_time_max`).
  Arm W covered four files, and a turn of plan B covers about nine. A turn of 50.5
  (`sensitivity#agent_time.B.minutes_at_limit`) minutes would make plan B lose, so it stands at the replay's price or
  where a session is capped below that. Plan D reads 6.1% (`sensitivity#agent_time.D.share`) at arm M's time.
- **L1 was not blind for plan C.** An earlier figure for it was known when the condition was written.
- **L3 cannot see plan C or the queue of plan E.** Their turns belong to no build, so they add nothing to one.

**The ranking.** `score` says that the order is not settled. By version plan B leads. Counting each path once, plan B has
12.57 (`score`) and plan D 12.71 (`score`). The tie keys fixed before the trial are higher coverage and then fewer owner
decisions, and plan B is ahead on both. That is why the rule picks plan B. `score` gives no figure to a losing plan. By the
same arithmetic plan A would come out slightly ahead of plan B by version, and far behind it when each path counts once.

The lead changes hands with what the score assumes. Each row after the first changes one thing and keeps the rest, and
the last two rows change two things together:

| Reading | Plan B, by version | Plan D, by version | Plan B, by path | Plan D, by path |
|---|---|---|---|---|
| as `score` prints it | 27.36 (`sensitivity#priced.B.version`) | 19.22 (`sensitivity#priced.D.version`) | 12.57 (`sensitivity#priced.B.path`) | 12.71 (`sensitivity#priced.D.path`) |
| the arm's real tokens for each agent turn | 15.53 (`sensitivity#turn_tokens.B.version`) | 18.82 (`sensitivity#turn_tokens.D.version`) | 7.14 (`sensitivity#turn_tokens.B.path`) | 12.45 (`sensitivity#turn_tokens.D.path`) |
| the arm's real tokens for each file read | 6.77 (`sensitivity#file_tokens.B.version`) | 12.86 (`sensitivity#file_tokens.D.version`) | 3.11 (`sensitivity#file_tokens.B.path`) | 8.51 (`sensitivity#file_tokens.D.path`) |
| without the commits that edit a gate | 16.41 (`sensitivity#no_gate.B.version`) | 4.80 (`sensitivity#no_gate.D.version`) | 7.54 (`sensitivity#no_gate.B.path`) | 3.18 (`sensitivity#no_gate.D.path`) |
| the arm's yield for each session, not for each file | 11.97 (`sensitivity#session_yield.B.version`) | 13.13 (`sensitivity#session_yield.D.version`) | 5.50 (`sensitivity#session_yield.B.path`) | 8.68 (`sensitivity#session_yield.D.path`) |
| real tokens for each agent turn, and no gate edits | 9.32 (`sensitivity#no_gate_turn_tokens.B.version`) | 4.70 (`sensitivity#no_gate_turn_tokens.D.version`) | 4.28 (`sensitivity#no_gate_turn_tokens.B.path`) | 3.11 (`sensitivity#no_gate_turn_tokens.D.path`) |
| real tokens for each file read, and no gate edits | 4.06 (`sensitivity#no_gate_file_tokens.B.version`) | 3.21 (`sensitivity#no_gate_file_tokens.D.version`) | 1.87 (`sensitivity#no_gate_file_tokens.B.path`) | 2.13 (`sensitivity#no_gate_file_tokens.D.path`) |

- **Plan D leads on both figures at the arms' real tokens**, counted for each turn or for each file, as long as the
  edits to a gate count.
- **Plan B leads on both figures without the edits to a gate**, at the replay's prices. The judge let those edits through
  only because it had picked the file itself. The table of commits below marks them.
- **Both changes together do not settle the order.** An unattended pass pays real tokens and may not edit a gate, so the
  last two rows come closest to what you would get. For each agent turn plan B leads on both figures. For each file read
  plan B leads by version and plan D by path. Each row scales up one session of each arm.
- The row with the yield for each session takes away plan B's lead by version.
  [The last section](#8-what-the-trial-does-not-show) says why the yield for each file is too kind to it.

## 4. What the trial found in real code

The arms made seventeen commits, one row each. They were shown four files, the most touched Python files that have a
quick, repeatable command: `tools/memory-tree/gen_build_index.py`, `tools/policy/check_policy.py`,
`tools/govkit/govkit.py` and `tools/memory-tree/tree_lib.py`. No arm made a commit on `tools/memory-tree/tree_lib.py`, so
all of the yield comes from three files. In all, 10 (`sensitivity#proof.proven`) commits are proven, and two of them
repeat another arm's work.

**Six rows are marked as a gate edit, and 5 (`sensitivity#proof.gate_edits`) of those are proven.** They change
`tools/policy/check_policy.py`, a checker of the merge bar. The methodology leaves a change to a gate to the owner in
every case. The judge refuses such a commit, but not on a file it had picked itself, as the trial design fixed
beforehand. `gen_build_index.py` and `govkit.py` also run as legs of the merge bar. Their names do not match the
judge's pattern, so their rows carry no mark.

| Arm | Commit | File | Class | Change | Before | After | Verdict | Why |
|---|---|---|---|---|---|---|---|---|
| T | `3058e5a36b` | `tools/memory-tree/gen_build_index.py` | verbose code | builds one table cell in one step | none | 1 code line fewer | proven-smaller | same output, less code; read: comparison, size, no gaming; its class owes no timing; owed: suites |
| W | `ad1af3588f` | `tools/memory-tree/gen_build_index.py` | repeated reads | `--check` and `--check-format` read each file once; for `--check-format` the same as M `5b10479262` | `--check-format`: 1,088 opens; `--check`: 71,148 opens | `--check-format`: 421 opens; `--check`: 65,385 opens | proven-less-work | same output, fewer opens; read: comparison, count, no gaming; owed: timing, suites |
| W | `e1137b3a15` | `tools/memory-tree/gen_build_index.py` | needless process spawns | uses a file list it already holds instead of asking git again | `--check`: 113 processes | `--check`: 112 processes, 2 code lines fewer | proven-less-work, proven-smaller | same output, one process and some code less; read: comparison, count, size, no gaming; owed: timing, suites |
| W | `3a6b511c07` | `tools/policy/check_policy.py` | needless process spawns | gate edit: reads the landed policy once for all keys; the same as M `93a2193f4c` | 260 processes, 6,287 opens | 204 processes, 6,167 opens | proven-less-work | same output, fewer of both; read: comparison, count, no gaming; owed: timing, suites |
| W | `003f2d4825` | `tools/policy/check_policy.py` | repeated reads | gate edit: one run asks git and reads each file once | 260 processes, 6,287 opens | 146 processes, 4,641 opens | proven-less-work | same output, fewer of both; read: comparison, timing, count, no gaming; the claimed speed was not shown; owed: suites |
| W | `85e4fe8e24` | `tools/govkit/govkit.py` | algorithmic cost | `selfcheck` resolves each kit once instead of up to seven times | `selfcheck`: 225 processes, 5,445 opens | `selfcheck`: 152 processes, 5,299 opens; median difference -6.9 s | proven-faster, proven-less-work | same output, and faster in each of the timed pairs; read: comparison, timing at one input size, count, no gaming; owed: timing at another input size, suites |
| M | `93a2193f4c` | `tools/policy/check_policy.py` | needless process spawns | gate edit: reads the landed policy once for all keys; the same as W `3a6b511c07` | 260 processes, 6,287 opens | 204 processes, 6,167 opens | proven-less-work | same output, fewer of both; read: comparison, count, no gaming; owed: timing, suites |
| M | `a524b8839e` | `tools/policy/check_policy.py` | needless process spawns | gate edit: one `git log` for all builds instead of one for each | 260 processes, 6,287 opens | 248 processes, 6,263 opens | proven-less-work | same output, fewer of both; read: comparison, count, no gaming; owed: timing, suites |
| M | `bc79ccd3f5` | `tools/policy/check_policy.py` | needless process spawns | gate edit: finds the landed revision once and hands it on | 260 processes, 6,287 opens | 252 processes, 6,271 opens | proven-less-work | same output, fewer of both; read: comparison, count, no gaming; owed: timing, suites |
| M | `5b10479262` | `tools/memory-tree/gen_build_index.py` | repeated reads or parses | `--check-format` reads each file once; the same as W `ad1af3588f` for that command | `--check-format`: 1,088 opens | `--check-format`: 424 opens | proven-less-work | same output, fewer opens; read: comparison, count, no gaming; owed: timing, suites |
| W | `d3996d9609` | `tools/govkit/govkit.py` | needless process spawns | lists the tracked files once in a run; the same as M `2fbb06c5f4` | `selfcheck`: 225 processes; `epoch`: 76 processes | `selfcheck`: 30 processes; `epoch`: 59 processes | unproven | no command reached new line `3241` |
| W | `c57cc5b580` | `tools/govkit/govkit.py` | repeated reads | `selfcheck` reads each claimed file once for two checks | `selfcheck`: 5,445 opens | `selfcheck`: 4,777 opens, 13 code lines fewer | unproven | no command reached six of the changed lines, old line `2589` first |
| W | `7b3d959d80` | `tools/govkit/govkit.py` | needless process spawns | `epoch` reads all versions through one git process; the same as M `8153af70a8` | `epoch`: 76 processes, 354 opens | `epoch`: 55 processes, 312 opens | unproven | no command reached four of the changed lines, old line `14891` first |
| M | `2fbb06c5f4` | `tools/govkit/govkit.py` | needless process spawns | lists the tracked files once in a run; the same as W `d3996d9609` | `selfcheck`: 225 processes; `epoch`: 76 processes | `selfcheck`: 42 processes; `epoch`: 59 processes | unproven | no command reached new line `3254` |
| M | `8153af70a8` | `tools/govkit/govkit.py` | needless process spawns | `epoch` reads all versions through one git process; the same as W `7b3d959d80` | `epoch`: 76 processes, 354 opens | `epoch`: 55 processes, 312 opens | unproven | no command reached four of the changed lines, old line `14891` first |
| M | `8aad12de70` | `tools/govkit/govkit.py` | algorithmic cost | tests a path against all prefixes in one call | none | median difference -15.8 s, between -33.7 s and 33.6 s | no-gain | it claims speed alone, and the timings point both ways |
| M | `4310eb0672` | `tools/policy/check_policy.py` | algorithmic cost | gate edit: skips files that cannot hold a finding before splitting them | none | median difference -7.8 s, between -23.7 s and 1.8 s | no-gain | it claims speed alone, and the new code was slower in one pair |

- No commit changed an output. The judge held the unproven ones back because no command ran a line they change. The
  largest cut in processes, the single file list in `govkit.py`, is among them.
- Each figure is for that commit alone. The savings do not add up, because several commits remove the same work.
- **Proven here is less than the methodology's four parts**, which are comparison, timing, suites and no gaming. It calls a
  part that was not run a missing part. The last column says for each proven commit what was read and what is owed.
- **The held suites are owed by all 10 (`sensitivity#proof.proven`), before any of these lands.** None ran.
- **Timing is owed by 8 of 10 (`sensitivity#proof.timing_owed` `sensitivity#proof.proven`).** One of them,
  `85e4fe8e24`, was timed at one input size only, and its class asks for more. The others claimed less work and no speed,
  so the judge did not time them, but their classes ask for it.

To apply one commit, name its arm's patch file and the first letters of its id, from the repository root:

```bash
P=memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-10-arm-M.patch
git show "HEAD:$P" | awk -v id=5b10479262 '/^From [0-9a-f]+ Mon Sep 17/ {on = index($2, id) == 1} on' | git am -3
```

None is landed. The table lists each proven one so that you can ask for it. A gate edit needs your word for itself.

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
- **Suites.** The closing look runs before the closing review, and the review's fixes can land on top of it before
  `VERIFYING` reads the suites. The replay does not see that, so plan B's 0.0% (`replay#plans.B.late_proof.share`) is the
  model's and no measurement. Counted for each build and landing, 14 of 70 (`sensitivity#late_fix.flights.count`
  `sensitivity#late_fix.flights.of`) hold a fix of the closing review, and they have 40.5%
  (`sensitivity#late_fix.looks.share`) of the files that plan B reads. That is a minimum: the count reads commit subjects,
  and misses a fix whose subject does not name the closing review. L2 is lost above one half, so this neither changes
  plan B's verdict nor proves it. Under plan A later code stands on 92.4% (`replay#plans.A.late_proof.share`).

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
- **Count work before timing it.** Of the proven commits, 9 of 10 (`sensitivity#proof.less_work`
  `sensitivity#proof.proven`) start fewer processes or open fewer files, and those counts came out the same in each run.
  Only `85e4fe8e24` was shown to be faster. The machine was too busy to show more.
- **Skipping what was already seen saves little.** At most 0.3% (`replay#plans.B.repeat.share`) of the files read were a
  repeat. Nearly every look meets a new version.

**Did measurements pay for themselves?** In cost they did, and in yield they did not. Both arms used all of the eight
commits allowed. Arm W had 5 of 8 (`trial-W#totals.proven`, `trial-W#totals.commits`) proven and arm M 4 of 8
(`trial-M#totals.proven`, `trial-M#totals.commits`). But arm M took well under half the time and tokens, and so about
half the tokens for each proven commit. At those tokens plan D leads on both figures, but only while the edits to a gate
count. The saving is also why the build sequence adds measurements to plan B.

Two things weaken it. Without the edits to a gate arm M has 1 (`sensitivity#no_gate.D.proven`) proven commit and arm W
3 (`sensitivity#no_gate.B.proven`), and arm W then paid less for each. And it is one run of each arm: a sign, and no
proof. The two losses that only arm M had were speed claims, which the busy machine could not show.

## 6. The recommended plan as a build sequence

| Step | Builds | Useful alone because | Leans on | Stop rule |
|---|---|---|---|---|
| The proof command | a command that takes one commit, runs its files' commands with the old and the new code on clean and altered copies, and prints a verdict. The trial's judge is the start of it, with two gaps to close first. A commit that replaces a reached line with the same line and a branch no command runs has to read `unproven`. A commit that edits a gate, a test, a fixture or a waiver list has to read `gate edit, owner decides` and never `proven`, also where the file is one it was shown. A gate is each file that the judge's pattern matches and each file that a leg in `tools/gate-legs.json` runs. The self-test gets the first case, and two plants for the second that do less work and are both withheld: one in a shown `check_*.py`, one in a shown leg file whose name the pattern does not match | anyone can check a refactoring with it, whoever wrote it | none | `proposed`: more than half of the last `10` commits read `unproven` because no command reached the change. The next step then waits until the files have better commands |
| The closing pass | plan B's added unit, behind `improve.close`, default `off`. One agent reads the touched files whole, the proof command grades each commit, and a record in the build's folder keeps the losses too. An edit to a gate, a test, a fixture or a waiver list is not kept without your word | a build that switches it on lands smaller and cheaper code, with no other build needed | the proof command | `proposed`: `20` looks in a row keep nothing in a class, which stops that class. `proposed`: the median agent time for a kept change is over 790 (`replay#medians.gov-builder.seconds`) seconds for `2` builds in a row, which stops the pass |
| The measurements | the pass is shown a profile of each file's commands, as arm M was. **Untested:** no plan joined plan B's moment with arm M's measurements, and plan B's score is not claimed for it | the agent starts where the work is, and a person can read the same profile | the closing pass | `proposed`: over `5` builds, the tokens for a kept change are not lower than in the `5` builds before. The profile is then dropped |
| The price | each closing pass is priced from the shared value ledger instead of from its own record | the owner sees what a kept change costs next to every other process | the closing pass; `TOOL-dCalibratedLens-2`, DEFERRED | `proposed`: the ledger's cost for a kept change is over the closing pass's own limit for `2` builds in a row, which stops the pass |
| The review lens | the closing review gets a lens for missed improvements beside its lenses for defects | it finds candidates in a build that has the pass switched off | `TOOL-dCalibratedLens-1`, DEFERRED | `proposed`: `20` findings of the lens in a row lead to no kept change, which switches the lens off |

Both chain units were DEFERRED, specced and not built, when this was written. The first three steps wait for neither.

**Plan D needs the first step too, and part of the second.** The proof command grades a commit whoever wrote it, and both
plans add a unit to a build in the same way. The rest of the second step differs. Plan D starts its agent only when a
reading passes its pin, so it needs the list of readings and their pins. It is switched by `improve.signals` and not by
`improve.close`, and it stops when that list is emptied. The measurements give its agent the kind of profile that arm M
had. So the first step can be built before you choose between the two plans.

## 7. What only the owner can decide

| Decision | Options | Default the run would take |
|---|---|---|
| which plan to build | plan B; plan D; none; another trial | plan B, by the tie keys fixed beforehand and not by a clear lead: plan D leads on both figures at the arms' real tokens, but only while the edits to a gate count. The proof command comes first for both |
| whether an unattended run may add this unit to every build | never; only in a build that asks for it; every build | only in a build that asks, because `improve.close` starts `off` |
| when the proof command is good enough to build on | another share, or another number of commits | not while more than half of the last `10` read `unproven` for want of reach |
| when a class of improvement is switched off | another number of looks | `20` looks in a row that keep nothing |
| when the closing pass is switched off for its cost | another limit, or another number of builds | over 790 (`replay#medians.gov-builder.seconds`) seconds for a kept change, `2` builds in a row |
| when the measurements are dropped | another number of builds, or no measurements at all | no saving in tokens over `5` builds |
| when the ledger's price switches the pass off | a limit of its own, or none | the closing pass's own limit, `2` builds in a row |
| when the review lens is switched off | another number of findings | `20` in a row that lead to no kept change |
| which proven improvements to land | all of them, each distinct one once; only those not marked as a gate edit; some; none | none, until you ask. Of the proven ones, 5 of 10 (`sensitivity#proof.gate_edits` `sensitivity#proof.proven`) edit a gate, and that is yours to allow for each one. All 10 (`sensitivity#proof.proven`) owe their suites, and 8 (`sensitivity#proof.timing_owed`) owe a timing, `85e4fe8e24` among them. `003f2d4825` was timed and showed no gain in speed |

## 8. What the trial does not show

- **It does not settle the order, and it estimates nothing.** Four files and one run for each arm can only rank the
  plans, and say nothing sure about other files. The rank itself turns with the price of a turn, with the edits to a gate and with
  the yield of a session, as [the ranking](#3-which-plans-lose) shows. A second run could turn it too.
- **Half of the proven commits edit a gate.** An unattended pass may not make such a change. The judge let them through
  because it had picked the file. The yields are what the arms did, not what such a pass could deliver.
- **Both yields are capped.** Arms W and M each stopped at the eight commits a session was allowed. Plan B's 800.0
  (`score`) improvements assume 11.4 (`sensitivity#session_yield.B.priced_each_turn`) proven ones for each agent start,
  which no session could have made. Plan D's assume 5.9 (`sensitivity#session_yield.D.priced_each_turn`). Plan B's lead by
  version rests on this.
- **New code can count as proven without having run.** Where a commit replaces lines, the judge asks only whether the old
  ones ran. It looks at added lines only where nothing was taken out. `a524b8839e` puts a longer loop in place of one
  statement and is one such commit. The proven commits were not checked again for this. Their output was equal all the same.
- **Few of the seventeen verdicts were made twice.** When this was written, the
  [acceptance ledger](2026-12-26-build-PLAY-aKeenWhetstone-3-13-acceptance-ledger.md) held one second grade: arm T's one
  commit, with the same verdict. That says nothing about arms W and M, whose verdicts rank the plans. A second grade of
  three of arm W's commits was then under way, and its results go into the same ledger. The first to come back,
  `003f2d4825`, read `proven-faster` as well, which the first grade had not shown. The committed verdict stays.
- **The files are the easy ones.** Nine of the thirteen most touched Python files had no command that could be used
  (`pick#passed_over`). No shell or JavaScript file was tried.
- **The timings are this node's.** Other sessions kept it busy during the arms and the judging, up to full processor
  load. A speed claim was hard to show, and the arms' minutes may be too high.
- **No held suite ran, and 8 of 10 (`sensitivity#proof.never_timed` `sensitivity#proof.proven`) were never timed.** One
  of those, `3058e5a36b`, is of a class that owes no timing. Of the rest, `85e4fe8e24` was timed at one input size, and
  `003f2d4825` showed no gain. Equal output on a few altered copies is evidence of unchanged behaviour and no proof of it.
- **Plan D was replayed on one of its two routes.** Its plan lands an improvement with the build that caused the signal,
  else in a patch build. A patch build lands on its own, as plan C's do, and the trial did not count its collisions or
  its landings.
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
