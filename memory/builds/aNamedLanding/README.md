---
slug: aNamedLanding
opened: 2026-12-28
ids: TOOL-aNamedLanding-1 TOOL-aNamedLanding-2 TOOL-aNamedLanding-3 TOOL-aNamedLanding-4
caused-by: 95d7775b-96d5-4219-a6f7-d8398fe0788d
---

# aNamedLanding — a repository names the branch its builds land on, and every reader follows it

## The problem this build exists to solve

Every gov tool takes the remote's default branch as the branch builds land on. An adopter may want the two apart: SDR's default
stays `main`, which holds no governance, and its builds land on `sdr-governance`. The unattended driver asks the remote for its
HEAD, so it refuses every run there. The offline tools follow the clone's `<remote>/HEAD`, which SDR points at its landing branch by
hand, and something on that machine puts it back to `main`: the policy then falls back, gates go red and the push hook stops
guarding the landing branch. The owner approved a declaration held on the default branch on 2026-12-28.

## Expected improvements

- An unattended run in such an adopter goes from preflight to landed on the declared branch, and the default branch does not move.
- A `<remote>/HEAD` put back to the default branch changes nothing: policy, hooks, lander and a run all use the declared branch.
- A repository that declares nothing behaves as it does today.

## Detriments if this is not built

- An adopter whose default branch is not its landing branch has no unattended runs at all.
- Each reset of the clone's pointer turns gates red until a person repairs it.

## Build-level rules

- No spec audit is declared for this build.
- Every test runs in a scratch repository. `C:/projects/sdr` is read and never written.
- The push of this repository waits for the owner. No slow suite runs without the owner's typed opt-in.
- Units build in id order: 2 and 3 use the block unit 1 lands. Unit 4 stands alone.
- Unit 4 is no part of the declaration. It was found in the same adopter while this build ran: the naming tool reads no PHP file whose
  class is `final` or `readonly`. It joins this build and is reviewed with the fixes of the closing review.
- The work lands on local main, which origin/main has held whole since 2026-12-28.

## Parked decisions

none

<!-- roster:units -->
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 4 unit(s) · node a · opened 2026-12-28 · streams tooling
ids TOOL-aNamedLanding-1 TOOL-aNamedLanding-2 TOOL-aNamedLanding-3 TOOL-aNamedLanding-4

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aNamedLanding-1 — the remote ladder and every offline reader follow the declared landing branch, and a gate stops a new direct read](spec/2026-12-28-spec-TOOL-aNamedLanding-1.md) | 1 | 2 | CLOSED | rev-5 | 2026-12-29 |
| [TOOL-aNamedLanding-2 — the unattended kit's live reads of the remote follow the declared landing branch](spec/2026-12-28-spec-TOOL-aNamedLanding-2.md) | 2 | 2 | CLOSED | rev-3 | 2026-12-29 |
| [TOOL-aNamedLanding-3 — the pre-push hook refuses a push that changes the landing declaration on the remote's default branch](spec/2026-12-28-spec-TOOL-aNamedLanding-3.md) | 3 | 2 | CLOSED | rev-3 | 2026-12-29 |
| [TOOL-aNamedLanding-4 — the definition sniffer reads PHP's modifiers](spec/2026-12-29-spec-TOOL-aNamedLanding-4.md) | 4 | 1 | CLOSED | rev-1 | 2026-12-29 |
<!-- /gen:build-units -->

Records: 81 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aNamedLanding-1 TOOL-aNamedLanding-2 TOOL-aNamedLanding-3 TOOL-aNamedLanding-4.

Ids whose spec moved past its audited revision: none — 0 of 4 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-aNamedLanding-1` | no |
| 2 | `TOOL-aNamedLanding-2` | no |
| 3 | `TOOL-aNamedLanding-3` | no |
| 4 | `TOOL-aNamedLanding-4` | no |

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
| briefs | `2026-12-29-prompt-TOOL-aNamedLanding-4-brief.md`, `2026-12-29-prompt-TOOL-aNamedLanding-4-4-builder.md` and 41 more under prompts/ |
| reviews | `2026-12-29-review-TOOL-aNamedLanding-1-diff-review-round2.md` (CLEAN WITH FIXES), `2026-12-29-review-TOOL-aNamedLanding-1-diff-review-round1.md` (CLEAN WITH FIXES) |
| deviation | `2026-12-29-build-TOOL-aNamedLanding-3-deviation-1.md`, `2026-12-29-build-TOOL-aNamedLanding-2-deviation-8.md` and 19 more under build/ |
| red-fix | `2026-12-28-build-TOOL-aNamedLanding-1-red-fix-2.md`, `2026-12-28-build-TOOL-aNamedLanding-1-red-fix-1.md` |
| widen | `2026-12-29-build-TOOL-aNamedLanding-3-widen-9.md`, `2026-12-29-build-TOOL-aNamedLanding-3-widen-5.md` and 7 more under build/ |
| logs | `2026-12-29-build-TOOL-aNamedLanding-4-1-acceptance-ledger.md`, `2026-12-29-build-TOOL-aNamedLanding-3-1-acceptance-ledger.md` and 2 more under build/ |
| card ref | `refs/gov/builds/aNamedLanding/card` |
<!-- /gen:build-routes -->
