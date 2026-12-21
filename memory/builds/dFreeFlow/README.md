---
slug: dFreeFlow
opened: 2026-12-14
ids: TOOL-dFreeFlow-1 TOOL-dFreeFlow-2 TOOL-dFreeFlow-3 TOOL-dFreeFlow-4 TOOL-dFreeFlow-5 TOOL-dFreeFlow-6 TOOL-dFreeFlow-7 TOOL-dFreeFlow-8 TOOL-dFreeFlow-9 TOOL-dFreeFlow-10 TOOL-dFreeFlow-11 TOOL-dFreeFlow-12 TOOL-dFreeFlow-13 TOOL-dFreeFlow-14 TOOL-dFreeFlow-15 TOOL-dFreeFlow-16 TOOL-dFreeFlow-17 TOOL-dFreeFlow-18 TOOL-dFreeFlow-19 TOOL-dFreeFlow-20
authorized-by: prompt
---

# dFreeFlow — builders that record a spec mismatch and keep building, and handoffs that point instead of copy

## The problem this build exists to solve

A builder that meets any mismatch with its spec stops and hands back, even for a typo or a count:
247 commits since October name a divergence (DERIVED). A builder handoff copies the whole spec and the
whole session card in as content and pins both by sha, so it reaches 840 lines (DERIVED) and any card change
forces a re-render: 17 of 75 units were rendered more than once (DERIVED). Both slow nearly every build.
The owner's prompt and the brief are recorded under `prompts/`.

## Expected improvements

- A builder records every mismatch as a deviation record in its commit and keeps building.
- The owner reviews the loosening and breaking deviations at the close, never mid-build.
- A builder handoff points at its spec by pinned blob, and a card change re-renders nothing.

## Detriments if this is not built

- Every typo or stale count in a spec costs a spec-writer round and a re-dispatch.
- Handoffs keep growing with their specs, and keep re-rendering with the card.

## Build-level rules

- The builder's switch is a new policy key of this build, `build.divergence`, separate from
  `deviation.approval`, which dDeclaredLoop owns and this build does not touch (owner, 2026-12-14).
- The deviation record is the kind dTrueNorth landed; this build extends who writes it and which
  builds it covers, never its grammar.
- Unit 1 builds first; a further drag it measures with clear evidence and a contained fix joins the
  build as a unit, and the rest become asks. Units 2 to 4 need no census to be specced.
- No dClosedLoop record or chain build roster changes here.
- Classification at BASE (M2): units 1 to 4 MISSING, specced from the shared spec brief under
  `prompts/`, in order 1, 2, 3, 4.

## Parked decisions

none

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-dFreeFlow-1` | the drag census: hand-backs by cause, handoff renders and their byte mix, audit rounds and waits per stage, from history |
| 2 | `TOOL-dFreeFlow-2` | `build.divergence`: the builder records each mismatch as a deviation record and keeps building |
| 3 | `TOOL-dFreeFlow-3` | the close: loosening and breaking deviations surfaced for the owner, and the spec folded after the pass |
| 4 | `TOOL-dFreeFlow-4` | the handoff by reference: spec by pinned blob, card neither copied nor pinned |
| 5 | `TOOL-dFreeFlow-13` | the closing review's H1: the render route hands `build.divergence` to every role whose text cites it |
| 6 | `TOOL-dFreeFlow-14` | the closing review's eight mediums and one low, batched: the handed-above skip, the last unit's fold, the spec-writer budget, the missing arms and the build-folder rule |
| 7 | `TOOL-dFreeFlow-15` | positional grades a handed record's copy at its source, not in every handoff rendered from it |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 7 unit(s) · node d · opened 2026-12-14 · streams tooling
ids TOOL-dFreeFlow-1 TOOL-dFreeFlow-2 TOOL-dFreeFlow-3 TOOL-dFreeFlow-4 TOOL-dFreeFlow-5 TOOL-dFreeFlow-6 TOOL-dFreeFlow-7 TOOL-dFreeFlow-8 TOOL-dFreeFlow-9 TOOL-dFreeFlow-10 TOOL-dFreeFlow-11 TOOL-dFreeFlow-12 TOOL-dFreeFlow-13 TOOL-dFreeFlow-14 TOOL-dFreeFlow-15 TOOL-dFreeFlow-16 TOOL-dFreeFlow-17
ids TOOL-dFreeFlow-18 TOOL-dFreeFlow-19 TOOL-dFreeFlow-20

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-dFreeFlow-1 — the drag census: what slows the spec, build and review flow, measured from history and each drag disposed](spec/2026-12-14-spec-TOOL-dFreeFlow-1.md) | 1 | 1 | CLOSED | rev-1 | 2026-12-14 |
| [TOOL-dFreeFlow-2 — `build.divergence`: a builder records each spec mismatch as a deviation record and keeps building](spec/2026-12-14-spec-TOOL-dFreeFlow-2.md) | 2 | 2 | CLOSED | rev-3 | 2026-12-14 |
| [TOOL-dFreeFlow-3 — the close files an ask for each loosening or breaking deviation record, and the unit harness orders the spec fold beside the next dispatch](spec/2026-12-14-spec-TOOL-dFreeFlow-3.md) | 3 | 2 | CLOSED | rev-5 | 2026-12-14 |
| [TOOL-dFreeFlow-4 — the handoff by reference: a path input as its pinned blob, the card neither copied nor pinned](spec/2026-12-14-spec-TOOL-dFreeFlow-4.md) | 4 | 2 | CLOSED | rev-3 | 2026-12-14 |
| [TOOL-dFreeFlow-13 — the render route hands `build.divergence` to every role whose text cites it, and the catalogue checker reds a cited policy key that a route does not hand](spec/2026-12-14-spec-TOOL-dFreeFlow-13.md) | 5 | 2 | CLOSED | rev-2 | 2026-12-14 |
| [TOOL-dFreeFlow-14 — the closing review's eight mediums and one low, batched: the handed-above skip, the last unit's fold, the spec-writer budget, the missing arms and the build-folder rule](spec/2026-12-14-spec-TOOL-dFreeFlow-14.md) | 6 | 2 | CLOSED | rev-3 | 2026-12-14 |
| [TOOL-dFreeFlow-15 — positional grades a handed record's text where the record lives, not in the copy a rendered handoff carries](spec/2026-12-14-spec-TOOL-dFreeFlow-15.md) | 7 | 2 | CLOSED | rev-2 | 2026-12-14 |
<!-- /gen:build-units -->

Records: 107 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-dFreeFlow-1 TOOL-dFreeFlow-13 TOOL-dFreeFlow-14 TOOL-dFreeFlow-15 TOOL-dFreeFlow-2 TOOL-dFreeFlow-3 TOOL-dFreeFlow-4.

Ids whose spec moved past its audited revision: none — 0 of 7 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-dFreeFlow-1` | no |
| 2 | `TOOL-dFreeFlow-2` | no |
| 3 | `TOOL-dFreeFlow-3` | no |
| 4 | `TOOL-dFreeFlow-4` | no |
| 5 | `TOOL-dFreeFlow-13` | no |
| 6 | `TOOL-dFreeFlow-14` | no |
| 7 | `TOOL-dFreeFlow-15` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| run state | `RUN.md` |
| the units | the units table above |
| briefs | `2026-12-14-prompt-TOOL-dFreeFlow-4-fold.md`, `2026-12-14-prompt-TOOL-dFreeFlow-4-4-spec-writer.md` and 60 more under prompts/ |
| reviews | `2026-12-20-review-TOOL-dFreeFlow-13-closing-diff-review-round2.md` (CLEAN WITH FIXES), `2026-12-14-review-TOOL-dFreeFlow-1-closing-diff-review-round1.md` (CLEAN WITH FIXES) |
| deviation | `2026-12-14-build-TOOL-dFreeFlow-4-deviation-5.md`, `2026-12-14-build-TOOL-dFreeFlow-4-deviation-4.md` and 13 more under build/ |
| override | `2026-12-14-build-TOOL-dFreeFlow-1-override-1.md` |
| red-fix | `2026-12-14-build-TOOL-dFreeFlow-4-red-fix-2.md`, `2026-12-14-build-TOOL-dFreeFlow-2-red-fix-1.md` and 2 more under build/ |
| disposition | `2026-12-14-build-TOOL-dFreeFlow-1-disposition-1.md` |
| widen | `2026-12-14-build-TOOL-dFreeFlow-4-widen-5.md`, `2026-12-14-build-TOOL-dFreeFlow-2-widen-7.md` and 6 more under build/ |
| research | `2026-12-14-build-TOOL-dFreeFlow-2-revision-2.md`, `2026-12-14-build-TOOL-dFreeFlow-2-revision-1.md` and 3 more under build/ |
| logs | `2026-12-14-build-TOOL-dFreeFlow-4-1-acceptance-ledger.md`, `2026-12-14-build-TOOL-dFreeFlow-3-1-acceptance-ledger.md` and 7 more under build/ |
| open asks | `BACKLOG.md`, 12 open |
| card ref | `refs/gov/builds/dFreeFlow/card` |
<!-- /gen:build-routes -->
