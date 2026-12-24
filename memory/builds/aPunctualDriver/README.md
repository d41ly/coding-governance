---
slug: aPunctualDriver
opened: 2026-12-23
ids: TOOL-aPunctualDriver-1 TOOL-aPunctualDriver-2 TOOL-aPunctualDriver-3 TOOL-aPunctualDriver-4 TOOL-aPunctualDriver-5 TOOL-aPunctualDriver-6 TOOL-aPunctualDriver-7 TOOL-aPunctualDriver-8 TOOL-aPunctualDriver-9
---

# aPunctualDriver — four waits the unattended driver makes a run pay

## The problem this build exists to solve

The review in aCountedHours found where two large builds lost weeks. Four of its open asks are waits that
the unattended driver itself causes. A wake runs a full resume because a claim fell due. A session
rewrites the orientation card for every unit. A change on main under a build's own folder goes unseen for
days. A landed product waits for a value only the owner may write. This build removes the four, and names
forked and deferred specs before a slow check runs. It is attended and authorizes no unattended run.

## Expected improvements

- A wake whose claim alone is due costs one ref write.
- A dispatched unit needs no separate card append.
- A resume names what main changed under the build's folder.
- An owner-only value is known at the unit that adds its key, and holds no landing.

## Detriments if this is not built

- The next large build pays the same waits again.

## Build-level rules

- The units share `tools/unattended/unattended.sh`, so they build one after another.
- No unit lets an agent write an owner-only value.
- The builds of the sibling sessions edit other files. A file outside the driver, its suites, the verbs guide and
  the policy kit is changed only where a unit cannot work without it, and the wrap-up names it.
- No spec audit is declared: the owner chose to go straight to code for this family of fixes.
- The build answers a part of `TOOL-aCountedHours-20` and closes no part of it.

## Parked decisions

none

<!-- roster:units -->
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 6 unit(s) · node a · opened 2026-12-23 · streams tooling
ids TOOL-aPunctualDriver-1 TOOL-aPunctualDriver-2 TOOL-aPunctualDriver-3 TOOL-aPunctualDriver-4 TOOL-aPunctualDriver-5 TOOL-aPunctualDriver-6 TOOL-aPunctualDriver-7 TOOL-aPunctualDriver-8 TOOL-aPunctualDriver-9

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aPunctualDriver-1 — a wake renews its own due claim and ends the turn](spec/2026-12-23-spec-TOOL-aPunctualDriver-1.md) | 1 | 2 | CLOSED | rev-2 | 2026-12-23 |
| [TOOL-aPunctualDriver-2 — a dispatch writes the orientation card's route where the card does not route its build](spec/2026-12-23-spec-TOOL-aPunctualDriver-2.md) | 2 | 2 | CLOSED | rev-2 | 2026-12-23 |
| [TOOL-aPunctualDriver-3 — a full resume names what main changed under the build's own folder](spec/2026-12-23-spec-TOOL-aPunctualDriver-3.md) | 3 | 2 | CLOSED | rev-2 | 2026-12-23 |
| [TOOL-aPunctualDriver-4 — a new policy key is graded for its reader before its build lands, and preflight lists the owner-only writes](spec/2026-12-23-spec-TOOL-aPunctualDriver-4.md) | 4 | 2 | CLOSED | rev-4 | 2026-12-24 |
| [TOOL-aPunctualDriver-5 — `--settle` takes a hand-off whose product is on main, though the record's own commit is not](spec/2026-12-23-spec-TOOL-aPunctualDriver-5.md) | 5 | 2 | CLOSED | rev-2 | 2026-12-23 |
| [TOOL-aPunctualDriver-6 — forked and deferred specs are named before the spec commit, and a deferred one is refused early](spec/2026-12-23-spec-TOOL-aPunctualDriver-6.md) | 6 | 2 | CLOSED | rev-1 | 2026-12-23 |
<!-- /gen:build-units -->

Records: 84 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aPunctualDriver-1 TOOL-aPunctualDriver-2 TOOL-aPunctualDriver-3 TOOL-aPunctualDriver-4 TOOL-aPunctualDriver-5 TOOL-aPunctualDriver-6.

Ids whose spec moved past its audited revision: none — 0 of 6 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-aPunctualDriver-1` | no |
| 2 | `TOOL-aPunctualDriver-2` | no |
| 3 | `TOOL-aPunctualDriver-3` | no |
| 4 | `TOOL-aPunctualDriver-4` | no |
| 5 | `TOOL-aPunctualDriver-5` | no |
| 6 | `TOOL-aPunctualDriver-6` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| the units | the units table above |
| briefs | `2026-12-24-prompt-TOOL-aPunctualDriver-4-fold.md`, `2026-12-24-prompt-TOOL-aPunctualDriver-4-fold-2.md` and 42 more under prompts/ |
| reviews | `2026-12-24-review-TOOL-aPunctualDriver-1-diff-review-round2.md`, `2026-12-23-review-TOOL-aPunctualDriver-1-diff-review-round1.md` |
| deviation | `2026-12-24-build-TOOL-aPunctualDriver-4-deviation-12.md`, `2026-12-24-build-TOOL-aPunctualDriver-4-deviation-11.md` and 10 more under build/ |
| red-fix | `2026-12-24-build-TOOL-aPunctualDriver-4-red-fix-8.md`, `2026-12-24-build-TOOL-aPunctualDriver-4-red-fix-7.md` and 6 more under build/ |
| widen | `2026-12-23-build-TOOL-aPunctualDriver-6-widen-7.md`, `2026-12-23-build-TOOL-aPunctualDriver-6-widen-6.md` and 6 more under build/ |
| research | `2026-12-23-build-TOOL-aPunctualDriver-4-research-owner-only-keys.md`, `2026-12-23-build-TOOL-aPunctualDriver-2-research-card-and-deferred.md` and 1 more under build/ |
| logs | `2026-12-23-build-TOOL-aPunctualDriver-6-1-acceptance-ledger.md`, `2026-12-23-build-TOOL-aPunctualDriver-5-1-acceptance-ledger.md` and 5 more under build/ |
| open asks | `BACKLOG.md`, 3 open |
| card ref | `refs/gov/builds/aPunctualDriver/card` |
<!-- /gen:build-routes -->
