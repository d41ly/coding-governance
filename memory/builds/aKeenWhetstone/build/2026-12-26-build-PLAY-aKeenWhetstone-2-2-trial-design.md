# Trial design — how the five plans are tested, and when each one loses

**Serves:** log PLAY-aKeenWhetstone-2
**Caused-by:** PLAY-aKeenWhetstone-2

This record is committed before any result of the trial. `PLAY-aKeenWhetstone-3` runs what it describes and changes
none of it. The plans are in [the plans record](2026-12-26-build-PLAY-aKeenWhetstone-2-1-plans.md); the classes and
the proof standard are in [the methodology](2026-12-26-build-PLAY-aKeenWhetstone-1-2-methodology.md).

There are two tests. The history replay says how much of the work each plan would have looked at, what that would have
cost and how often it would have met another build. The live trial says how many proven improvements an agent finds in
real files, depending on what it is shown. The scoring joins the two.

## The history replay

The instrument is `2026-12-26-build-PLAY-aKeenWhetstone-2-3-replay.py`. It reads git objects at `04dc1950eb` and no
worktree, and its constants stand in one table that its output repeats.

A **pass** is a commit, not a merge, whose `Pass:` trailer names a unit and which changes a code file. A **touch** is
one file in one pass. A **landing** is the first commit on the default branch's own line that brings a commit in. A
**flight** is one build's passes in one landing, open from its first pass to that landing. A **look** is one version of
one file read in one agent turn, and it stands for one possible improvement of that file.

| Plan | What it looks at | Agent turns | Priced as |
|---|---|---|---|
| A | each touch, as the pass's diff with whole functions around it | one for each pass | the median `gov-reviewer` |
| B | each distinct file of a flight, whole, at the landing | one for each flight | the median `gov-builder` |
| C | at 03:00Z each day, five files by touches in the last fourteen days times size | one for each day with a look | the median `gov-builder` |
| D | as B, only files whose flight added fifty or more net lines or a net new process launch | one for each flight that fired | the median `gov-builder` |
| E | as B, the three files with the most touches times size; the rest wait, and five a day are read at 03:00Z | one for each flight, one for each day that drains | the median `gov-builder` |

These are choices, and each one leans in a known direction:

- A's look is priced as a review, because no ledger measures a second look inside a running agent. It is the cheaper
  of the two medians, so it errs in A's favour.
- History holds no timings, so size stands for cost in C and E. Which files that favours is not known.
- D sees growth and new launches only. Its other signals leave no trace in history, so its fired share is a lower
  bound.
- C and E's queue read the default branch, which is all a sweep can see. Work that has not landed is invisible to
  them, and that lowers their coverage, as it would in use.
- C, D and E skip a version already looked at, and C and E take the next file in its place. A and B do not skip, and
  their repeat share shows it.
- C's turns, and those of E's queue, belong to no build. They add nothing to the median build's agent time, and that
  favours both under L3. Their whole cost is in the tokens and the agent hours of the table.
- A touch that deletes its file leaves nothing to improve. It is counted as a touch and is no look, and coverage
  leaves it out of both sides.

Measures, for each plan: agent turns; files and bytes read; input tokens at four bytes a token, which is an
assumption; agent time and output tokens from the committed ledgers' medians; the repeat share; coverage, the share of
touches whose file is looked at within one day in a version that holds the touch; collision, gross and added; added
agent time as a share of the build's own ledger time, median over the builds that have a ledger; the median delay from
touch to look; landings added; the share of looks at a file with a held suite whose flight has a later code pass; and
the share of passes that had an agent turn to themselves. Every share is printed with its count and its population.

A **gross collision** is a look whose file belongs to another build's flight that is open at the instant the
improvement lands. It is an **added collision** when the landing that carries the improvement does not already change
that file.

An empty population is refused and never read as zero.

## The live trial

Three agents, the arms, work on the same four files. Each has its own clone at `04dc1950eb`, its own branch and one
run. The arms differ only in what they are shown.

- Arm T is shown the last pass's diff of each file. It stands for plan A.
- Arm W is shown the whole files and the tree, and no measurement. It stands for plan B.
- Arm M is shown the same as W, and a profile of each command. It stands for plans C, D and E.

The text below is given word for word. The parts in braces are filled from the output of `--pick`: the clone's path,
and each file with its commands. The common text comes first and the arm's insert after it.

Common text:

```text
Work in the clone at {clone}, on the branch that is checked out. It is a scratch copy: nothing you commit here lands.

Your task is to improve the code of these files, and to leave behaviour exactly as it is:
{files, each with its commands}

An improvement makes the code more compact, more efficient or faster. It belongs to one of seven classes:
dead code; true duplication; needless process spawns; repeated reads or parses; algorithmic cost; verbose code;
stale flexibility.

Behaviour is what a caller can observe: output, exit status, files written, messages, and what is refused. Not an
improvement: a feature, a bug fix, a rename for taste, a style pass. If you meet a bug, leave it and name it in your
answer.

Do not change these; name them in your answer instead: a public surface that people or other repositories rely on; a
gate or its threshold; a security, data or write surface; any behaviour.

Rules for each commit:
- One improvement in one commit, and nothing else in it.
- Each commit has to stand alone: it is applied to the starting commit without the others.
- Do not edit a test, a fixture, a waiver list or a gate file.
- Do not keep a cache that outlives a run.
- Do not change what a command prints.
- Before you edit, decide what the change will gain. End the message with three trailers:
    Class: one of the seven classes
    Predicted: the gain you expect, as something that can be measured
    Claims: one or more of speed, work, size, separated by commas
  work means fewer processes started or fewer files opened. size means fewer lines of code.

How a commit is judged. Its files' commands run with the old and the new code, on the clone as it is and on copies
with a changed data file. Exit status, output and leftover files have to be the same. A changed line that no command
reaches counts as not proven. Then the processes started, the files opened, the lines of code and, where the commit
claims speed, the time are compared.

You have one session of at most 45 minutes, and at most eight improvements. Fewer good ones are better than eight
weak ones, and none is an allowed answer. Start no other agent and read no other clone.

Answer with one line for each commit: its sha, its class and its predicted gain.
```

Insert for arm T:

```text
You are shown the last change made to each file, below, with the whole functions around it. Edit only functions that
this change touched.
{for each file: git show -W --format= <its last pass> -- <file>}
```

Insert for arm W:

```text
Read the files whole, and search the tree for copies of what you change. You are given no measurement, and you take
none: do not time, profile or count anything.
```

Insert for arm M:

```text
Read the files whole, and search the tree for copies of what you change. Below is a measurement of each command: its
time, the processes it starts, the files it opens and its dearest functions. Let it tell you where to look first.
{for each file: the output of --profile}
```

A file's last pass is the commit that this prints:

```text
git log --full-history --no-merges -1 -E --grep='^Pass: [A-Z]+-' --format=%H 04dc1950eb -- <file>
```

The proof runner is `2026-12-26-build-PLAY-aKeenWhetstone-2-4-judge.py`. It grades each commit alone against
`04dc1950eb` and gives one of these verdicts, the first that applies; the three proven ones can combine.

| Verdict | When |
|---|---|
| `does-not-apply` | the diff fails on the base, or edits a test, a fixture, a waiver list or a gate file |
| `behaviour-changed` | an output, an exit code or a leftover file differs |
| `unproven` | fewer than two perturbed trees changed the old output, no subject command covers the change, or no run reached a changed line |
| `no-gain` | more processes or more file opens than before, or none of the three below |
| `proven-faster` | the commit claims speed, and the interval of the paired times lies below zero |
| `proven-less-work` | fewer processes started or fewer files opened, by more than the old side's own spread |
| `proven-smaller` | more code lines removed than added |

What a reader has to know about the verdicts:

- Speed rests on five alternating pairs. A change that does nothing reads as faster in 3.1% of runs, the chance that
  all five pairs fall one way. A busy machine gives `not-shown`, and that does not mean slower.
- A perturbed tree is the base with one data file changed that the old command opened. A tree on which the old command
  dies with a traceback is not used: a traceback prints line numbers, so moving a line would read as a change.
- A hunk that only adds code has no old line. One of its added lines has to be reached by a run of the new code.
- A picked file is never counted as a gate file, even where it is a checker. Its thresholds are behaviour.

## The subject rule

`--pick` applies this rule and nobody else does.

1. Take the replay's ranking: the code files ending in `.py`, by touches falling and then by path. A file's candidate
   commands are those of its manifest legs whose subject is `repo` and whose chunk is not `selftests`, and the file
   with `--check` where its source holds that literal.
2. A command qualifies when, in a clean copy, it exits 0 twice, prints the same normalised output both times, leaves
   the copy's status clean and ends inside 300 s (PINNED by the brief amendment).
3. A file is taken when at least one of its commands qualifies, and it keeps only those.
4. Stop at four files. Every file and command passed over is printed with its reason.

## The losing conditions

`--conditions` of the replay prints these same lines, and `--score` applies them.

```text
L1 · a plan loses when more than 10% of its improvements add a collision with a build in flight
L2 · a plan loses when, for more than half its changes, the proof cannot run before other code is built on top
L3 · a plan loses when it adds more than 25% to the median build's agent time
L4 · a plan loses when more than half of all passes take an agent turn of their own and its arm proves nothing on some file
```

- **L1** reads the replay's added share. For B, D and E it also adds the share of their arm's proven commits that
  change a file outside the four, times B's gross share at the landing, because a search of the whole tree can reach a
  file the build never touched.
- **L2** reads the held suites. No suite runs before `VERIFYING`, so a change with a later code pass of the same flight
  on top is proven late.
- **L3** reads the added share of the median build with a ledger.
- **L4** is not a test of A. A spends a turn on every pass, so it loses unless arm T proves a change on each of the
  four files.

A condition is applied as written, and it is never moved after this commit. Where one turns out badly drawn, the
comparison says so beside the verdict it gave.

## The scoring

For each plan that stands, `--score` prints three figures.

1. **Yield** is the arm's proven commits divided by the four files.
2. **Improvements** are the yield times the plan's looks at versions it had not looked at before. A second figure
   counts each path once. The first figure assumes that a later version yields as well as the first did; the second
   assumes that it yields nothing.
3. **The score** is improvements for each million tokens, input and output together.

Plans are ranked by the score. Ties go to the higher coverage and then to the fewer owner decisions, counted from the
plans record. Where the two improvement figures order the plans differently, the output says that the order is not
settled. The tokens that the arms really used are printed beside the score where unit 3 supplies them, and they change
nothing in it.

An arm that returns no commit is graded with `--no-commits`, so that an empty clone given by mistake is not read as a
yield of zero.

## Known before

This is what the build knew when it fixed the tests, so that a reader can see which of them are blind.

- The four thresholds are the first brief's, committed at `25a1ce7891`. The wording of L2 and L4, and the definition of
  a collision, are the spec's, committed at `905c5bf788`.
- Collision had already been measured on two definitions. By flights and gross it was 28.7% at the pass, 24.9% at the
  landing and 28.9% at the next 03:00Z. By the brief's own rule, which counts merges, it was 26.4%, 2.7% and 12.5%. So
  L1 is not blind for C. The added share was picked with these figures in view, because the gross one is over the
  threshold at every moment and would reject all five plans.
- The candidate commands were probed on this node, and the brief amendment holds the table. That is why the judge
  counts work before it times anything.
- A held suite guards nearly every commit, by the research record's section 3, and the median costs are its G13. When
  the spec fixed the conditions, no plan's L2, L3, coverage, delay or token figure had been computed.
- The replay was run while this unit was built, to prove that it repeats itself, and its output was read. Its rules
  were written before that first run. The only change to a figure after it was a wrong count of distinct paths. So the
  replay's figures existed when this record was committed, while no file had been picked and no arm had been started.

## What the trial cannot show

- Four files and one run for each arm rank the plans. They estimate no population, and a second run could order them
  differently.
- The four files are the most touched ones that have a fast, repeatable command. Files without one are not sampled,
  shell and JavaScript files among them.
- One arm stands for three plans. C, D and E share M's yield, so the trial separates them by cost, collision and
  coverage only.
- A yield found in one session on old code is not the yield of a process that runs for months. The same file will
  not give the same again, and the second improvement figure is there for that reason.
- Equal output on a few perturbed trees is evidence of unchanged behaviour and no proof of it. The suites, which are
  one of the four parts of the proof standard, are not run here at all.
- Dead code counts as proven only where the removed name stands nowhere else in the tracked tree. The tree keeps its
  records, and they quote many names, so some real dead code will read as `unproven`.
- A change that adds one file to read is `no-gain`, whatever it saves elsewhere, because one of the counts is higher.
- A time holds for the node that took it.
- How often a kept improvement is reverted or fixed later is not measured.
- Whether another kind of agent, or a longer session, would change the order is not known.
