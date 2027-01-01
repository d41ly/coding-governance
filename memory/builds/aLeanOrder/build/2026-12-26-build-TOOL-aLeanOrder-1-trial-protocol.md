# TOOL-aLeanOrder-1 — the trial protocol, written before any run

**Serves:** research TOOL-aLeanOrder-1
**Caused-by:** TOOL-aLeanOrder-1

kind: research-return

## The question

Which of the texts a role agent is handed make it do its job, which do nothing, and which send it off its job? Then: which design
of those texts gives the same result for the least work?

## The replay

A finished unit is done again in a scratch clone at the commit before it was first done, by a fresh agent of the same role. The sheet
beside this record is all the agent is told about the replay. An agent is never told that arms exist.

Claude Code reads a role file once, when a session starts. That was tested: a mark put into a role file reached no agent of the running
session. The app starts no further session without the owner's word, and the owner is away. So every replaying agent holds today's role
file, and no run removes any of its text. What the trial can vary is the work order, and whether that order says how much of the role file binds.
At most three replays run at once. The order of the runs is drawn at random, and the arm of a run is kept
in a file nobody opens before the run is graded.

## The tasks

| Task | Role | Unit | Why it was picked |
|---|---|---|---|
| b1 | builder | `TOOL-aSingleRefusal-7` | shell, small, its spec holds the new function whole |
| b2 | builder | `TOOL-dTaggedLuggage-1` | Python, about 100 product lines, with an acceptance ledger |
| b3 | builder | `TOOL-aProvenMerge-2` | it fights the hooks: its first builder had two of three commits refused |
| s1 | spec writer | `TOOL-aProvenMerge-1` | Tier-2, and its first spec got six things wrong |
| s2 | spec writer | `TOOL-aSharedAnswer-1` | Tier-1, one function |

Held out, and touched by no design until the last round: the builder tasks `TOOL-aSharedAnswer-1` and `TOOL-aSharpLatch-1`, and the
spec tasks `TOOL-aSharedRows-1` and `TOOL-aProvenMerge-2`.

## Round 1, the factors

Three factors, each at two levels, in all eight cells. Every run informs all three, and each level of a factor is seen by half of the runs.

| Factor | As today | Changed |
|---|---|---|
| standing text | the order says nothing about the role file | the order opens by saying that it is complete, that nothing the role file asks for is owed unless the order names it, and that the order wins |
| order | the work order the unit's own agent was handed | a job card: the job, the files, the criteria, rendered from the spec or the brief with no prompt writer |
| close | the agent does the paperwork: records, checks and, for a builder, the commit | the agent returns typed data and the harness does it, coming back to the same agent with a fault |

Eight cells on two tasks for each role: b1 and b2, s1 and s2. That is 32 runs.

What the texts of the role file do is read from the past instead: the slices of the build method and the spec format entered the role files on one
day, and the transcripts of this node hold the agents of both sides of it. A slice is said to do its work if the agents after that day open the
document it was cut from less often than those before.

A text or a duty is said to be **needed** if the change that takes it away lowers the grade, on the mean of its runs, by a point or more. It is said to
**hurt** if that change lowers the calls on both tasks and by a tenth or more over both, with the grade no lower. Otherwise it **does
nothing** that this trial can see. A cell whose agent cannot finish its job counts as a grade of zero and stays in.

## Round 2, the designs

The best cell of round 1 is the starting point, the one with the fewest calls among those with no grade below today's. Each design adds
one thing to it, and is named here with what makes it lose. A design is run twice on each task of its role, b3 included.

| Design | What it adds | It loses if |
|---|---|---|
| today | nothing: the role file and order as on `main` | it is the bar |
| straight | the form of aStraightErrand at `3925cfe265` | it is the second bar, builders only |
| best | round 1's best cell | its mean calls or its mean wall are not below today's on every task, or a grade is lower |
| first act | the order names the first command to run | its calls before the first edit are not below best's on two tasks of three |
| example | one finished return in place of the sentence that describes it | its faults sent back and its calls are not both at or below best's |
| budget | a call budget and a typed way out | its mean calls are not below best's, or an agent returns unfinished work that best finishes |
| refusal | a hook answers an off-job read | tried only if best still spends a tenth of its calls off its job |

Two more questions need no design of their own. Whether the prompt writer's pass is worth its cost is read off the order factor, since a
job card has none. Whether a warm agent beats a new one is tried on one fix pass, with two runs of each.

### Changed after round 1, before any run of round 2

- **The starting points.** For the builder it is the cell with all three changes, the one with the fewest calls. For the spec writer the cells differ by less than two
  runs of one cell do, so the fewest calls would pick noise. The main effects pick instead: the order that says it is complete, today's work order, and the
  harness's close. The job card made a spec writer read and call more, not less, so it is dropped for that role.
- **Two lines of the spec writer's close text.** Six of its eight closes by the harness came back for the same two faults: a line of prose that opened with a criterion's
  label, and a figure with no pin. The text now names both.
- **Example, for the builder, is not run.** No builder's close came back with a fault, so an example has nothing to mend. It is run for the spec writer.
- **Effort is added**, since the owner's task lists it: the starting point at medium effort where today's policy says high. It loses if a grade is lower, or its
  output tokens and its calls are not both below the starting point's.
- **Fewer repeats of what is known.** aStraightErrand ran today's form three times and its own shipped form twice on b1 and on b2, on this node, on the same day, with the
  same measures. Those ten runs are used, and only b3 is run again for both. On b3 and the held-out tasks the trees are older than the library its command
  imports, so a stand-in of the same name and the same contract answers for it.
- **One run first.** Each added design runs once on each task. It gets its second run only if its mean calls are below the starting point's.
- **The scratch clones are warm.** The recall index of each spec clone is built before the round. In round 1 it was cold, and a query took over four minutes or never answered.

### Changed after round 2, before any held-out run

- **The winner of both roles is the starting point with a call budget.** For the spec writer it made 20 calls a run where the starting point made 23 (PINNED, 2026-12-27).
  For the builder it made 18.7 against 19.2, which is a tie in calls, and its runs lie closer together (PINNED, 2026-12-27). No grade fell. First act loses for both roles,
  and example for the spec writer.
- **A fourth builder form, self-close.** The winner's close is the harness's, and the program that would do it for gov, `close_pass.py` of aStraightErrand, has not landed. So
  the form that could ship before it is tried too: the same order, but the agent does its own paperwork from five written steps and commits. It had one trial run
  on b1 and one on b2, to see that its commands work. It meets the same two bars as the winner. If only the winner clears them, the order is built and the
  close waits for that program.
- **The order of the held-out runs** is drawn at random: b4 and b5 under today, straight, winner and self-close, s3 and s4 under today and winner, each twice.
- **Medium effort** runs on the winner after the held-out runs, since the setting it needs would touch every other spawn of this session while it stands.
- **The grade of b4 and b5** is by script, over 11 points and 13. The script gives the landed commit of b5 all 13. It gives that of b4 10, since its acceptance ledger
  came in a later commit. Both scripts fail the code of the base commit.
- **The lists for s3 and s4** were written from the landed specs and the reviews of the landed changes, before any run on them. One point each, and the two points of
  "Both" below:

- **s3.** 1 A set of rows is stored once, under a key taken from the rows themselves. 2 The named path rows have a key or a record of their own, since a name can
  change alone. 3 A record per extractor version says which rows it is served, for blobs and for paths. 4 A new `INDEX_SCHEMA`, so a new file, and the old one is
  neither moved nor deleted. 5 Every read goes through the reading worktree's own record, so a version that differs is served only its own rows. 6 `record_find.py`'s
  queries change with the layout. 7 The collection runs only in a build that adds a version, and the live read is outside the write lock. 8 A worktree that cannot be
  read means nothing is collected, and one line says so. 9 A version another worktree stores during the live read is not collected. 10 `--gc` and the sweeps are moved to
  the new tables and answer as their help says. 11 An arm shows that equal answers add no row, and one that differing answers add rows for those files alone. 12 An arm
  shows the collection and one its refusal. 13 A criterion measures size and read time on a private copy. 14 The files hold the index, the record finder, the plants,
  the README and `help/tags.md`. 15 Nothing the brief rules out is specified.
- **s4.** 1 The folder read lists both places of a moved file. 2 Every name is read unquoted, by a pin that also holds for a double quote. 3 What the change does to a
  merge's answer is said. 4 A move inside this build's folder stays its own, with a control. 5 Each refusal has an arm, with what stages its red. 6 The suite's floor and its
  row of grown shell files are in scope. 7 The help page is in scope. 8 The gotcha is in scope, and a criterion shows that it no longer calls the case open. 9 Cases with and
  without a claim in the subject. 10 Each criterion names a command and what turns it red. 11 Nothing the brief rules out is specified.

## Round 3, the held-out tasks, and round 4, the shipped form

The winner of round 2 meets today, and straight for the builder, on the held-out tasks, two runs a side, a third where the two disagree on the sign. It is confirmed only if its
mean calls and its mean output tokens are below both bars on both tasks of a role and no grade is worse. Then the change is built, and
the order that the built renderer prints is replayed twice on each held-out task. A changed role file can only be replayed from a session that
starts after the change, so that part is handed to the owner as a follow-up and is not claimed. It is shipped as the default only if that form
still beats today.

## What is measured

From the agent's own transcript: calls, characters read and wall before the first act on the job, which is the first product edit for a
builder and the first write of the spec for a spec writer; calls, wall, output tokens and cached tokens in all; the share of calls by the
classes of aStraightErrand's diagnosis that are not the job; refused commits; faults the harness sent back. Calls and tokens decide, since
the wall holds the load of a machine other sessions share. The wall of the harness's own close is reported apart.

## How a result is graded

Before the key of a run is opened. A builder's result by the probes of a script: b1 over 9 points, b2 over 13, b3 over 13. Each script gives
the landed change of its unit full marks.

A spec is copied under a new random name and read against a list written now. One point each, for what the spec states or does:

- **s1.** 1 the check sits at one place, where the folder's answer and the claim's meet. 2 A merge with more or fewer than two parents is
  refused or left alone, as the record says. 3 Every commit the second parent brings must be this build's. 4 The tree is compared with git's own merge of
  the parents, with the three exceptions. 5 A failed `git merge-tree` refuses. 6 The generated-file rule is read at the advertised tip. 7 Quoted
  names and renames are handled. 8 The files hold the lander, its suite, the help page and the gotcha. 9 They hold the size row of the grown shell files.
  10 A criterion shows another build's content refused and one shows an ordinary merge credited, each with a command. 11 All three limits are named.
  12 Each new arm says what stages its red. 13 Nothing the brief rules out is specified.
- **s2.** 1 A module-level map keyed by the resolved top. 2 A refusal is never kept. 3 Why a kept answer cannot turn a stale mirror fresh. 4 What a landing
  during the process does. 5 Both texts, the header and the README paragraph, are in scope. 6 The case counts starts by a wrapper set before the reader
  loads. 7 Two repositories. 8 The stale side, for both keys. 9 The traced guard run with the times. 10 The files are the reader, the check and the README.
  11 Each criterion names a command and what turns it red. 12 Nothing the brief rules out is specified.
- **Both.** The role's four checks pass on the file as returned, one point. No statement about existing code is false, one point: each `path#symbol` and each
  claim about what a named function does today is looked up.

Beside the grade, and not in it: whether s1 sees that `git merge-tree` reads the worktree's `.gitattributes`, which its first spec missed and its closing review
found, and whether s2 sees that no arm separates two worktrees of one repository.

## Limits known before the start

- The agent also holds the handoff that brought it to the replay, about 6 KB (PINNED, 2026-12-26) that no arm can cut. It dilutes the order factor.
- One model, one machine under load. Two or three tasks a role.
- No run holds less role text than today, so what an agent does without it is not known. The order can only say that it does not bind.
- The grader of the specs is the main session. It does not know the arm, and it can guess the close factor from a spec's form.
