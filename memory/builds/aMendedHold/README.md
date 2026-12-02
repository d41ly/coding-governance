---
slug: aMendedHold
opened: 2026-12-02
ids: TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14
---

# aMendedHold — the held self-test legs that fail alone, repaired at their causes

## The problem this build exists to solve

No boundary runs the held self-test tier, so it reddened unseen. Build `aDietedBar` ran it whole at
`d10208f4a` and re-ran its reds alone: 30 legs (TOOL-aDietedBar-1) fail alone on named assertions, in the suite or in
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
- **Nothing lands.** Commits stay on `branch/selftest-repair-eed124`; no merge and no push.
- **Out of scope:** the twelve legs that reach their ceiling alone and every leg over 1000 s (TOOL-aDietedBar-1), which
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
| 12 | `TOOL-aMendedHold-13` | 1 | `loop guard fixtures`: a fixture build slug the slug grammar no longer mints |
| 13 | `TOOL-aMendedHold-14` | 1 | `loop termination`: the `stale-build` plant is refused by the program check, a cause unit 5's spec found to be apart from its own |

Each mechanism names the leg and its first failing reading, not a diagnosis: the unit's spec states
the cause and whether it sits in the product code or in the suite. Unit 1 is also the one ask this
build's backlog files, so no unit carries the sequence 2. Sixteen further legs carry the slow-suite block and join this roster once the owner's
opt-in lets this session run them. Three more, `run-gates gov canary`, `loop probe fixtures` and
`recall floor arms`, were killed at their 300 s ceiling (DERIVED) twice while a sibling session's bar held
the node, so they hold the sequences 10 to 12 and join once a run alone reads their assertions.

<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** SPECCED · 10 unit(s) · node a · opened 2026-12-02 · streams tooling
ids TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aMendedHold-1 — the suite-grants pocket is a registered record kind](spec/2026-12-02-spec-TOOL-aMendedHold-1.md) | 1 | 1 | CLOSED | rev-1 | 2026-12-02 |
| [TOOL-aMendedHold-3 — the review-join suite's empty fixtures are empty again](spec/2026-12-02-spec-TOOL-aMendedHold-3.md) | 2 | 1 | SPECCED | rev-1 | 2026-12-02 |
| [TOOL-aMendedHold-4 — the check-arms self-test builds two fixture trees under names it already used](spec/2026-12-02-spec-TOOL-aMendedHold-4.md) | 3 | 1 | CLOSED | rev-1 | 2026-12-03 |
| [TOOL-aMendedHold-5 — the loop definition pins no version for the flake record kind its own item returns](spec/2026-12-02-spec-TOOL-aMendedHold-5.md) | 4 | 1 | SPECCED | rev-1 | 2026-12-02 |
| [TOOL-aMendedHold-6 — the branch-guard suite's derived-leg fixture carries the runner kit's python files](spec/2026-12-02-spec-TOOL-aMendedHold-6.md) | 5 | 1 | SPECCED | rev-1 | 2026-12-02 |
| [TOOL-aMendedHold-7 — the dead-read resume arm stages the Git Bash rows its every-start case walks](spec/2026-12-02-spec-TOOL-aMendedHold-7.md) | 6 | 1 | SPECCED | rev-1 | 2026-12-02 |
| [TOOL-aMendedHold-8 — the edge resolver derives its namespace state on a connection its caller supplied](spec/2026-12-02-spec-TOOL-aMendedHold-8.md) | 7 | 1 | SPECCED | rev-1 | 2026-12-02 |
| [TOOL-aMendedHold-9 — the work-order plant installs the kits the roles kit requires and pins the handoff it prints today](spec/2026-12-02-spec-TOOL-aMendedHold-9.md) | 8 | 1 | SPECCED | rev-1 | 2026-12-02 |
| [TOOL-aMendedHold-13 — the policy guard's merge plants name two side builds by slugs the slug grammar admits](spec/2026-12-02-spec-TOOL-aMendedHold-13.md) | 9 | 1 | SPECCED | rev-1 | 2026-12-02 |
| [TOOL-aMendedHold-14 — the stale-build plant re-points one outcome of the research item and keeps the rest of its routes](spec/2026-12-02-spec-TOOL-aMendedHold-14.md) | 10 | 1 | SPECCED | rev-1 | 2026-12-02 |
<!-- /gen:build-units -->

Records: 8 bound to this build, across 3 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aMendedHold-1 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9.

Ids whose spec moved past its audited revision: none — 0 of 10 unit id(s) carry a pin.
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

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| the units | the units table above |
| briefs | `2026-12-02-prompt-TOOL-aMendedHold-3-revision-1.md`, `2026-12-02-prompt-TOOL-aMendedHold-3-2-prompt-writer.md` and 2 more under prompts/ |
| research | `2026-12-02-build-TOOL-aMendedHold-1-alone.py`, `2026-12-02-build-TOOL-aMendedHold-1-alone-fix.tsv` and 2 more under build/ |
| open asks | `BACKLOG.md`, 0 open |
| card ref | `refs/gov/builds/aMendedHold/card` |
<!-- /gen:build-routes -->
