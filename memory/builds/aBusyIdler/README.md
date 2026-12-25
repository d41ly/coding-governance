---
slug: aBusyIdler
opened: 2026-12-23
ids: TOOL-aBusyIdler-1 TOOL-aBusyIdler-2 TOOL-aBusyIdler-3 TOOL-aBusyIdler-4 TOOL-aBusyIdler-5 TOOL-aBusyIdler-6
authorized-by: prompt
---

# aBusyIdler — an unattended build spends its time on work, not on waiting

## The problem this build exists to solve

Two units of `dFurnishedOrders` took 5 h 39 min on 2026-12-23, and agents worked for about 1 h 56 min
of it. The rest went to stale specs, spawn-guard timeouts, driver verbs, merges and machine load. The
request and its figures are under `prompts/`.

## Expected improvements

- Each item carries a before figure measured by one instrument, and an after figure once built.
- A unit with nothing left to build closes on its observed acceptance ledger without a builder.
- The guard, the wake and the dispatch start fewer processes for the same refusals.

## Detriments if this is not built

- About two thirds of an unattended build's wall time stays waiting.
- Every session on the node pays for the process starts of the others.

## Build-level rules

- Stage 1, measuring and speccing, is done. The owner answered on 2026-12-24 that all units are built: 1, 4 and 2.
- Unit 1 builds on a main that holds `dFurnishedOrders` and aLighterUnit, and unit 2 on one that holds aSharedAnswer.
- This folder authorizes no unattended run, no merge and no push.
- Units touching `tools/unattended/`, `tools/roles/`, `tools/workflows/` or `tools/hooks/` build only on a main that holds `dFurnishedOrders`, except unit 4, whose wait the owner lifted on 2026-12-24.
- No budget is raised, no timeout passes, and no refusal or rule is dropped.
- Slow self-test suites are named owed: the owner has not typed `slow suites:`.
- Items 5 and 6 of the request are not built: one research record found neither worth it. Unit 5 is its retired spec, and item 6 has no unit.
- Unit 2 waits for TOOL-aSharedAnswer-1, which built the larger half of it on another branch.
- The spec audit is not declared. It is the owner's to declare before a build starts.

## Parked decisions

none

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-aBusyIdler-1` | the remaining specs are compared with one commit, and a unit already satisfied there closes in a records commit of its own |
| 2 | `TOOL-aBusyIdler-3` | retired unbuilt: TOOL-aPunctualDriver-1 built the same renewal on its own branch |
| 3 | `TOOL-aBusyIdler-4` | the first-commit reader starts its rename walk at the commits that add the path, not at HEAD |
| 4 | `TOOL-aBusyIdler-2` | the policy reader keeps each successful read for the life of its process |
| 5 | `TOOL-aBusyIdler-5` | retired unbuilt: sibling pass trees merged under one run of the hooks |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 5 unit(s) · node a · opened 2026-12-23 · streams tooling
ids TOOL-aBusyIdler-1 TOOL-aBusyIdler-2 TOOL-aBusyIdler-3 TOOL-aBusyIdler-4 TOOL-aBusyIdler-5 TOOL-aBusyIdler-6

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aBusyIdler-1 — the remaining specs are compared with one commit, and a satisfied unit closes in a records commit](spec/2026-12-24-spec-TOOL-aBusyIdler-1.md) | 1 | 2 | CLOSED | rev-5 | 2026-12-25 |
| [TOOL-aBusyIdler-3 — a wake renews its own aged claim last, where every other check passed](spec/2026-12-24-spec-TOOL-aBusyIdler-3.md) | 2 | 2 | WONTDO | rev-3 | 2026-12-24 |
| [TOOL-aBusyIdler-4 — the first-commit reader starts its rename walk at the commits that add the path, not at HEAD](spec/2026-12-24-spec-TOOL-aBusyIdler-4.md) | 3 | 1 | CLOSED | rev-6 | 2026-12-25 |
| [TOOL-aBusyIdler-2 — the policy reader keeps each successful read for the life of its process](spec/2026-12-24-spec-TOOL-aBusyIdler-2.md) | 4 | 1 | CLOSED | rev-5 | 2026-12-25 |
| [TOOL-aBusyIdler-5 — retired: sibling pass trees are not merged under one run of the hooks](spec/2026-12-24-spec-TOOL-aBusyIdler-5.md) | 5 | 1 | WONTDO | rev-1 | 2026-12-24 |
<!-- /gen:build-units -->

Records: 98 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aBusyIdler-1 TOOL-aBusyIdler-2 TOOL-aBusyIdler-3 TOOL-aBusyIdler-4 TOOL-aBusyIdler-5.

Ids whose spec moved past its audited revision: none — 0 of 5 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-aBusyIdler-1` | no |
| 2 | `TOOL-aBusyIdler-3` | no |
| 3 | `TOOL-aBusyIdler-4` | no |
| 4 | `TOOL-aBusyIdler-2` | no |
| 5 | `TOOL-aBusyIdler-5` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| the units | the units table above |
| briefs | `2026-12-25-prompt-TOOL-aBusyIdler-4-fix-brief.md`, `2026-12-25-prompt-TOOL-aBusyIdler-4-fix-brief-2.md` and 55 more under prompts/ |
| reviews | `2026-12-25-review-TOOL-aBusyIdler-1-closing-diff-review-round2.md` (CLEAN WITH FIXES), `2026-12-25-review-TOOL-aBusyIdler-1-closing-diff-review-round1.md` (CLEAN WITH FIXES) and 1 more under reviews/ |
| deviation | `2026-12-25-build-TOOL-aBusyIdler-4-deviation-9.md`, `2026-12-25-build-TOOL-aBusyIdler-4-deviation-13.md` and 14 more under build/ |
| red-fix | `2026-12-25-build-TOOL-aBusyIdler-4-red-fix-1.md` |
| widen | `2026-12-25-build-TOOL-aBusyIdler-4-widen-5.md`, `2026-12-25-build-TOOL-aBusyIdler-4-widen-4.md` and 3 more under build/ |
| research | `2026-12-24-build-TOOL-aBusyIdler-1-research-stage-1-report.md`, `2026-12-23-build-TOOL-aBusyIdler-5-research-merges-and-load.md` and 4 more under build/ |
| logs | `2026-12-25-build-TOOL-aBusyIdler-4-3-acceptance-ledger.md`, `2026-12-25-build-TOOL-aBusyIdler-4-2-acceptance-ledger.md` and 8 more under build/ |
| card ref | `refs/gov/builds/aBusyIdler/card` |
<!-- /gen:build-routes -->
