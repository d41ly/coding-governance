# PLAY-aKeenWhetstone-2 — the five plans, their losing conditions and the two instruments

**Status:** CLOSED · rev-2 · 2026-12-27 · node a · Tier-2 · base 04dc1950 · streams playbook · records-only · order 2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-26-build-PLAY-aKeenWhetstone-1-1-research.md](../build/2026-12-26-build-PLAY-aKeenWhetstone-1-1-research.md) | research | PLAY-aKeenWhetstone-1 |
| [2026-12-26-build-PLAY-aKeenWhetstone-1-agent-ledger.md](../build/2026-12-26-build-PLAY-aKeenWhetstone-1-agent-ledger.md) | log | PLAY-aKeenWhetstone-1 PLAY-aKeenWhetstone-3 |
| [2026-12-26-build-PLAY-aKeenWhetstone-1-role-metrics.tsv](../build/2026-12-26-build-PLAY-aKeenWhetstone-1-role-metrics.tsv) | log | PLAY-aKeenWhetstone-1 PLAY-aKeenWhetstone-3 |
| [2026-12-26-build-PLAY-aKeenWhetstone-2-1-plans.md](../build/2026-12-26-build-PLAY-aKeenWhetstone-2-1-plans.md) | log | — |
| [2026-12-26-build-PLAY-aKeenWhetstone-2-2-trial-design.md](../build/2026-12-26-build-PLAY-aKeenWhetstone-2-2-trial-design.md) | log | — |
| [2026-12-26-build-PLAY-aKeenWhetstone-2-3-replay.py](../build/2026-12-26-build-PLAY-aKeenWhetstone-2-3-replay.py) | log | — |
| [2026-12-26-build-PLAY-aKeenWhetstone-2-4-judge.py](../build/2026-12-26-build-PLAY-aKeenWhetstone-2-4-judge.py) | log | — |
| [2026-12-26-build-PLAY-aKeenWhetstone-2-5-acceptance-ledger.md](../build/2026-12-26-build-PLAY-aKeenWhetstone-2-5-acceptance-ledger.md) | log | — |
| [2026-12-26-build-PLAY-aKeenWhetstone-2-deviation-2.md](../build/2026-12-26-build-PLAY-aKeenWhetstone-2-deviation-2.md) | deviation | — |
| [2026-12-26-build-PLAY-aKeenWhetstone-2-deviation-3.md](../build/2026-12-26-build-PLAY-aKeenWhetstone-2-deviation-3.md) | deviation | — |
| [2026-12-26-build-PLAY-aKeenWhetstone-2-deviation-4.md](../build/2026-12-26-build-PLAY-aKeenWhetstone-2-deviation-4.md) | deviation | — |
| [2026-12-26-build-PLAY-aKeenWhetstone-2-deviation-5.md](../build/2026-12-26-build-PLAY-aKeenWhetstone-2-deviation-5.md) | deviation | — |
| [2026-12-26-build-PLAY-aKeenWhetstone-2-deviation-9.md](../build/2026-12-26-build-PLAY-aKeenWhetstone-2-deviation-9.md) | deviation | — |
| [2026-12-26-prompt-PLAY-aKeenWhetstone-1-brief.md](../prompts/2026-12-26-prompt-PLAY-aKeenWhetstone-1-brief.md) | research | PLAY-aKeenWhetstone-1 |
| [2026-12-26-prompt-PLAY-aKeenWhetstone-2-1-prompt-writer.md](../prompts/2026-12-26-prompt-PLAY-aKeenWhetstone-2-1-prompt-writer.md) | log | — |
| [2026-12-26-prompt-PLAY-aKeenWhetstone-2-2-builder.md](../prompts/2026-12-26-prompt-PLAY-aKeenWhetstone-2-2-builder.md) | log | — |
| [2026-12-26-prompt-PLAY-aKeenWhetstone-2-spec-brief-amendment.md](../prompts/2026-12-26-prompt-PLAY-aKeenWhetstone-2-spec-brief-amendment.md) | research | — |
| [2026-12-26-prompt-PLAY-aKeenWhetstone-2-spec-brief.md](../prompts/2026-12-26-prompt-PLAY-aKeenWhetstone-2-spec-brief.md) | research | — |
| [2026-12-27-prompt-PLAY-aKeenWhetstone-3-fold.md](../prompts/2026-12-27-prompt-PLAY-aKeenWhetstone-3-fold.md) | research | PLAY-aKeenWhetstone-1 PLAY-aKeenWhetstone-3 |
| [2026-12-26-review-PLAY-aKeenWhetstone-1-diff-review-round1.md](../reviews/2026-12-26-review-PLAY-aKeenWhetstone-1-diff-review-round1.md) | diff-review | PLAY-aKeenWhetstone-1 PLAY-aKeenWhetstone-3 |
| [2026-12-26-review-PLAY-aKeenWhetstone-1-diff-review-round2.md](../reviews/2026-12-26-review-PLAY-aKeenWhetstone-1-diff-review-round2.md) | diff-review | PLAY-aKeenWhetstone-1 PLAY-aKeenWhetstone-3 |

<!-- /gen:spec-records -->

## 1. Goal

State five plans for running the methodology inside gov on one common form, and fix the tests, the
scoring and each losing condition in a commit older than any result. Two kept instruments make the
trial re-runnable: one replays gov's history, the other proves or rejects one improvement.

## 2. Scope (IN)

- **S1** — The plans record: five plans, the same fields in the same order, no advocacy. Observed by
  AC1.
- **S2** — The trial design: the tests, the arms and their verbatim instructions, the subject rule,
  the losing conditions, the scoring, what was known before, and what the trial cannot show. Observed
  by AC2 and AC3.
- **S3** — The replay instrument: every measure of §4 for each plan from one pinned revision and
  window, the same bytes on each run. Observed by AC4 and AC5.
- **S4** — The scoring as code, `--score`, so the rule that judges the results is committed before
  them. Observed by AC5 and AC6.
- **S5** — The proof runner: one commit graded alone against the base for behaviour, reach, work,
  speed and size. Observed by AC7 and AC8.
- **S6** — The subject pick and the profile arm M is shown, both by command. Observed by AC9.
- **S7** — The unit writes four files and nothing else. Observed by AC10.

## 3. Non-goals (OUT)

- No result. The unit commits no replay output, no pick and no verdict; a figure from a check run stays
  in the scratchpad.
- No arm is started and no improvement is made. The main loop does that after this unit commits.
- No winner is named, and no sentence argues for a plan.
- No kit, hook, gate leg, role, policy key or cadence row. A plan names the keys it would add.
- No suite, no gate and no general benchmark tool. The instruments serve this trial.
- No edit to the research record or to a dClosedLoop chain spec.

### Edges

- **consumes-from** `PLAY-aKeenWhetstone-1` — the class names, the proof standard, the authority
  boundary and the cost model; without them the plans and the judge would each define their own.
- **hands-off** `PLAY-aKeenWhetstone-3` — running both instruments and the three arms, committing the
  raw output, and writing the comparison.
- **consumes-from** external — the history, the gate manifest and the agent ledgers at `04dc1950eb`.

## 4. Design

### The plans record

One `## Plan <letter> — <name>` section per plan, A to E, each a two-column table with these fifteen
Field cells in this order: Trigger, Actor, Inputs, Budget, Proof, Proof runs at, Landing route, Seam,
Chain builds, Until they land, Policy keys, Owner decides first, Keeps P19, Keeps P28, Switched off
by. A cell with nothing to say holds `none`. Owner decisions are separated by `;`, because the score
counts them. Above the plans stand the class names and the proof standard, pointed at in unit 1's
record. The table fixes what the plans differ in; the builder writes the full cells from it.

| Field | A Touch | B Closing pass | C Sweep | D Detector | E Two-speed |
|---|---|---|---|---|---|
| Trigger | each unit pass that edits code | the last unit is terminal, before the closing review | a leased daily period | a command signal over its pin | a command at each touch; one agent pass at the close |
| Actor | the builder, over the functions it edited | one improver agent | one improver agent | an agent, only when a signal fires | a command, then one improver |
| Budget | one improvement commit a pass | one agent start a build | one start a day, five files | one start a fired build | one start a build, three files; the queue five files a day |
| Landing route | with the build | with the build, under its closing review and its one bar | patch builds | with the build that caused it, else a patch build | the close with the build, the queue as patch builds |
| Seam | the builder's unit pass, M6 | an M2 ADD unit before the closing review, M8 | an `[[adapter]]` row at `point.cadence-items`, run by `tools/runtime/cadence.py` | the pass legs and `tools/run-gates/measure_legs.py` | the pass legs, B's added unit, the build's `BACKLOG.md`, C's row |
| Chain builds | none | dCalibratedLens units 1 and 2 | dTendedCadence units 1, 2 and 3 | dTendedCadence units 4, 14 and 15 | dCalibratedLens unit 2, dTendedCadence units 1 to 3 |
| Until they land | runs whole | its yields go to a record in the build folder | the tick starts a patch build itself | a command at the close compares with a pins file | the close half runs; the queue is filed asks |
| Policy keys, all under `improve.` | touch | close | cadence, sweep files | signals, pins | close, close files, cadence, queue files |
| Owner decides first | a pass may hold a second code commit | an unattended run may add this unit to every build | a cadence may open patch builds that change code; its daily spend | the pins; which signals may start an agent | an unattended run may add this unit to every build; the queue's daily spend |

Every plan's on-off key defaults to off, and off means no command and no agent runs. P19 is kept
because an improvement is made inside a still-open unit (A) or is a new unit with its own micro-spec
(the others). P28 is kept because each attaches at a point a core layer declares, and a build lands
unchanged without it. Names and behaviour of a chain unit are quoted from its spec, and each such cell
says that the unit is DEFERRED at the base.

For plans B and D, Proof runs at is the added unit's own pass, except Suites, which are read at
`VERIFYING`, with the closing review's fixes, and any pass after them, on top. Both plans run the added
unit before the closing review, and M8 repairs that review's findings in a later pass. The two cells of the
committed plans record say `with no later pass of the build on top`. That record keeps its bytes, and
deviation 9 is its correction.

### The history replay

`2026-12-26-build-PLAY-aKeenWhetstone-2-3-replay.py`, standard library only. It reads git objects at
the revision and never the worktree. With no argument it prints one JSON object, then a line `---`,
then one table with a row per plan. `--json` prints the object alone; `--conditions` prints the
condition lines below; `--score <replay.json> <trial-T.json> <trial-W.json> <trial-M.json>` prints the
verdicts and the ranking; `--selftest` runs the plants.

**Population.** All constants sit in one `PARAMS` table that the JSON repeats.

- Revision `04dc1950eb`; the window is 2026-11-26T00:00:00Z up to 2026-12-26T00:00:00Z, compared in
  Python with each commit's committer time. Git's `--since` is not used: given a bare date it takes
  the current time of day, so the prototype's counts moved between two runs an hour apart.
- Code files are under `tools/`, `skills/` or `.githooks/`, end in `.py`, `.js` or `.sh`, and do not
  match `selftest`, `.test.`, `fixture` or `test_`. Renames are off.
- A **pass** is a non-merge commit whose `Pass:` trailer names a unit and which changes a code file. A
  **touch** is one file in one pass, with the blob the pass left.
- A **landing** is the first-parent commit of the revision that first brings a commit in:
  `git rev-list <m> --not <m>^1` for each one. A **flight** is one build's passes in one landing. It
  is open from its first pass to its landing.

PINNED, measured 2026-12-26 at `04dc1950eb` with those rules: 602 passes, 1658 touches, 297 files,
60 builds and 70 flights in 54 landings that carry code. The held-suite and ledger populations are printed
with their own counts; 37 of the 60 builds have a committed agent ledger.

**What each plan looks at.** A look is one file version read by one agent turn. Each look stands for
one possible improvement of that file.

| Plan | Looks | Agent turns | Priced as |
|---|---|---|---|
| A | each touch; bytes are the pass's function-context diff of the file, `git show -W` | one a pass | `gov-reviewer` median |
| B | each distinct file of a flight, whole, at its last pass, read at the landing | one a flight | `gov-builder` median |
| C | at 03:00Z each day, the five files with the highest touches in the last 14 days times size | one a day with a look | `gov-builder` median |
| D | as B, for files whose flight added 50 or more net lines or a net new process launch | one a flight that fired | `gov-builder` median |
| E | as B for the three files with the most touches times size; the rest are queued and five a day are read at 03:00Z, largest first | one a flight, one a drained day | `gov-builder` median |

C, D and E skip a version already looked at; A and B do not, and the repeat share shows it. History
holds no timings, so size stands for cost in C and E, and D's fired share is a lower bound. A's look
is priced as a review because no ledger measures a second look in a running agent. That is the cheaper
of the two medians, so it errs in A's favour. The design states each of these choices and its direction.

A touch that deletes its file leaves no version to read or improve. It is counted among the touches, is a
look of no plan, and is left out of coverage on both sides. The JSON prints how many there are, as
`deleting_touches`.

**Measures, per plan:** agent turns; files and bytes read; input tokens at four bytes a token (an
assumption, printed); agent seconds and output tokens from the ledgers' median by role; repeat share;
coverage, the share of the touches that leave a file whose file is looked at, at that version or a
later one, within one day; collision, gross and added; added agent time per build as a share of the build's own ledger
time, median over the builds that have a ledger; median delay from touch to look; landings added; the
share of touches with a held suite whose proof must wait behind a later code pass of the same flight;
and the share of passes that had an agent turn to themselves.

- **Gross collision.** The look's file belongs to another build's flight that is open at the instant
  the improvement lands. A, B, D and E's close land with the flight. C and E's queue land at the look.
- **Added collision.** Gross, and the landing that carries the improvement does not already change that
  file. F1 gives the reason for scoring this one.
- **Held suite.** A leg of `tools/gate-legs.json` in the `selftests` chunk whose guard covers the file
  and whose script holds `check_suite_grant`.

The JSON also holds `ranking`: each code file ending `.py` with its touches and its candidate commands.
Those are the commands of its manifest legs whose subject is `repo` and whose chunk is not `selftests`,
and the file with `--check` where its source holds that literal. Order is touches falling, then path.
No wall time taken today enters the replay; its agent times come from the committed ledgers.

An empty population of any kind is `REFUSING` and exit 2, never a zero.

### Losing conditions

`--conditions` prints these four lines, and the trial design holds the same bytes.

```text
L1 · a plan loses when more than 10% of its improvements add a collision with a build in flight
L2 · a plan loses when, for more than half its changes, the proof cannot run before other code is built on top
L3 · a plan loses when it adds more than 25% to the median build's agent time
L4 · a plan loses when more than half of all passes take an agent turn of their own and its arm proves nothing on some file
```

- **L1** is the replay's added share. For B, D and E it also adds the share of the arm's proven commits
  that change a file outside the four subjects, times the gross share at landing, because the whole-tree
  search can reach a file the build never touched.
- **L2** is the held-suite measure. No suite runs before `VERIFYING`, so a change with later passes on
  top is proven late. The replay places the look of B and D at the landing and sees no pass on top of it,
  so their zero held-suite share comes from the model and is no measurement.
- **L4** is not a test of A. A spends a turn on every pass, so it loses unless arm T proves a change on
  each of the four files. The design says so in those words.

A condition is applied as written and is never moved after this unit commits.

### Scoring

For each plan that stands, `--score` prints three figures. Arm T stands for A, W for B, and M for C, D
and E.

- **Yield** is the arm's proven commits divided by the four files.
- **Improvements** are yield times the plan's looks at versions not looked at before. A second figure
  counts each path once. The first assumes that a later version yields as well as the first did.
- **The score** is improvements per million tokens, input and output together.

Ties, and then the next keys, are coverage and then fewer owner decisions, counted from the plans
record. Where the two improvement figures order the plans differently, the output says that the order
is not settled. It prints beside the score the tokens the arms really used, where unit 3 supplies them.

The design says in its own words that four files and one run per arm rank the plans and estimate no
population.

**Known before.** The design has a section with that title. It lists what this build had measured before
it fixed the conditions, so a reader can see which test is blind:

- The four thresholds are the brief's, committed at `25a1ce7891`.
- Collision was already measured, on two definitions. By flights, gross: 28.7% at the pass, 24.9% at
  the landing and 28.9% at the next 03:00Z. By the brief's merges: 26.4%, 2.7% and 12.5%. So L1 is not
  blind for C.
- The candidate commands were probed on this node, and the brief amendment holds the table. It is why
  the judge counts work before it times anything.
- A held suite guards nearly every commit (the research record's section 3), and the medians are its
  G13. No plan's L2, L3, coverage, delay or token figure had been computed.

### The live trial

The three arms work on the same four files, each in its own clone at `04dc1950eb`. The design holds the
instruction text verbatim: one common text and one insert per arm. The common text gives the class
names, the authority boundary, one improvement per commit, and the bans. Each commit carries three
trailers: `Class:`, `Predicted:` and `Claims:`, the last holding one or more of `speed`, `work` and
`size`. The bans are a test, fixture, waiver list or gate edited; a cache that outlives a run; and
output changed. The cap is the same for each arm: one agent, 45 minutes and eight improvements.

| Arm | Insert |
|---|---|
| T | the last pass's diff of each file; edit only functions that diff changed |
| W | the whole files and the tree; no measurement |
| M | the whole files, the tree and `--profile` output for each file |

**Subject rule.** Walk `ranking` in order. In a clean clone a command qualifies when it exits 0 twice,
prints the same normalised output both times, leaves the clone's status clean and ends inside
300 s (PINNED by the brief amendment). A file is taken when at least one of its commands qualifies, and it keeps
only those. Stop at four. `--pick` applies the rule and prints each file and command passed over with
its reason.

### The proof runner

`2026-12-26-build-PLAY-aKeenWhetstone-2-4-judge.py`, standard library only.

| Verb | Does |
|---|---|
| `--pick <replay.json> --clone <dir> --work <dir>` | the subject rule, as JSON; `--list` prints the candidates and runs nothing |
| `--profile <path> --clone <dir> --work <dir>` | for each command: wall and child processor time, the two work counts, and the 25 dearest functions by `cProfile` |
| `--grade <pick.json> --arm <T, W or M> --clone <dir> --base <sha> --work <dir>` | one JSON object, the arm's verdicts |
| `--selftest` | the plants |

The clone is read and never written. The judge works in copies it makes under `--work`, which the
caller sets to a short path outside the repository. An **observer**, a `sitecustomize` module on
`PYTHONPATH`, is loaded by the command and by each Python child. Its audit hook counts processes started
and files opened and lists the files, and `sys.monitoring` records the lines run. It writes to the run's
own directory, outside the copy. For each commit of base..HEAD:

1. **Apply.** The commit's own diff is applied to a copy of the base, uncommitted, so both sides have the
   same HEAD. A checker that reads committed text of the edited file therefore sees old text.
2. **Behaviour.** Each command of each changed subject runs old and new on the base tree and on at
   least three perturbed trees. Exit code, stdout and stderr must be equal after the normaliser, and the
   run may leave no new file in the copy. The old side runs once per tree and its output is kept for
   every later commit and arm.
3. **Perturbations.** They are made from the tracked files the old command opened that are not code. From
   a fixed seed one is deleted, cut to half, given a doubled line, given two swapped lines or given one
   changed digit. The search stops at three trees of which two changed the old command's output, or at
   twelve tries. A tree on which the old command prints a traceback counts as a try and is not used for the
   comparison, and the count of such trees is printed as unfit. A traceback prints line numbers and source
   text, which the normaliser does not hold, so a commit that only moves a line would read as
   `behaviour-changed`.
4. **Reach.** A changed or removed old code line counts as proven only when an old run reached it, or
   when it belongs to a removed definition whose name stands nowhere else in the tracked tree.
   A hunk that adds code and removes none counts as reached when a run of the new code executed one of its
   added lines. A file that is not Python counts as reached when a run opened it, and a shell or JavaScript
   file never does.
5. **Work.** Three observed runs a side on the base tree give the two counts. A count is lower when the
   lowest old reading less the highest new one is above the old side's own spread and above zero. It is
   higher by the same rule turned round.
6. **Speed.** Only for a commit whose `Claims:` holds `speed`. Old and new run alternately in fresh
   processes with no observer, the order flipped each pair, five pairs on the subject's slowest command.
   The reading is the median of new minus old, with a 95% interval from 10000 bootstrap resamples at a
   fixed seed. It is `faster` when the interval lies below zero and `not-shown` in every other case; the
   word slower is never used. Sampling stops once one pair has gone each way, since no interval from five
   pairs can then clear zero.
7. **Size.** Code lines removed less added, by `tokenize`, with comments, blanks and docstrings apart.

With five pairs, a change that does nothing reads as faster in 3.1% of runs, the chance that all five
fall one way. The design states it. Each run gets an empty temp directory and writes no bytecode, so
nothing cached by one run serves the next. The normaliser is one declared list: durations, the copy's
path and the run's temp path. The JSON repeats it.

The first verdict that applies is given, and the three proven ones combine:

| Verdict | When |
|---|---|
| `does-not-apply` | the diff fails on the base, or edits a test, fixture, waiver list or gate file |
| `behaviour-changed` | an output, an exit code or a left-over file differs; the first differing line is kept |
| `unproven` | fewer than two trees changed the old output, no subject command covers the change, or a changed line was not reached |
| `no-gain` | a work count is higher, or none of the three below holds |
| `proven-faster` | the speed reading is `faster` |
| `proven-less-work` | a work count is lower |
| `proven-smaller` | size is positive |

Per commit the JSON holds the sha, trailers, files, functions changed, commands, verdict, reason, reach,
trees tried, unfit and changed, both counts of every run, each pair, the median, the interval and the size. The
totals hold files shown, commits and proven commits, with the node's name. A graded commit is stored
under `--work` by base, commit and script digest, so a stopped run goes on.

Not seen, and written in the docstring: a child that is not Python is neither counted nor followed; a
command that counts its own source reads as changed; and a time holds for this node only.

### Inventory

| Name | Cell that grades it |
|---|---|
| `read_passes`, `derive_flights`, `derive_looks`, `measure_plan`, `check_conditions`, `render_table` | `py.function` |
| `run_command`, `build_perturbations`, `measure_reach`, `measure_work`, `measure_pairs`, `measure_size`, `derive_verdict` | `py.function` |
| the four file names | the recording-name grammar of hygiene check 5 |

Both scripts open with the two binding lines as comments, `**Serves:** log PLAY-aKeenWhetstone-2` and
`**Caused-by:** PLAY-aKeenWhetstone-2`, and the two records carry them under the title. Text reads and
writes name `encoding="utf-8"`, and stdout is set to it.

### Files touched (estimate)

- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-2-1-plans.md`
- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-2-2-trial-design.md`
- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-2-3-replay.py`
- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-2-4-judge.py`

### Bug classes

- `ab-arm-never-did-the-work` — a side that fails early is the fast side; speed is read only after
  equal output.
- `rate-quoted-without-its-denominator` — every share is printed with its count and its population.
- `vacuous-selector-empty-population` — a renamed trailer or path would replay nothing and score zero.
- `a-merge-of-the-default-branch-read-as-additions` — the brief's collision rule read the default
  branch's own files as a build's work.
- `fixture-passes-by-finding-nothing` — a plant that changes nothing proves nothing.

### Alternatives rejected

- Committing the patch in the copy. HEAD would differ between the sides, and a checker that grades
  commits would red on the new side alone.
- One shared module for both scripts. They share a few lines of git reading, and dated names do not
  import.
- Replaying the touched kits' suites as the proof. They are held, and the mandate runs none.

## 5. Production-readiness checklist

- security — the judge runs agent-written code from a local clone, under the same user as the arms that
  wrote it; it opens no connection and pushes nothing.
- perf / scale — the replay takes minutes. A graded commit costs six or more new runs of each command,
  and up to ten more where it claims speed; the kept old outputs, the early stop and the stored verdicts bound it.
- error / empty / loading states — an empty population, a missing trial file or a dirty clone is
  `REFUSING` and exit 2. A timed-out command ends its process tree and reads as `behaviour-changed`.
- observability — every JSON holds its parameters, populations and reasons.
- risks — the priced role of plan A and the constant yield are assumptions that can move the order; both
  are printed with their direction.
- testing — each script's `--selftest`, and one real commit graded in AC8.
- migration — N/A — nothing reads these files today.
- user docs — N/A — nothing a user runs changes.

## 6. Acceptance criteria

`REPLAY` and `JUDGE` stand for `python` and the script's path under §4 Files touched, run from the
repository root. `PLANS` and `DESIGN` stand for the two records. Scratch files go to the run's
scratchpad, and a clone to a short folder under `%TEMP%`.

- **AC1** — When `grep -c "^| <field> |" PLANS` runs for each of the fifteen field names, it prints 5
  each time, and `grep -niE "winner|recommend|best plan" PLANS` prints nothing.
  Red when: a plan lacks a field, or the record argues for a plan.
- **AC2** — When each line of `REPLAY --conditions` is searched for with `grep -cF` in `DESIGN`, each is
  found once.
  Red when: the condition a reader sees is not the one the score applies.
- **AC3** — When `grep -nE "^## " DESIGN` runs, it lists a section each for the history replay, the live
  trial, the subject rule, the losing conditions, the scoring, what was known before and what the trial
  cannot show, and `grep -c "stands for" DESIGN` is at least 3.
  Red when: a part is left for unit 3 to decide after it has seen results.
- **AC4** — When `REPLAY` runs twice with `TZ=UTC` and then `TZ=Asia/Tokyo`, `cmp` finds the two outputs
  equal, and the JSON's passes, touches, files, builds and flights are the five figures §4 pins.
  Red when: the window or an order depends on the clock, the zone or a set's order.
  cost: minutes for each run. figure: PINNED in §4 at the named revision.
- **AC5** — When `REPLAY --selftest` runs, it builds a small repository, prints one line per plant and
  exits 0. The plants move each measure of §4 for at least one plan, apart from each other, and include
  a build whose own landing is no collision, a flight that merged the default branch before landing and
  still is one, a condition met and one missed for each of L1 to L4, and an emptied window that is
  refused.
  Red when: a counter cannot move, or a build collides with itself.
- **AC6** — When `REPLAY --score` is given a trial file that does not exist, it prints `REFUSING` with
  that path and exits 2.
  Red when: a missing arm scores as a yield of zero.
- **AC7** — When `JUDGE --selftest` runs, it prints one line per plant and exits 0. The plants are a
  slower change, a faster one, one that starts fewer processes, one that starts more, a behaviour
  change, an edit that does nothing, a smaller one, a changed line no command reaches, a cache left for
  the next run, a diff that does not apply and a command no perturbation moves. Each gets the verdict §4
  gives it, and the slower one's speed reads `not-shown`. The timing plants use fixed durations, so
  noise cannot fail them.
  Red when: any plant is graded as something else.
- **AC8** — When a clone at `04dc1950eb` holds two commits on `tools/memory-tree/gen_build_index.py`, one
  that edits a comment and one that alters a line its format check prints, and `JUDGE --grade` runs over
  a pick that names that file and that command, the first is not proven anything and the second reads
  `behaviour-changed` with the differing line.
  Red when: the real run does not reach what the self-test reaches.
  fixture: the clone and the pick file are made by the pass. cost: minutes; the command took 0.7 s.
- **AC9** — When `JUDGE --pick <replay.json> --list` runs over AC4's JSON, it prints at least four
  candidates in falling order of touches, each with a command, and starts none.
  Red when: the manifest join finds no command, or a file can be chosen by hand.
- **AC10** — When `git show --stat --format=%s <pass commit>` runs, it lists the four files of §4, the
  unit's deviation records, and two files the pre-commit hook renders and stages: the build README and this
  spec, each moved only inside its generated regions and the README's generated record count. It lists no
  other path.
  Red when: a result, a pick or product code is committed with the design.

## 7. Gates

`memory hygiene` · `recall floor` · `recall floor arms` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `writing practice (records and units)`

The close runs these. The unit adds and moves no gate arm; both instruments carry their own
`--selftest`, which AC5 and AC7 observe directly.

## 8. Open questions

- **F1 — What counts as a collision in L1?** The brief counts a later merge whose base predates the
  landing and whose side touches the file. Measured at the revision, 247 of its 441 hits at the pass
  are the pass's own landing, and at the landing it sees 20 of the 162 cases in which another build's
  flight held the file. A build that merges the default branch before it lands moves its base past the
  improvement and drops out.
  - (a) Flights, both figures printed, L1 on the added one. It charges a plan with what the plan adds.
    A plan that lands with the build scores zero on that build's own files.
  - (b) Flights, L1 on the gross figure. Every landing moment measured so far is over 10%, so L1 would
    reject all five plans and choose nothing.
  - (c) The brief's merges. Simple, and wrong in both directions as measured.

  Recommendation: (a). The figures were known when it was picked, and the design says so.
  RESOLVED (agent, 2026-12-26, delegated): (a), the threshold unchanged.
  options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18
- **F2 — May the judge give a verdict the two briefs do not list?** Equal output proves nothing about a
  line no run reached.
  - (a) Add `unproven`, which counts as not proven.
  - (b) Keep the briefs' verdicts and print the reach beside them. An untested change could then read as
    proven.

  Recommendation: (a).
  RESOLVED (agent, 2026-12-26, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F3 — How are the brief's second and fourth conditions read, so that a replay can count them?** The
  brief says "its proof cannot run at the moment it changes code" and "an agent start for more than half
  of all touches that yield nothing".
  - (a) L2 and L4 as §4 words them. A suite runs for no plan at the instant of the edit, so L2 asks
    whether other code lands on top first. L4 counts a turn of a running builder as a start.
  - (b) The literal words. L2 would then reject every plan. L4 could not reject A, which starts no new
    agent, although A spends the most turns.

  Recommendation: (a), with the same thresholds.
  RESOLVED (agent, 2026-12-26, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-26 · initial draft.
- rev-2 · 2026-12-27 · §4 · AC10 · folds 2026-12-26-build-PLAY-aKeenWhetstone-2-deviation-2 (AC10, the
  pass commit), 2026-12-26-build-PLAY-aKeenWhetstone-2-deviation-3 (a tree with a traceback is unfit),
  2026-12-26-build-PLAY-aKeenWhetstone-2-deviation-4 (reach of a hunk that only adds code),
  2026-12-26-build-PLAY-aKeenWhetstone-2-deviation-5 (a touch that deletes its file) and
  2026-12-26-build-PLAY-aKeenWhetstone-2-deviation-9 (when the suites of plans B and D are read). The
  losing conditions and the pinned populations do not move.

## 10. Reuse audit

No existing seam fits either instrument, and this build has no reuse scout record. Read for it:
`tools/workflows/replay_scorer.py` and `tools/workflows/review_replay.py` score review findings against
a known set and read no landing history. `tools/run-gates/measure_legs.py` profiles whole legs and
compares no two versions, so it is plan D's seam and not the judge's. The precedent followed is an
instrument kept beside its record, as
`memory/builds/dWitnessedBar/build/2026-11-22-build-TOOL-dWitnessedBar-1-replay.py` is. The ledger
median is read with the `returned` line grammar the roles kit's `handoff.py agents` writes.

The plans extend seams that exist: `tools/runtime/cadence.py`, whose adapter rows take a program and a
period, and the build method's M2, M6 and M8.

Where a record and the code disagree: the research record's G14 and G15 give 600 passes, 1,649 touches
and 26.6%, 2.7% and 12.5%. Those came from a window that moves with the clock and from the rule F1
replaces. §4 holds the figures that stand.

Recall terms used: replay git history paired timing bootstrap interval equivalence perturbation
collision flight landing agent-ledger median sweep duplicate improver.
