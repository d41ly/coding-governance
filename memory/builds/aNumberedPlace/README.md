---
slug: aNumberedPlace
opened: 2026-12-25
ids: TOOL-aNumberedPlace-1
---

# aNumberedPlace — waiting landings take the ticket in the order they started to wait

## The problem this build exists to solve

One landing at a time holds the landing ticket, and the others wait for it in no order. The first one to ask after a drop
gets it, and a landing that has just arrived asks more often than one that has waited for hours. On 2026-12-25 an attended
push waited three hours, gave up with exit 6 and started again. A build that arrived later then took the ticket ahead of it.

## Expected improvements

- A landing that waits is not overtaken by one that came later.
- A landing that gave up and is run again soon keeps its place.
- A waiting landing that died holds nobody up for long.

## Detriments if this is not built

- A landing can wait for hours, give up, and lose its turn to newcomers again and again.

## Build-level rules

- `TOOL-aQueuedLanding-1` left an order out on purpose and handed it to `DEPL-dShippedRelease-12`, which is DEFERRED and
  unbuilt. The owner was shown that reason and the evidence on 2026-12-25 and chose "Build it now".
- The owner declared no spec audit for this build: "No audit (Recommended)", 2026-12-25.
- How long a build may keep or renew its ticket does not change. The owner was told so before choosing.
- Every test runs in a scratch repository against a scratch remote. Nothing is pushed to this repository's origin, and
  nobody's ticket is released.
- The merge into main and the push wait for the owner. No slow suite runs without the owner's typed opt-in.

## Parked decisions

none

<!-- roster:units -->
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 1 unit(s) · node a · opened 2026-12-25 · streams tooling
ids TOOL-aNumberedPlace-1

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aNumberedPlace-1 — waiting landings take the ticket in the order of their numbered places](spec/2026-12-25-spec-TOOL-aNumberedPlace-1.md) | 1 | 2 | CLOSED | rev-2 | 2026-12-25 |
<!-- /gen:build-units -->

Records: 37 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aNumberedPlace-1.

Ids whose spec moved past its audited revision: none — 0 of 1 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-aNumberedPlace-1` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| the units | the units table above |
| briefs | `2026-12-25-prompt-TOOL-aNumberedPlace-1-fold.md`, `2026-12-25-prompt-TOOL-aNumberedPlace-1-fix.md` and 15 more under prompts/ |
| reviews | `2026-12-25-review-TOOL-aNumberedPlace-1-diff-review-round3.md` (CLEAN WITH FIXES), `2026-12-25-review-TOOL-aNumberedPlace-1-diff-review-round2.md` (CLEAN WITH FIXES) and 1 more under reviews/ |
| deviation | `2026-12-25-build-TOOL-aNumberedPlace-1-deviation-9.md`, `2026-12-25-build-TOOL-aNumberedPlace-1-deviation-8.md` and 10 more under build/ |
| widen | `2026-12-25-build-TOOL-aNumberedPlace-1-widen-3.md`, `2026-12-25-build-TOOL-aNumberedPlace-1-widen-2.md` and 1 more under build/ |
| logs | `2026-12-25-build-TOOL-aNumberedPlace-1-agent-ledger.md`, `2026-12-25-build-TOOL-aNumberedPlace-1-1-acceptance-ledger.md` |
| card ref | `refs/gov/builds/aNumberedPlace/card` |
<!-- /gen:build-routes -->
