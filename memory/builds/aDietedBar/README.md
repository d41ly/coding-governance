---
slug: aDietedBar
opened: 2026-12-02
status: OPEN
ids: TOOL-aDietedBar-1 TOOL-aDietedBar-2 TOOL-aDietedBar-3 TOOL-aDietedBar-4
---

# aDietedBar — where the merge bar's hours go, and a plan that keeps them gone

## The problem this build exists to solve

The merge bar takes hours with the kit self-tests held, after a dozen builds that each made it
faster. Main has not been gated for two weeks: its last three landings each carry an owner override
of the push-boundary bar. No whole-bar wall had ever been recorded on node `a`, so nobody could say
whether a given reading was a regression, a contended node or a queue.

## Expected improvements

- One measured answer to where the wall goes: queue wait, timeouts and serial retries, legs that
  grew, leg count growth, or speed features that do not fire.
- Every red of the measured bar fixed at its cause, or listed as an owner decision with its evidence.
- A redesign plan whose levers each cite a measured row and name the test they could lose.

## Detriments if this is not built

- The bar keeps being overridden at the push boundary, so main keeps landing ungated.
- The next speed build is argued from intuition again, and its gain is lost the same way.

## Build-level rules

- **Measurement and plan only.** No part of the redesign is built here, and no speed optimisation
  beyond what fixing a red requires.
- **A fix may not make a leg check less.** No ceiling or budget raise, hold, guard, skip, exemption,
  baseline growth, waiver or loosened assertion without the owner's explicit approval; a red that
  only closes that way is listed, not fixed.
- **Reds are fixed in the inline red-fix lane** where it applies, a specced unit otherwise.
- **Nothing lands.** Commits stay on `branch/pensive-babbage-5a41d8`; merging and pushing `main`
  need the owner's explicit ask.
- **Slow suites run only on the owner's typed opt-in** for this session (`help/slow-suites.md`); a
  refused suite is reported as not measured.

## Parked decisions

- The plan's target wall per tier is presented as an owner decision and adopted by nobody here.

<!-- roster:units -->

| # | Unit | Tier | Mechanism |
|---|---|---|---|
| — | `TOOL-aDietedBar-1` | 1 | the measurement: both bars at the measured tip, per-leg table, regime, regression attribution |
| — | `TOOL-aDietedBar-2` | 1 | the redesign plan: retrospective, methodology, tiers, ranked levers, proposed targets |

Neither unit is a code change and neither carries a spec: the first is a measurement record and the
second a plan the owner has not yet ruled on. A red fixed here rides the red-fix lane and its own
record.

<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** OPEN · 0 unit(s) · node a · opened 2026-12-02 · streams tooling
ids TOOL-aDietedBar-1 TOOL-aDietedBar-2 TOOL-aDietedBar-3 TOOL-aDietedBar-4

<!-- gen:build-units -->
*No spec under this build carries a status header; the status above is declared in the front matter.*
<!-- /gen:build-units -->

Records: 18 bound to this build, across 2 record folder(s).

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
| briefs | `2026-12-02-prompt-TOOL-aDietedBar-2-4-planner.md`, `2026-12-02-prompt-TOOL-aDietedBar-2-3-prompt-writer.md` and 2 more under prompts/ |
| red-fix | `2026-12-02-build-TOOL-aDietedBar-1-red-fix-4.md`, `2026-12-02-build-TOOL-aDietedBar-1-red-fix-3.md` and 2 more under build/ |
| widen | `2026-12-03-build-TOOL-aDietedBar-2-widen-1.md`, `2026-12-03-build-TOOL-aDietedBar-1-widen-2.md` |
| research | `2026-12-20-build-TOOL-aDietedBar-2-landing-cost-design.md`, `2026-12-02-build-TOOL-aDietedBar-2-retrospective.md` and 6 more under build/ |
| open asks | `BACKLOG.md`, 2 open |
| card ref | `refs/gov/builds/aDietedBar/card` |
<!-- /gen:build-routes -->
