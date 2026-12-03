# The merge-bar redesign plan: what to cut, what to tier, and how the gain is kept

**Serves:** research TOOL-aDietedBar-2
**Made-by:** owner
**Caused-by:** TOOL-aDietedBar-4

A plan, not a design and not a build: it states what a redesign of the merge bar is for, which levers it has and in what order, and what it leaves out. Nothing here is adopted. Section 5 is an owner decision, and every candidate unit is a name for the architect to decompose, not a unit.

## How this record cites

- **M** is the measurement record beside this file, `2026-12-02-build-TOOL-aDietedBar-1-bar-measurement.md`, cited by its section heading.
- **T** is the per-leg table beside it, `2026-12-02-build-TOOL-aDietedBar-1-legs.tsv`, cited by leg name and column. A sum over T names the rows it sums.
- **R** is the retrospective beside it, `2026-12-02-build-TOOL-aDietedBar-2-retrospective.md`, cited by its build heading. R's figures are its researcher's readings and are not measured by M; where this plan leans on one it says R.
- **G** is the leg manifest, `tools/gate-legs.json`, read at this branch's tip for this plan: the keys `guard`, `reads`, `scope_of`, `pack`, `pass_leg`, `precommit`, `doc_reads` and `argv` of the row named.
- A figure marked DERIVED is this plan's arithmetic over the rows named on its line. A figure marked PINNED is quoted from the row named on its line.

## Where the handed facts and the records disagree

Three of the facts this plan was handed are stated more strongly than M states them. The plan plans from M.

- **"Leak shapes passes alone and fails inside the pool."** M, "The reds of the push run", classes `leak shapes (every leftover ends within its bound)` as undiagnosed, 4 red of 33 shapes, and records no run of it alone. The pool cause is a claim M does not carry. Lever 4 below is therefore opened by a probe, not by a design.
- **"Two default-tier legs cannot pass under an agent without the slow-suite opt-in."** M proves one: `govkit acceptance matrix`, whose scratch install's suite printed `owner opt-in absent`. M calls the second, `spawn budget (forks per hot entrypoint)`, "probably the same refusal; unproven". The plan treats the first as established and the second as the same probe's question.
- **"10 of 127 default legs carry a guard."** T agrees (column `guarded`, the rows with a `push_s`). G adds what T does not show: 26 of those 127 legs declare a `reads` key and 101 declare none, so the legs with no guard are not all whole-tree readers by declaration; they are keyed on the whole tree because nothing narrower is declared. (DERIVED from G joined to T)

**Added by the driver after the planner returned.** M has since gained the section "After the push run: fixes and two diagnoses". It carries the solo run of `leak shapes`, which passed, and the reason `spawn budget` reads 0 forks. The first two disagreements above are therefore narrowed, not closed: one solo run is one reading, and `spawn budget` has not been seen green with a grant. Lever 4's probe stays, with those two readings as its starting point.

## 1 Retrospective

What each prior speed build promised is R's; what it delivers today is M's "The speed features, in these two runs" where M measured it, and R's field reading where M could not. One cause recurs and is named at the end.

| Build (R heading) | Promised (R) | Delivers on the measured bar (M) | Why the gain did not hold |
|---|---|---|---|
| aTimedTurnstile | a bounded pool, width 8 | fires: both runs dispatched at width 8 (M, speed features) | it holds, and it no longer matters: both bars are floor-bound, so no width moves either wall (M, "The regime") |
| aQuenchedHarness | a default bar runs no self-test leg | fires: 106 legs held (M, speed features; PINNED) | it holds. The default tier then grew to 127 legs behind it (M, first table; PINNED), three of them test suites of arms (section 3) |
| aBoundedCeiling | a hung leg is killed, not a wedge | armed; 0 retries on the push run, 1 on the whole run (M, speed features) | it holds as a hang bound and was never a cost bound: the default tier's ceilings sum to 79,908 s against 5172 s run (T column `ceiling` summed over the rows with a `push_s`; M first table; DERIVED) |
| aPacedTurnstile | "the 14x saving" through guards and a diff-scoped push | did not fire: `GATE_FULL=1` bypasses guards, and 10 of the 127 legs carry one (M, speed features; PINNED) | the legs that carried guards moved to the held tier and the legs added since carry none (R, aPacedTurnstile). A scoped push would skip at most those 10 legs (PINNED, M speed features) |
| aSparedSpawn 13 (verdict reuse) | reuse of an unchanged leg's verdict | did not fire: nothing reused under `GATE_FULL` (M, speed features) | a leg with no guard is keyed on the whole tree, so any change misses (R, aSparedSpawn) |
| aFrugalTurnstile (cover, lineage reuse, post-merge) | a push whose tree carries a full green runs no bar | lineage reuse could not fire: the measured runs set no `GATE_REUSE_LINEAGE` (M, "What was measured") | lineage dies on every manifest edit and the manifest keeps growing; cover has never matched a pushed tree (R, aFrugalTurnstile). A push at this tip runs FULL because the last full green is 101 first-parent landings behind a bound of 10 (M, "What was measured"; `4e6ac5f7`) |
| aSparedSpawn 3 and 4 (ordering, spawn cuts, tail retry) | longest-first packing, fewer runner spawns | fires on the push run: packing 1.06x; not on the whole run, which had no ledger: 1.42x (M, "The regime") | it holds where a ledger exists. Packing cannot beat a floor that is 94 % of the wall (M, "The regime") |
| aSparedSpawn 2, 5, 12 (calibrated width, WSL, held tier by moved kit) | narrower or wider pool by host, a Linux held tier, self-tests by moved kit | did not fire: profile line `uncalibrated: absent` (M, "The node"; speed features) | each shipped dark behind a measurement still owed (R, aSparedSpawn) |
| aPairedSlots | two bars at once, a doc-only bar never waits | did not fire: no profile row declares `slots`, `docs_base` empty (M, speed features) | its own A/B stopped both concurrent arms; the doc-only path still runs every leg with neither a guard nor `doc_reads` (R, aPairedSlots) |
| aNimbleMend (pass legs) | fast legs after each pass | not a bar path: 28 legs carry `pass_leg` and each ran as an ordinary leg (M, speed features; PINNED) | by design it is another runner. On a full bar three of those legs repeat a parent leg's work (section 3, "Redundant") |
| aMeteredTurnstile (the profiler) | an instrument only | used by hand for M; no bar invokes it | `bar-wall-evidence.txt` holds no data row, so no wall was ever recorded on this node to regress against (R, aMeteredTurnstile) |
| aPrimedIndex, aMeasuredDrag 11 | a stale generated output refuses early; one python resolution per bar | not separated by M | not measured: what `regen.py --check` adds before the queue is in no row (R, aPrimedIndex) |
| aSweptBar, aMeteredSweep | reds fixed | no mechanism to fire; the push run is red in 22 legs (M, first table; PINNED) | a green is not a mechanism: nothing held it once landings went round the bar (R, aSweptBar) |
| aPooledSweep, aBatchedArm, aWarnedSuite, aTrimmedHook | the held tier's runner, its shards, the opt-in brake, commit-time hooks | not on a default bar; the held tier was not measured (M, "What was measured") | not applicable to the push bar. aWarnedSuite is a brake, and it now reaches into the default tier (section 3, "Mis-tiered") |

**The recurring cause.** Every mechanism that makes a bar run fewer legs is conditional on a declaration a leg carries (a guard, a read set, a slot, a calibration) or on a state the repository holds (an unmoved manifest, a recent full green). Nothing reds when a leg lands without the declaration, and nothing reds when the state lapses, so each gain decayed by ordinary landings. The mechanisms that still fire are the unconditional ones: the pool, the hold, the ceilings, the ordering. The methodology below is built on that observation: a gain is kept only by a check that reds when it is lost.

**The 2026-11-30 hours were not this decay.** M, "Against the earlier readings": 7202 s of queue wait before the first leg, then a host on which the median leg ran 7.3 times longer than on the quiet node; the 125 legs both runs executed cost 19,250 s then and 4980 s now. (PINNED) The ledger records no load figure, so M attributes no cause to the host. Leg growth since then is two legs costing 193 s together. (PINNED, M same section)

## 2 Methodology

Five rules. Each names the seam it extends, because every one of them has a half-built home already.

### 2.1 A declared wall budget per tier, red on breach

- **The budget is two figures, not one**: the tier's floor (its longest leg) and its work (leg-seconds over the pool width). M's regime table shows why: a single wall figure cannot say which of the two a breach came from, and the push bar's wall is 94 % one leg.
- **Seam**: the profile table's `wall` key in `tools/run-gates/gate-profiles.txt` exists and is a hang bound, `21600s` on this node's profile line (M, "The node"). The budget is a second, lower figure beside it, per tier. `profile_bar.py` already computes floor, work and regime from a run's ledger (M, "The regime").
- **Red on breach** means the bar's verdict is red when a qualifying reading (2.5) exceeds either figure. A reading that does not qualify prints that it does not and issues no cost verdict.
- **Queue wait is outside the budget and beside it.** It is recorded as its own figure per run. The 2026-11-30 reading had 7202 s of it and no leg was at fault. (PINNED, M "Against the earlier readings")

### 2.2 An admission rule and a cost budget for a new leg

A manifest row is admitted only if all of these hold, graded where `gate-leg conformance` already grades the row's shape (T names that leg; G is what it reads):

- It declares its tier, and the class of check it is (section 3's tier table), so a suite cannot land in the default tier unnoticed.
- It declares what it reads: a `guard` or `reads` set, or the literal reason its verdict is a function of the whole tree. Today 101 of 127 default legs declare no `reads`, and 117 no guard. (DERIVED from G joined to T)
- It carries one measured cost reading on a quiet node, in the evidence file the ceilings are already derived from (`tools/run-gates/ceiling-evidence.txt`, graded by `leg ceilings clear their evidenced maximum`).
- Its cost fits the tier's headroom: the tier's work budget less the tier's recorded leg-seconds. A leg that does not fit lands in a slower tier, or lands with the retirement that pays for it.
- It is a new process only if no existing entry point walks the same inputs. Section 3 names seven entry points that already carry 38 legs between them. (DERIVED from G joined to T)

### 2.3 A regression ratchet on recorded wall and per-leg cost

- **Seam**: the keyed ledger populations of `tools/govkit/registry.toml` with `direction = "shrink-only"`, graded by the ratchet pack (T rows `ratchet (never gains)` and its seven siblings), and widened only through the `ratchet.py widen` door, which writes a `widen` record carrying its reason (`memory/HYGIENE.md`, the record kinds).
- **What is recorded**: per tier, the floor and work figures of the last qualifying reading; per leg, its seconds. One row per leg, keyed by leg tag.
- **What reds**: a qualifying reading in which a leg exceeds its row by more than the tolerance, or the tier exceeds its budget. The row shrinks when a qualifying reading is lower; it grows only through the widen door.
- **The tolerance is measured, not chosen.** Two quiet runs on one node differ: across the 61 legs of at least five seconds that grade the same population in both runs, `whole_s` over `push_s` has a median of 1.15 and a ninetieth percentile of 1.42. (DERIVED from T, `pass-order history` excluded because the two runs grade different ranges) A per-leg tolerance below that percentile would red on noise. A tighter ratchet needs repeated readings per leg, which is unit work, not plan work.
- **The ceiling is not the ratchet.** A ceiling stays what aBoundedCeiling made it, a hang bound. `memory hygiene` carries a ceiling of 12720 against 316.3 s measured (T, `ceiling` and `push_s`), so a ceiling cannot notice a leg that triples.

### 2.4 Retiring, merging or demoting a leg

- **Retire** a leg from a tier when another leg run in the same tier declares it as its `scope_of` child, or when its check is an arm another leg already runs. The coverage argument is the declaration, checked, not an assertion.
- **Merge** legs that share an entry point and an input set into one process that reports each arm's verdict by name. The verdict granularity stays; the process count goes.
- **Demote** a leg to a slower tier when it is a test of a check and not a check of the tree, when it installs into a scratch target, when it measures the live host, or when it cannot pass without a grant the tier does not hold.
- **Never on the ground that it is always green.** A leg that never reds may be the only thing keeping it so.
- **Each move is recorded** with the test it stops running at that tier and the tier that now runs it. A demotion with no tier that runs it is a deletion and is argued as one.
- **A speed mechanism is held to the same rule** (R, "The reason", its closing sentence): after it lands, the run log's skipped, reused and held counts are read; a count that stays at zero over a stated number of bars means the mechanism is dark, and it is deleted, not left disabled.

### 2.5 Telling a contended-node reading from a regression

M's two comparisons give the discriminator: on 2026-11-30 the median leg ran 7.3 times longer across 125 legs (M, "Against the earlier readings"; PINNED); between the two quiet runs of 2026-12-02 the median ratio was 1.15. (DERIVED from T as in 2.3)

- **A host effect moves the median; a regression moves a leg.** For each leg, take its seconds over its recorded row. If the median of those ratios is above the quiet band, the reading is contended: it is recorded as such, issues no cost verdict and moves no ratchet row. Otherwise each leg is judged on its own ratio.
- **The run record carries what M had to gather by hand**: memory and CPU at start, other bars queued or running, and queue wait (M, "The node"). M could not attribute the 2026-11-30 host load because the ledger records no load figure; the first unit that touches the run record closes that.
- **A contended reading is not a pass on cost.** Two consecutive contended readings on one node mean the node, not the bar, needs the owner's attention, and the bar says so.
- **What this cannot tell**: a regression that slows every leg at once, such as a slower interpreter start or a scanner on the tree. It reads as contention. Section 6 keeps it.

## 3 Testing architecture

### 3.1 The tiers and the class of check each holds

| Tier | When | Class of check that belongs | Class that does not |
|---|---|---|---|
| pre-commit | each commit | a check over the staged files alone: lint, grammar of a staged record, a size gate on a staged file. Seam: `.githooks/pre-commit` and G's `precommit` key, which 4 legs carry (DERIVED from G) | anything reading history, a base or the whole tree |
| branch push | a push of a work branch | tree-pure checks, verdict a function of the tree's bytes, reusable by input key (3.2); history checks over the pushed range only | whole-history grading; a test of a check; a scratch install; a live-host measurement |
| main push | the push that lands | the branch-push checks on the merged result with no reuse across a base move, plus the checks whose verdict depends on the base or the remote (G's `reads` values `base` and `remote`) | the same exclusions |
| held | the owner's opt-in, or a moved kit | tests of the checks themselves (the 106 held legs, T rows with no `push_s`; DERIVED), end-to-end installs into scratch targets, live-host measurements | nothing a landing needs for its verdict |
| scheduled | daily, off the landing path. Seam: `.github/workflows/remote-ci.yml`, whose `history-audit` job already runs whole-history hygiene on each push to main and whose `held` job runs daily | whole-history audits; the held tier where no node has run it | a check whose red must stop a landing before it lands |

The scheduled tier blocks nothing: remote CI's own header says a push lands first and CI reds after it. Anything moved there is detected late, by that margin. Each lever that moves a check there says so in its risk.

### 3.2 How a leg is made cheap

- **In-process over a process per case.** `ratchet.py` is launched eight times for eight arms at 83.5 s together; `sh_hygiene.py` eight times at 16.8 s; `check-template-size.sh` six times at 13.2 s; `encoding_posture.py`, `core.py`, `instruction_units.py` and `render_playbook.py` four times each at 15.9, 15.5, 9.2 and 26.9 s. (DERIVED from G's `argv` joined to T `push_s`) One process per entry point, one verdict line per arm.
- **Shared fixtures and scratch repositories.** `help page commands` installs into one scratch adopter per page holding a runnable block (G, its `reads` text) at 83.1 s; `govkit acceptance matrix` builds its shapes' scratch targets at 1587.8 s (T `push_s`). A fixture built once per run and copied is the pattern; how much of either leg is fixture cost is not in any row.
- **One pass over the tree feeding many checks.** The gate-lint families above each walk the tree once per arm. The seam is the entry point each family already shares.
- **Input-keyed caching with a stated invalidation rule.** The key of a leg's verdict is its row in G, the blobs of its entry point and that entry point's imports, and the blobs of its declared read set. It is invalid when any of those bytes move, and never because another leg's row moved, which is what kills lineage reuse today (R, aFrugalTurnstile). A leg declaring `reads` of `history`, `base`, `remote` or `clock` is keyed additionally on the commit range, the base, or not cached at all; 26 default legs declare one today. (DERIVED from G joined to T) A leg with no declared read set is keyed on the whole tree, as now, and the admission rule (2.2) is what shrinks that population.
- **Parallel-safe by construction.** A leg owns its scratch root and its temp names, reads no host-global state and counts nothing another leg can move. A leg that must observe the live host, such as one counting surviving processes, is not pool-safe by nature and belongs in the held tier or in an exclusive slot. That is the class the leak-shapes probe would confirm or refute.

### 3.3 Redundant, overlapping and mis-tiered legs, each named from the table

**Redundant on a full bar** (G declares the first of each pair `scope_of` the second, and a full bar runs both):

| Leg | `push_s` | Repeats |
|---|---|---|
| `memory hygiene (the pass checks)` | 129.6 | `memory hygiene`, 316.3; its argv is the parent's with `--only 9,21,23` |
| `positional (the citation check alone)` | 50.5 | `tags (the resolver's checks)`, 199.5 |
| `spec tokens (the pass's own spec)` | 8.0 | `spec tokens (a spec's own names resolve)`, 125.8 |

Together 188.1 leg-seconds. (DERIVED from the three T rows) That the child is a strict subset of the parent is G's declaration for the first pair and is not verified by this plan for the other two.

**Overlapping** (one entry point, several processes, the seven families of 3.2): 38 legs, 181.0 leg-seconds. (DERIVED from G's `argv` joined to T `push_s`) Also `edges (every declared edge parses, is registered and resolves)` at 45.8 and `edge cardinality (per source and per target, over the merged tree)` at 35.8 share `edge_grammar.py`; `docs` at 7.0 and `help page commands` at 83.1 share `docs_leg.py`.

**Mis-tiered**:

| Leg | `push_s` | Why it is in the wrong tier | Belongs |
|---|---|---|---|
| `govkit acceptance matrix` | 1587.8 | it executes an installed suite inside a scratch install, so it is an end-to-end test, it is the push bar's floor, and under an agent it reds on the absent opt-in (M, "The regime"; "The reds of the push run") | held, in whole or in the shape that executes what was installed; lever 1 |
| `routed commits name a specced unit` | 707.3 | with no push base it grades all of history, and at a push it grades the whole history beside the range (the header of `tools/memory-tree/routed_commits.py`) | range at push, whole at scheduled; lever 2 |
| `pass-order history` | 163.0 push, 2183.0 whole | the same leg costs 13.4 times more when it grades all of history (T `whole_s` over `push_s`) | range at push, whole at scheduled; lever 2 |
| `leak shapes (every leftover ends within its bound)` | 192.7 | it runs every leak shape live and counts survivors (G `purpose`); red in both runs, undiagnosed (M) | held or an exclusive slot, on the probe's answer; lever 4 |
| `spawn budget (forks per hot entrypoint)` | 72.0 | measured 0 forks against a ceiling of 809, probably the opt-in refusal (M, unproven) | the probe's answer; lever 4 |
| `transition-audit arms` | 138.9 | its argv is a `.test.sh` suite: a test of a check, in the tier the other such legs were held out of | held; lever 6 |
| `marker contracts` | 110.6 | the same, `marker-contract.test.sh`, and it carries no guard | held; lever 6 |
| `straggler-guard arms` | 100.9 | the same, `straggler-guard.test.sh` | held; lever 6 |
| `help page commands` | 83.1 | installs gov into scratch adopters and runs commands there: end-to-end | held, or default behind a guard on the help pages; lever 6 |

## 4 The ranked levers

The profiler names the regime: the push bar is floor-bound, the floor being `govkit acceptance matrix` at 1587.8 s of a 1684.6 s wall, and with that leg gone the next bound is `routed commits name a specced unit` at 707.3 s (M, "The regime"). So no lever that trims small legs, widens the pool or reuses verdicts moves the wall until levers 1 and 2 have landed. They are first for that reason and no other. After them the bar is work-bound, and every remaining lever's wall saving is its leg-seconds over the width of 8.

| # | Lever | Expected saving, from a measured row | Risk to coverage | The test it could lose | Candidate unit |
|---|---|---|---|---|---|
| 1 | Take `govkit acceptance matrix` off the push floor: hold the shape that executes installed suites, or run the shapes as separate legs | wall 1684.6 to at most 707.3, a saving of 977.3 (M, "The regime"; T `push_s` of the two legs; DERIVED). An upper bound: how the 1587.8 divides among the shapes is in no row | the matrix exists because shipped gates broke in a scratch install while gov's bar was green (the header of `tools/govkit/matrix.py`). Held, that class is caught at the held tier's cadence, not at the push | an installed kit suite running in a scratch install, `check-microformats.test.sh` among them (M, reds) | the acceptance matrix by shape |
| 2 | Grade the history legs over the pushed range at the push, and all of history in the scheduled tier | with lever 1, the wall bound falls from 707.3 to about 359.7, the remaining 2877.8 leg-seconds over width 8, which then exceeds the next longest leg, `memory hygiene` at 316.3 (T `push_s`, all rows less the two largest; DERIVED). The range saving is evidenced by `pass-order history`, 163.0 over a range against 2183.0 over the whole (T) | a violation in an old commit, or one made retroactive by a waiver or spec change, is seen by remote CI after the landing and not before it. This reverses the choice the leg's header records, that a red only CI sees must not land | the push-time `WHOLE beside RANGE` grading of `routed commits name a specced unit` | history legs by range |
| 3 | Input-keyed verdict reuse for the legs whose read set is declared, with the invalidation rule of 3.2 | at most the 1438.9 leg-seconds of the 100 default legs that declare no `reads` and are not the matrix, so at most 179.9 of work-bound wall on a push that moves none of their inputs (DERIVED from G joined to T `push_s`). Zero on a push that moves a shared input. The realised figure needs each leg's read set, which no row holds | a leg whose declared read set is narrower than what it reads returns a stale green. This is the lever with the most ways to be wrong | any leg, silently, until its read set is proven; the main-push tier re-running without reuse is the backstop and costs the saving there | declared read sets and a keyed verdict cache |
| 4 | Diagnose, then re-tier, the legs that red for a reason other than the tree: `leak shapes` and `spawn budget` | 264.7 leg-seconds, 33.1 of work-bound wall (T `push_s` of the two rows; DERIVED), and two of the 22 reds (M, first table; PINNED) | held, a leaked process or a fork regression is caught at the held cadence | the live leak-shape run and the fork count at the push | pool-unsafe and grant-bound legs; opened by a probe |
| 5 | On a full bar, skip a leg whose `scope_of` parent runs in the same bar | 188.1 leg-seconds, 23.5 of work-bound wall (T, the three rows of 3.3; DERIVED) | none if the child is a strict subset of the parent; that is declared, and for two of the three pairs not verified here | none on the bar; the pass-leg runner still runs the child alone | sub-scope legs on a full bar |
| 6 | Move the default tier's tests of checks and end-to-end installs to the held tier | 433.5 leg-seconds, 54.2 of work-bound wall (T `push_s` of `transition-audit arms`, `marker contracts`, `straggler-guard arms`, `help page commands`; DERIVED) | an arm that stops firing, or a help page whose command breaks, is caught at the held cadence. Two of the four already carry a guard, so a scoped push already skips them | the three arm suites and the help-page run at the push | suites out of the default tier |
| 7 | One process per entry point for the seven families of 3.2 | bounded by their 181.0 leg-seconds, 22.6 of work-bound wall (DERIVED from G joined to T `push_s`); the share that is process start and repeated tree walks is in no row | low: each arm keeps its named verdict | an arm's isolation from a sibling's crash, unless the merged process reports per arm | one process per entry point |
| 8 | The budgets, the admission rule and the ratchet of section 2 | no seconds. It is what keeps levers 1 to 7 from decaying the way the retrospective above records | a tolerance set too tight reds on noise and teaches overrides; too loose and it holds nothing | none | the bar's budget and ratchet |

Notes on the order:

- **Lever 8 saves nothing and is not last in importance.** It is placed last because a ratchet recorded now would enshrine a 1587.8 s floor. If the owner would rather hold today's wall while levers 1 and 2 are built, it moves to first; that is an ordering decision, listed in section 5.
- **Levers 3 to 7 are ordered by measured leg-seconds**, largest first. Lever 3's figure is an upper bound and the least certain of them.
- **`memory hygiene`, 316.3, becomes the longest leg once levers 1 and 2 land** (T `push_s`). It is not a lever here because the bar is then work-bound at about 359.7, above it, and because its per-check split is in no row. It is the first probe to run once the floor has moved.
- **No lever adds a pool slot, a second bar or a wider pool.** M shows width is not the binding constraint, and R shows each such mechanism shipped dark.

## 5 Proposed target walls per tier

An owner decision. Nobody has adopted any figure below, and no unit may cite one as a requirement until the owner rules. Each is a quiet-node figure on node `a`, excludes queue wait, and is the 2.1 pair where the measurement supports a pair.

| Tier | Proposed target | Justified from | What it presumes |
|---|---|---|---|
| pre-commit | none proposed | no row of M or T measures a commit-time hook. R's aTrimmedHook entry quotes that build's own reading of a staged leg going from 114 s to 8 s (PINNED, R) | a measurement of the commit hooks before a figure is set |
| branch push | the main-push figure until a first reading exists; then ratcheted down from that reading | lever 3's saving is an upper bound, 179.9, with no realised row (section 4) | lever 3 |
| main push | floor at most 320, work at most 360, in seconds: a wall of about six to eight minutes against twenty-eight today | floor: `memory hygiene` at 316.3 becomes the longest leg. Work: 2877.8 leg-seconds over width 8 is 359.7. Today: 1684.6 (T `push_s`; M first table; DERIVED). The tolerance of 2.3 is on top and not included | levers 1 and 2, and the owner accepting each one's stated coverage move |
| main push, if lever 1 lands alone | floor at most 710, in seconds | `routed commits name a specced unit` at 707.3 becomes the floor (M, "The regime") | lever 1 only |
| held | none proposed | the full bar with self-tests was not measured (M, "What was measured"). The only figures are a contended reading of 2026-10-07, in which the 62 held legs that carry an `oct07_s` sum to 48,449 s, and the held ceilings' sum of 152,470 s, neither a quiet cost (T `oct07_s` and `ceiling`, the rows with no `push_s`; DERIVED) | the owner's slow-suite opt-in for one measuring run |
| scheduled | whole-history audit within 3600 s (a proposal; DERIVED as headroom over the row beside it) | the whole run's wall was 3091.7, its floor `pass-order history` at 2183.0 (M, first table and "The regime") | lever 2; and that a red found here is acted on, since this tier blocks nothing |

Decisions the owner is asked for, none of which this plan answers:

1. Whether the acceptance matrix's executing shape may leave the push bar (lever 1), given why it was put there.
2. Whether whole-history grading may leave the push (lever 2), reversing the recorded choice that a red only CI sees must not land.
3. Whether the targets above, or others, are adopted, and for which node.
4. Whether lever 8 is built first, to hold today's wall, or last, to hold the improved one.
5. Whether to grant the slow-suite opt-in for one run so the held tier and the full bar can be measured.
6. Whether a contended reading may ever land a push without a cost verdict, or must wait for a quiet node.

## 6 What the plan does not solve

- **The reds.** The push run is red in 22 legs (M, first table; PINNED). A fast red bar is still overridden. M classes each red; fixing them is this build's red-fix lane and the owner decisions M lists, not this plan.
- **The loaded host.** The 7.3 times slowdown of 2026-11-30 has no attributed cause (M, "Against the earlier readings"). The plan detects a contended reading (2.5); it does not prevent one.
- **The queue.** 7202 s of wait (M, "Against the earlier readings"; PINNED) is other bars ahead on one host. A shorter bar shortens it in proportion; the plan proposes no second slot, because the one built is dark and its A/B stopped (R, aPairedSlots).
- **The held tier.** The full bar with self-tests is not measured, so the plan has no lever, no target and no ranking for 106 legs (M, "What was measured"; PINNED). Section 5 asks for the run that would allow one.
- **A push that runs FULL because the last full green is stale.** The last full green is 101 landings behind a bound of 10 (M, "What was measured"; `4e6ac5f7`). The levers make a FULL bar cheaper; they do not restore the scoped path. A first green bar does.
- **Per-shape and per-check cost.** How `govkit acceptance matrix` divides among its shapes and `memory hygiene` among its checks is in no row. Lever 1's realised saving and the hygiene probe both wait on it.
- **Whether leak shapes fails only in the pool, and whether spawn budget fails on the opt-in.** Claimed, and unproven in M. Lever 4 is opened by that probe.
- **Read sets.** No record holds what each leg reads. Lever 3's saving and its safety both depend on it.
- **A uniform slowdown.** A change that slows every leg at once reads as contention under 2.5.
- **Other nodes and remote CI.** Every figure is node `a`, quiet, at width 8. Remote CI's hosted runner issues no cost verdict by its own header, and the plan does not change that.
- **What the bar is for.** Whether 127 default legs is the right number of things to check is not asked here (M, first table; PINNED); the plan moves and merges legs and deletes only declared duplicates.
