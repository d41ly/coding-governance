---
slug: aStandingOrder
slug-grammar: words=1-3 style=humorous date=none
opened: 2026-12-26
ids: PLAY-aStandingOrder-1 PLAY-aStandingOrder-2 PLAY-aStandingOrder-3 PLAY-aStandingOrder-4 PLAY-aStandingOrder-5 PLAY-aStandingOrder-6 PLAY-aStandingOrder-7 PLAY-aStandingOrder-8 PLAY-aStandingOrder-9 PLAY-aStandingOrder-10 PLAY-aStandingOrder-11 PLAY-aStandingOrder-12 PLAY-aStandingOrder-13 PLAY-aStandingOrder-14 PLAY-aStandingOrder-15
authorized-by: prompt
---

# aStandingOrder — why gov builds still wait for the owner, and the designs that would stop it, tested against each other

## The problem this build exists to solve

The dClosedLoop design makes every build unattended by default, and builds launched since 15 December keep
stopping for an owner turn. Nothing on record says which mechanism each stop came from, whether the chain build
that should prevent it has landed, or which change would remove the most stops for the least risk. The owner's
prompt is recorded verbatim under `prompts/`.

## Expected improvements

- One diagnosis that traces the owner's own turns to the mechanism that made each one necessary.
- A map of the dClosedLoop units that carry unattended-by-default, each marked landed, inert or unbuilt.
- Several designs scored against the same recorded stops, and one ordered plan for the follow-up build.

## Detriments if this is not built

- The next build is fixed one stop at a time, and the class of stop stays.
- The unbuilt retirement of two Skills is taken for the cause, and building it changes nothing.

## Build-level rules

- A research build: it writes no product code and changes no kit, hook, gate, Skill, policy key or scheduled task.
  Every write stays in this build's folder and the generated indexes.
- No fix is built (owner, in the prompt). A mechanism is tried in a scratch clone and reported, never landed.
- Every figure names the instrument that produced it, and the instrument is kept beside it.
- A design's losing condition is written before its test runs.
- The recommendation is the run's; choosing a design is the owner's.

## Parked decisions

none

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `PLAY-aStandingOrder-1` | the diagnosis, the designs with their losing conditions, the trial over the recorded stops, and the plan for the follow-up build |
| 5 | `PLAY-aStandingOrder-5` | round 2's repairs: the score restated, the plan redrawn on one rule, and every new figure given its source |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 2 unit(s) · node a · opened 2026-12-26 · streams playbook
ids PLAY-aStandingOrder-1 PLAY-aStandingOrder-2 PLAY-aStandingOrder-3 PLAY-aStandingOrder-4 PLAY-aStandingOrder-5 PLAY-aStandingOrder-6 PLAY-aStandingOrder-7 PLAY-aStandingOrder-8 PLAY-aStandingOrder-9 PLAY-aStandingOrder-10 PLAY-aStandingOrder-11 PLAY-aStandingOrder-12 PLAY-aStandingOrder-13
ids PLAY-aStandingOrder-14 PLAY-aStandingOrder-15

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [PLAY-aStandingOrder-1 — why gov builds wait for the owner, the designs that would stop it tested on the same recorded stops, and the plan for the follow-up build](spec/2026-12-26-spec-PLAY-aStandingOrder-1.md) | — | 2 | CLOSED | rev-3 | 2026-12-26 |
| [PLAY-aStandingOrder-5 — round 2's repairs: the score restated, the plan redrawn on one rule, and every new figure given its source](spec/2026-12-26-spec-PLAY-aStandingOrder-5.md) | — | 1 | CLOSED | rev-2 | 2026-12-26 |
<!-- /gen:build-units -->

Records: 38 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: PLAY-aStandingOrder-1 PLAY-aStandingOrder-5.

Ids whose spec moved past its audited revision: none — 0 of 2 unit id(s) carry a pin.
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
| run state | `RUN.md` |
| the units | the units table above |
| briefs | `2026-12-26-prompt-PLAY-aStandingOrder-1-brief.md`, `2026-12-26-prompt-PLAY-aStandingOrder-1-4-spec-writer.md` and 3 more under prompts/ |
| reviews | `2026-12-26-review-PLAY-aStandingOrder-1-diff-review-round3.md` (CLEAN WITH FIXES), `2026-12-26-review-PLAY-aStandingOrder-1-diff-review-round2.md` (CLEAN WITH FIXES) and 1 more under reviews/ |
| widen | `2026-12-26-build-PLAY-aStandingOrder-1-widen-1.md` |
| leg-tail | `2026-12-26-build-PLAY-aStandingOrder-1-leg-tail-7.md`, `2026-12-26-build-PLAY-aStandingOrder-1-leg-tail-6.md` and 5 more under build/ |
| flake | `2026-12-26-build-PLAY-aStandingOrder-1-flake-2.md`, `2026-12-26-build-PLAY-aStandingOrder-1-flake-1.md` |
| research | `2026-12-26-build-PLAY-aStandingOrder-1-6-report.md`, `2026-12-26-build-PLAY-aStandingOrder-1-1-designs.md` |
| logs | `2026-12-26-build-PLAY-aStandingOrder-1-runlog-1305c508.md`, `2026-12-26-build-PLAY-aStandingOrder-1-role-metrics.tsv` and 16 more under build/ |
| open asks | `BACKLOG.md`, 13 open |
| card ref | `refs/gov/builds/aStandingOrder/card` |
<!-- /gen:build-routes -->
