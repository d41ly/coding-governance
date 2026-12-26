# Spec brief — PLAY-aKeenWhetstone-2: the plans, their losing conditions and the instruments, before any test runs

**Serves:** research PLAY-aKeenWhetstone-2
**Caused-by:** PLAY-aKeenWhetstone-2

Tier 2. Order 2, consumes from unit 1 (its classes, proof standard and cost model). Unit 3 runs the tests and
scores them. This unit commits first, so the losing conditions are provably older than the results.

## What the unit makes

All under `memory/builds/aKeenWhetstone/build/`, named `2026-12-26-build-PLAY-aKeenWhetstone-2-<n>-<name>`:

1. `plans.md` — five plans, each on one page with the same fields.
2. `trial-design.md` — the tests, the scoring and each plan's losing conditions.
3. `replay.py` — the history replay.
4. `judge.py` — the proof runner for the live trial.

## The five plans

| Plan | Trigger | Actor | Where it lands |
|---|---|---|---|
| A Touch | every unit pass that edits code | the builder, over the functions it edits, a second commit in the same pass | with the build |
| B Closing pass | once per build, after the last unit is terminal and before the closing review | one improver agent over the files the build touched, plus a whole-tree search for copies of what it changes | with the build: reviewed by its closing review, judged by its one bar |
| C Sweep | a leased daily period on `tools/runtime/cadence.py` | one improver agent over the top files by change frequency times cost | patch builds of its own, through Maintain's patch route |
| D Detector | a command signal over a pin: measured time, spawn count, size growth, unreferenced symbol | an agent only when a signal fires | with the build when the touched build caused it, else a patch build |
| E Two-speed | commands record candidates at every touch and spend no agent; one bounded agent pass per build at the close takes the best of them with measurements in hand; what it leaves goes to a queue the daily period drains | command, then one improver | the close with the build; the queue as patch builds |

Each plan states: trigger, actor, inputs, budget, proof and when it can run (a pass runs no suite; a touched kit's
suite is granted at `VERIFYING`), landing route, the seam in gov it extends, the dClosedLoop chain builds it leans
on and what it does until they land, the policy keys it would add with defaults, what the owner must decide first,
how it keeps P19 (built work is never rewritten in place) and P28 (the core never depends on an expansion), and how
it is switched off. The plans are written to be compared: same order, same headings, no advocacy.

## The history replay, `replay.py`

Read-only over git at a pinned revision and window: `04dc1950eb`, 2026-11-26 to 2026-12-26, code files under
`tools/`, `skills/` and `.githooks/` ending `.py`, `.js` or `.sh`, tests and fixtures apart. For each plan it walks
the real unit passes, builds and landings and reports:

- agent starts, files read and bytes read, the bytes priced as input tokens at a stated bytes-per-token ratio, and
  agent time and output from the committed agent ledgers' medians, never a typed figure;
- repeat looks: the share of reads of a file version the plan had already read;
- coverage: the share of touched file versions looked at within a day;
- collisions: improvements landing while a build in flight already changes that file (a later merge whose base
  predates the landing and whose side touches the file);
- added critical-path time per landing, as a share of that build's own agent time;
- delay from touch to improvement;
- landings the plan adds.

It prints one JSON object and one table, takes no clock reading into its result, and re-runs to the same bytes. A
prototype gave 97 merges, 600 passes, 1,649 file touches on 297 files (DERIVED), and collisions of 26.6% at the pass, 2.7% at
the landing and 12.5% the next day. A `--selftest` over a small planted repository shows each counter can move.

## The live trial and `judge.py`

Three improver arms work on the same six real files, each in its own scratch clone, with the same token and time
allowance and the same instruction text except for what they are shown. No arm's change lands.

| Arm | What it is shown | Stands for |
|---|---|---|
| T | the last unit pass's diff of each file; it edits only functions that diff touched | plan A |
| W | the whole files and the tree; no measurements | plan B |
| M | the whole files, the tree, a profile and spawn count of each command | plans C, D and E |

The six files are the most-touched non-test Python files in the window that have a read-only command finishing under
two minutes with exit 0: choose them by a rule stated in the design and applied by a command, never by hand. Each
arm returns one commit per improvement with its class and its predicted gain.

`judge.py` takes a clone and its base and grades each commit alone, applied to the base:
- behaviour: exit code, stdout and stderr of old and new equal on the real tree and on at least five perturbed copies
  of it, where at least three perturbations are shown to change the old command's output, so the comparison can fail.
  Only volatile text (durations, temp paths) is normalised, by a declared list;
- speed: old and new run alternately in fresh processes, at least seven pairs, the median paired change with a 95%
  bootstrap interval from a fixed seed; faster only when the interval excludes zero;
- size: code lines removed less added, comments and blanks apart;
- verdict: `proven-faster`, `proven-smaller`, `both`, `no-gain`, `behaviour-changed` or `does-not-apply`.
It keeps a `--selftest` with a planted slower change, a planted behaviour change and a planted no-op, each graded
rightly.

## Scoring and losing conditions, fixed here

A plan loses outright on any of these, whatever its yield:
- more than 10% of its improvements collide with a build in flight;
- its proof cannot run at the moment it changes code, for more than half its changes;
- it adds more than 25% to the median build's agent time;
- it needs an agent start for more than half of all touches that yield nothing.

Among plans that stand: proven improvements per million tokens, then coverage, then owner decisions needed. The
design states how an arm's yield maps to a plan's, and says plainly that six files and one run per arm rank the
plans and do not estimate a population.

## Limits

No product code, no write outside the build folder, no suite, no gate. The instruments are Python, standard library
only, with `encoding=` named on every text read. Trial clones live under the session scratchpad.
