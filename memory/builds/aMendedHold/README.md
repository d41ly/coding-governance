---
slug: aMendedHold
opened: 2026-12-02
ids: TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 TOOL-aMendedHold-31 TOOL-aMendedHold-32
---

# aMendedHold — the held self-test legs that fail alone, repaired at their causes

## The problem this build exists to solve

No boundary runs the held self-test tier, so it reddened unseen. Build `aDietedBar` ran it whole at
`d10208f4a` and re-ran its reds alone: 30 legs (PINNED) (TOOL-aDietedBar-1) fail alone on named assertions, in the suite or in
what it tests. Each landing since has built on those reds, and a red nobody reads protects nothing.

## Expected improvements

- Each of those legs is green alone again, fixed where its defect lives, or sits on an
  owner-decision list with the evidence that it cannot close inside this build's rules.
- Each fix is witnessed: the leg red alone before it, green alone after it, its assertion count not
  lower.
- Each spec says whether the defect was in the product code or in the suite.

## Detriments if this is not built

- The held tier stays red, so the next full run cannot tell a new defect from the thirty old ones.
- A product defect a held suite already caught keeps shipping to adopters.

## Build-level rules

- **A fix may not make a leg check less.** No raised ceiling or budget, new hold, guard, skip,
  exemption, waiver, baseline growth, deleted or loosened assertion, and no grader edited so its own
  red goes away, without the owner's explicit approval. A leg that only closes that way is listed in
  the owner-decision record with its evidence, and is not fixed.
- **Red before, green after, alone.** Each leg's argv from `tools/gate-legs.json` is run alone at
  the build's base and at the fix commit, and both readings land in a record under `build/`.
- **One cause, one unit.** Legs that share a cause share a unit; a leg green alone at the base is
  dropped from scope with its evidence.
- **Slow suites run only on the owner's typed opt-in** for this session (`help/slow-suites.md`); a
  refused leg is recorded as not measured and is not fixed.
- **Nothing lands without the owner's ask.** Commits stay on `branch/selftest-repair-eed124` until
  the owner asks. On 2026-12-03 the owner asked to fix the closing review's findings and land the
  build.
- **Out of scope:** the twelve legs that reach their ceiling alone and every leg over 1000 s (PINNED) (TOOL-aDietedBar-1), which
  are listed and not fixed; the seven standing owner decisions; `govkit acceptance matrix`, `routed
  commits`, `spawn budget` and `leak shapes`, which two sibling branches own.
- **No full bar is run** unless the owner asks for one.

## Parked decisions

- None yet.

<!-- roster:units -->

| # | Unit | Tier | Mechanism |
|---|---|---|---|
| 1 | `TOOL-aMendedHold-1` | 1 | `record-kinds`: the suite-grants directory of the git common dir is a pocket no record-kind row homes |
| 2 | `TOOL-aMendedHold-3` | 1 | `review-join self-test`: an empty population reads clean where two arms expect the empty refusal |
| 3 | `TOOL-aMendedHold-4` | 1 | `check-arms selftest`: the suite dies creating a fixture tree named `b12` a second time |
| 4 | `TOOL-aMendedHold-5` | 1 | `loop item kind`, `loop splice check`: the live loop definition is refused at compose, so every fixture built on it fails |
| 5 | `TOOL-aMendedHold-6` | 1 | `branch-guard self-test`: four pre-commit arms over the derived leg list read the wrong exit |
| 6 | `TOOL-aMendedHold-7` | 1 | `process-monitor census selftest`: a dead read's resume arm reads a different start count and message |
| 7 | `TOOL-aMendedHold-8` | 1 | `tags bundle selftest`: the dangling-target plant dies on a `KeyError` in the edge resolver |
| 8 | `TOOL-aMendedHold-9` | 1 | `instruction units selftest`: the fixture's copied handoff tool cannot load its slug pattern |
| 9 | `TOOL-aMendedHold-10` | 1 | `run-gates gov canary`: the canary ends `FAIL (81 assertions)` after three map-claim lines that name portability legs |
| 10 | `TOOL-aMendedHold-11` | 1 | `loop probe fixtures`: ten of eighteen cases fail, each refused with `names no probe record` |
| 11 | `TOOL-aMendedHold-12` | 1 | `recall floor arms`: one arm of twenty-six fails, `--audit-fixture is green on the served pin`, in 323 s (PINNED) with no ceiling |
| 12 | `TOOL-aMendedHold-13` | 1 | `loop guard fixtures`: a fixture build slug the slug grammar no longer mints |
| 13 | `TOOL-aMendedHold-14` | 1 | `loop termination`: the `stale-build` plant is refused by the program check, a cause unit 5's spec found to be apart from its own |
| 14 | `TOOL-aMendedHold-15` | 1 | `tier2-review self-test`: eight arms fail, the first refusing the fixture unit id `TOOL-xFix-1` at the spec-audit subject |
| 15 | `TOOL-aMendedHold-16` | 1 | `line-length gate selftest`: a scanner that dies mid-run reads `OK` with exit 0 where the arm owes a named failure |
| 16 | `TOOL-aMendedHold-17` | 1 | `codebase-map adopter e2e`: the documented-path adoption fails: the map finds no memory-tree kit holding `coverage_join.py` |
| 17 | `TOOL-aMendedHold-18` | 1 | `measure-legs selftest`: two tests raise `ProfileRefused` on a shell parse error under the runner's `resolve_python` |
| 18 | `TOOL-aMendedHold-19` | 1 | `run-gates adopter e2e`: the no-govkit target is not built, exit 1 at the govkit intake |
| 19 | `TOOL-aMendedHold-20` | 1 | `dead-path carriers self-test`: every waiver arm reads exit 2 on a traceback |
| 20 | `TOOL-aMendedHold-21` | 1 | `verdict-epoch self-test`: a receipt arm reads the bump older than its change, and two closure arms miss their line |
| 21 | `TOOL-aMendedHold-22` | 1 | `template size gate selftest`: one arm: a charter cap of 20480 bytes (PINNED) does not read as passed |
| 22 | `TOOL-aMendedHold-23` | 1 | `pre-push run-log line`: the exit scan sees 29 sites where the table declares 27, and one bypass arm exits 1 |
| 23 | `TOOL-aMendedHold-24` | 1 | `run-gates run-log line`: three exit-scan arms find an `exit 77` below the trap with no row |
| 24 | `TOOL-aMendedHold-25` | 1 | `python resolver (behaviour + inline parity + idiom ban)`: inline copies of `resolve_python` and `guarded_write_py` drifted from their sources |
| 25 | `TOOL-aMendedHold-26` | 1 | `branch-reconcile selftest`: the recovery manifest directory exists already, and the suite runs 95 assertions under its floor of 96 |
| 26 | `TOOL-aMendedHold-27` | 1 | `scratch-guard self-test`: a red twin still answers right with its coproc step removed, and the suite dies on an unbound `sgg_rc` |
| 27 | `TOOL-aMendedHold-28` | 1 | `unattended-build self-test`: the disposal schema arm and four live-copy render arms fail |
| 28 | `TOOL-aMendedHold-29` | 1 | `row-keyed merge driver replay`: two postcondition arms read a `TypeError` where they owe the next net's refusal |
| 29 | `TOOL-aMendedHold-30` | 1 | `runlog selftest`: the orient rows are not derived: the arms read exit 2 and no rows |
| 30 | `TOOL-aMendedHold-31` | 1 | closing review item M1: `unattended-build self-test`'s `seed_slug_grammar` copies four hand-named memory-tree files, and the leg's guard names no memory-tree path, so a fifth import in that closure lands green and reds the held leg later |
| 31 | `TOOL-aMendedHold-32` | 1 | closing review item M2: `product-test contract (tests.product)`'s fixture has no arm that enters the no-policy-kit branch of `product_tests.py`, so its returned value, its `where` line and the spec's S3 refusal are unchecked |

Each mechanism names the leg and its first failing reading, not a diagnosis: the unit's spec states
the cause and whether it sits in the product code or in the suite. Unit 1 is also the one ask this
build's backlog files, so no unit carries the sequence 2. Units 15 to 30 are the sixteen legs that carry the slow-suite block, read alone on 2026-12-03 under the owner's
typed `slow suites: all`. Units 10 to 12 were killed at their 300 s (PINNED) ceiling twice under a sibling session's bar and were read on 2026-12-03
on a quiet node; `recall floor arms` was read with no ceiling, as a measurement.

<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 31 unit(s) · node a · opened 2026-12-02 · streams tooling
ids TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16
ids TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30
ids TOOL-aMendedHold-31 TOOL-aMendedHold-32

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aMendedHold-1 — the suite-grants pocket is a registered record kind](spec/2026-12-02-spec-TOOL-aMendedHold-1.md) | 1 | 1 | CLOSED | rev-1 | 2026-12-02 |
| [TOOL-aMendedHold-3 — the review-join suite's empty fixtures are empty again](spec/2026-12-02-spec-TOOL-aMendedHold-3.md) | 2 | 1 | CLOSED | rev-2 | 2026-12-03 |
| [TOOL-aMendedHold-4 — the check-arms self-test builds two fixture trees under names it already used](spec/2026-12-02-spec-TOOL-aMendedHold-4.md) | 3 | 1 | CLOSED | rev-1 | 2026-12-03 |
| [TOOL-aMendedHold-5 — the loop definition pins no version for the flake record kind its own item returns](spec/2026-12-02-spec-TOOL-aMendedHold-5.md) | 4 | 1 | CLOSED | rev-1 | 2026-12-03 |
| [TOOL-aMendedHold-6 — the branch-guard suite's derived-leg fixture carries the runner kit's python files](spec/2026-12-02-spec-TOOL-aMendedHold-6.md) | 5 | 1 | CLOSED | rev-1 | 2026-12-03 |
| [TOOL-aMendedHold-7 — the dead-read resume arm stages the Git Bash rows its every-start case walks](spec/2026-12-02-spec-TOOL-aMendedHold-7.md) | 6 | 1 | CLOSED | rev-1 | 2026-12-03 |
| [TOOL-aMendedHold-8 — the edge resolver derives its namespace state on a connection its caller supplied](spec/2026-12-02-spec-TOOL-aMendedHold-8.md) | 7 | 1 | CLOSED | rev-1 | 2026-12-03 |
| [TOOL-aMendedHold-9 — the work-order plant installs the kits the roles kit requires and pins the handoff it prints today](spec/2026-12-02-spec-TOOL-aMendedHold-9.md) | 8 | 1 | CLOSED | rev-1 | 2026-12-03 |
| [TOOL-aMendedHold-13 — the policy guard's merge plants name two side builds by slugs the slug grammar admits](spec/2026-12-02-spec-TOOL-aMendedHold-13.md) | 9 | 1 | CLOSED | rev-1 | 2026-12-03 |
| [TOOL-aMendedHold-14 — the stale-build plant re-points one outcome of the research item and keeps the rest of its routes](spec/2026-12-02-spec-TOOL-aMendedHold-14.md) | 10 | 1 | CLOSED | rev-1 | 2026-12-03 |
| [TOOL-aMendedHold-10 — the two gov portability legs name the feature whose dossier claims them](spec/2026-12-03-spec-TOOL-aMendedHold-10.md) | 11 | 1 | CLOSED | rev-1 | 2026-12-03 |
| [TOOL-aMendedHold-11 — the probe tool reads a record's unit id through the id pattern's text](spec/2026-12-03-spec-TOOL-aMendedHold-11.md) | 12 | 1 | CLOSED | rev-1 | 2026-12-03 |
| [TOOL-aMendedHold-12 — the recall fixture declares the naive hit its eleventh question measures](spec/2026-12-03-spec-TOOL-aMendedHold-12.md) | 13 | 1 | CLOSED | rev-1 | 2026-12-03 |
| [TOOL-aMendedHold-15 — the opt-in arms' scratch render fills the slug class from the live harness](spec/2026-12-03-spec-TOOL-aMendedHold-15.md) | 14 | 1 | CLOSED | rev-1 | 2026-12-03 |
| [TOOL-aMendedHold-16 — the dead-scanner arm's stub interpreter answers the resolver's probe as the resolver asks it today](spec/2026-12-03-spec-TOOL-aMendedHold-16.md) | 15 | 1 | CLOSED | rev-1 | 2026-12-03 |
| [TOOL-aMendedHold-17 — the codebase-map adopter suite's fixture repo carries the memory-tree kit the map requires](spec/2026-12-03-spec-TOOL-aMendedHold-17.md) | 16 | 1 | CLOSED | rev-1 | 2026-12-03 |
| [TOOL-aMendedHold-18 — the profiler hands a runner script to bash whole, in the environment, where the command line cut it](spec/2026-12-03-spec-TOOL-aMendedHold-18.md) | 17 | 1 | CLOSED | rev-1 | 2026-12-03 |
| [TOOL-aMendedHold-19 — the product-test contract grades on the catalogue defaults where no policy kit sits beside the run-gates kit](spec/2026-12-03-spec-TOOL-aMendedHold-19.md) | 18 | 1 | CLOSED | rev-1 | 2026-12-03 |
| [TOOL-aMendedHold-20 — the dead-path suite's fixture carries every python module of gov's lib dir, so the ledger factory imports](spec/2026-12-03-spec-TOOL-aMendedHold-20.md) | 19 | 1 | CLOSED | rev-1 | 2026-12-03 |
| [TOOL-aMendedHold-21 — the verdict-epoch fixtures count and vouch for the import walk they lay beside every engine](spec/2026-12-03-spec-TOOL-aMendedHold-21.md) | 20 | 1 | CLOSED | rev-1 | 2026-12-03 |
| [TOOL-aMendedHold-22 — the charter-cap fixture measures a charter of its own, not this repository's](spec/2026-12-03-spec-TOOL-aMendedHold-22.md) | 21 | 1 | CLOSED | rev-1 | 2026-12-03 |
| [TOOL-aMendedHold-23 — the wrong-shell refusal is the pre-push hook's first act, and the exit table holds the two exits it lacked](spec/2026-12-03-spec-TOOL-aMendedHold-23.md) | 22 | 1 | CLOSED | rev-1 | 2026-12-03 |
| [TOOL-aMendedHold-24 — the run-log suite's exit table names the two exits the opt-in cut added below the trap](spec/2026-12-03-spec-TOOL-aMendedHold-24.md) | 23 | 1 | CLOSED | rev-2 | 2026-12-03 |
| [TOOL-aMendedHold-25 — four inline blocks are byte-identical to their canonicals again, each drift closed in the direction its history gives](spec/2026-12-03-spec-TOOL-aMendedHold-25.md) | 24 | 1 | CLOSED | rev-1 | 2026-12-03 |
| [TOOL-aMendedHold-26 — the skeleton arm plants a junction where the node cannot make a symlink, so its outside-target check runs](spec/2026-12-03-spec-TOOL-aMendedHold-26.md) | 25 | 1 | CLOSED | rev-2 | 2026-12-03 |
| [TOOL-aMendedHold-27 — the leak table holds the one spelling only the leak rows' coproc step answers](spec/2026-12-03-spec-TOOL-aMendedHold-27.md) | 26 | 1 | CLOSED | rev-1 | 2026-12-03 |
| [TOOL-aMendedHold-28 — the build harness suite's layouts carry the slug grammar their render asks for, and its schema arm counts four pins](spec/2026-12-03-spec-TOOL-aMendedHold-28.md) | 27 | 1 | CLOSED | rev-1 | 2026-12-03 |
| [TOOL-aMendedHold-29 — the merge replay's line-half sabotage stub takes the arguments the driver's census is called with](spec/2026-12-03-spec-TOOL-aMendedHold-29.md) | 28 | 1 | CLOSED | rev-1 | 2026-12-03 |
| [TOOL-aMendedHold-30 — the orient fixture names its build by a slug the slug grammar admits](spec/2026-12-03-spec-TOOL-aMendedHold-30.md) | 29 | 1 | CLOSED | rev-1 | 2026-12-03 |
| [TOOL-aMendedHold-31 — the build harness suite seeds its layouts with the memory-tree kit's python files, and its leg's guard names that kit](spec/2026-12-03-spec-TOOL-aMendedHold-31.md) | 30 | 1 | CLOSED | rev-1 | 2026-12-03 |
| [TOOL-aMendedHold-32 — the product-test fixture runs the checker where no policy kit resolves and reads its line and refusals as literals](spec/2026-12-03-spec-TOOL-aMendedHold-32.md) | 31 | 1 | CLOSED | rev-1 | 2026-12-03 |
<!-- /gen:build-units -->

Records: 27 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aMendedHold-1 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12
TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29
TOOL-aMendedHold-30 TOOL-aMendedHold-31 TOOL-aMendedHold-32.

Ids whose spec moved past its audited revision: none — 0 of 31 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-aMendedHold-1` | no |
| 2 | `TOOL-aMendedHold-3` | no |
| 3 | `TOOL-aMendedHold-4` | no |
| 4 | `TOOL-aMendedHold-5` | no |
| 5 | `TOOL-aMendedHold-6` | no |
| 6 | `TOOL-aMendedHold-7` | no |
| 7 | `TOOL-aMendedHold-8` | no |
| 8 | `TOOL-aMendedHold-9` | no |
| 9 | `TOOL-aMendedHold-13` | no |
| 10 | `TOOL-aMendedHold-14` | no |
| 11 | `TOOL-aMendedHold-10` | no |
| 12 | `TOOL-aMendedHold-11` | no |
| 13 | `TOOL-aMendedHold-12` | no |
| 14 | `TOOL-aMendedHold-15` | no |
| 15 | `TOOL-aMendedHold-16` | no |
| 16 | `TOOL-aMendedHold-17` | no |
| 17 | `TOOL-aMendedHold-18` | no |
| 18 | `TOOL-aMendedHold-19` | no |
| 19 | `TOOL-aMendedHold-20` | no |
| 20 | `TOOL-aMendedHold-21` | no |
| 21 | `TOOL-aMendedHold-22` | no |
| 22 | `TOOL-aMendedHold-23` | no |
| 23 | `TOOL-aMendedHold-24` | no |
| 24 | `TOOL-aMendedHold-25` | no |
| 25 | `TOOL-aMendedHold-26` | no |
| 26 | `TOOL-aMendedHold-27` | no |
| 27 | `TOOL-aMendedHold-28` | no |
| 28 | `TOOL-aMendedHold-29` | no |
| 29 | `TOOL-aMendedHold-30` | no |
| 30 | `TOOL-aMendedHold-31` | no |
| 31 | `TOOL-aMendedHold-32` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| the units | the units table above |
| briefs | `2026-12-03-prompt-TOOL-aMendedHold-3-1-spec-writer.md`, `2026-12-03-prompt-TOOL-aMendedHold-26-revision-1.md` and 9 more under prompts/ |
| reviews | `2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md` (CLEAN WITH FIXES) |
| red-fix | `2026-12-03-build-TOOL-aMendedHold-32-red-fix-1.md`, `2026-12-03-build-TOOL-aMendedHold-31-red-fix-2.md` |
| widen | `2026-12-03-build-TOOL-aMendedHold-6-widen-1.md`, `2026-12-03-build-TOOL-aMendedHold-31-widen-8.md` and 6 more under build/ |
| research | `2026-12-03-build-TOOL-aMendedHold-1-owner-decisions.md`, `2026-12-02-build-TOOL-aMendedHold-1-alone.py` and 3 more under build/ |
| open asks | `BACKLOG.md`, 0 open |
| card ref | `refs/gov/builds/aMendedHold/card` |
<!-- /gen:build-routes -->
