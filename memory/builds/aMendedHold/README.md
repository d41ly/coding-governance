---
slug: aMendedHold
opened: 2026-12-02
status: OPEN
ids: TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13
---

# aMendedHold — the held self-test legs that fail alone, repaired at their causes

## The problem this build exists to solve

No boundary runs the held self-test tier, so it reddened unseen. Build `aDietedBar` ran it whole at
`d10208f4a` and re-ran its reds alone: 30 legs fail alone on named assertions, in the suite or in
what it tests. Each landing since has built on those reds, and a red nobody reads protects nothing.

## Expected improvements

- Each of the 30 legs is green alone again, fixed where its defect lives, or sits on an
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
- **Out of scope:** the twelve legs that reach their ceiling alone and every leg over 1000 s, which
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
| 4 | `TOOL-aMendedHold-5` | 1 | `loop item kind`, `loop splice check`, `loop termination`: the live loop definition is refused at compose, so every fixture built on it fails |
| 5 | `TOOL-aMendedHold-6` | 1 | `branch-guard self-test`: four pre-commit arms over the derived leg list read the wrong exit |
| 6 | `TOOL-aMendedHold-7` | 1 | `process-monitor census selftest`: a dead read's resume arm reads a different start count and message |
| 7 | `TOOL-aMendedHold-8` | 1 | `tags bundle selftest`: the dangling-target plant dies on a `KeyError` in the edge resolver |
| 8 | `TOOL-aMendedHold-9` | 1 | `instruction units selftest`: the fixture's copied handoff tool cannot load its slug pattern |
| 9 | `TOOL-aMendedHold-10` | 1 | `run-gates gov canary`: the canary fails after its bar-scrub parity read |
| 10 | `TOOL-aMendedHold-11` | 1 | `loop probe fixtures`: ten cases are refused on a probe record path the tool does not recognise |
| 11 | `TOOL-aMendedHold-12` | 1 | `recall floor arms`: the audit fixture reads red on the served pin |
| 12 | `TOOL-aMendedHold-13` | 1 | `loop guard fixtures`: a fixture build slug the slug grammar no longer mints |

Each mechanism names the leg and its first failing reading, not a diagnosis: the unit's spec states
the cause and whether it sits in the product code or in the suite. Unit 1 is also the one ask this
build's backlog files, so no unit carries the sequence 2. Sixteen further legs carry the slow-suite block and join this roster once the owner's
opt-in lets this session run them.

<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** OPEN · 0 unit(s) · node a · opened 2026-12-02 · streams tooling
ids TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13

<!-- gen:build-units -->
*No spec under this build carries a status header; the status above is declared in the front matter.*
<!-- /gen:build-units -->

Records: 4 bound to this build, across 2 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: none — every unit id has one.

Ids whose spec moved past its audited revision: none — 0 of 0 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

*No spec under this build declares an `order` verb; the build order is whatever its authored plan states.*
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| briefs | `2026-12-02-prompt-TOOL-aMendedHold-1-brief.md` |
| research | `2026-12-02-build-TOOL-aMendedHold-1-alone.py`, `2026-12-02-build-TOOL-aMendedHold-1-alone-base.tsv` and 1 more under build/ |
| open asks | `BACKLOG.md`, 1 open |
| card ref | `refs/gov/builds/aMendedHold/card` |
<!-- /gen:build-routes -->
