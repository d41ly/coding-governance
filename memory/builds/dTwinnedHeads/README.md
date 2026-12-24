---
slug: dTwinnedHeads
slug-grammar: words=1-3 style=humorous date=none
opened: 2026-12-24
ids: TOOL-dTwinnedHeads-1 TOOL-dTwinnedHeads-2
authorized-by: slug
caused-by: 618ea5b7-b88f-467c-8215-b48dff9c85ef
---

# dTwinnedHeads — a brief's sub-heads and the roles kit's read keys are held together

## The problem this build exists to solve
The kickoff kit writes a build brief's sub-heads, and the roles kit lists the ones a role can be handed.
Nothing compares the two. `### Limitations` was missing from the roles kit's list for two months, so no
role agent ever received it and nothing said so; build dUncutBrief added the one key. At ab31937ab6 a
sub-head added to the skeleton is still dropped the same way: with `### Deadline` in the skeleton the
`roles catalogue` leg reads `0 defect(s)`.

## Expected improvements
- A sub-head the brief skeleton writes and no role can be handed reds the `roles catalogue` leg by name.
- A sub-head left out of the handoffs on purpose is declared once, with its reason.

## Detriments if this is not built
- The next section added to a brief reaches no role, and the owner learns it from the work that ignored it.

## Build-level rules
- This README carries no grant key, so it grants nothing that a spec does not; merge and push wait for the owner's explicit ask.
- A held self-test suite runs only on the owner's typed `slow suites:`, else it is named owed.
- No spec audit is declared.
- The build stands on `branch/exciting-allen-1df2b7`, build dUncutBrief, which has not landed: landing this branch lands that build too.
- Unit 2 is the closing review's: round 1 converged with no BLOCKER and no HIGH, and its three MEDIUM items are that one unit.

## Parked decisions

none

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-dTwinnedHeads-1` | the roles catalogue checker joins the brief skeleton's sub-heads with the `brief` read family, a sub-head no role is handed being declared with its reason |
| 2 | `TOOL-dTwinnedHeads-2` | the closing review's batch over R18: a checker run whose bound holds, remedies that clear the red they are printed for, and a case for every branch |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 2 unit(s) · node d · opened 2026-12-24 · streams tooling
ids TOOL-dTwinnedHeads-1 TOOL-dTwinnedHeads-2

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-dTwinnedHeads-1 — the roles catalogue checker joins the brief skeleton's sub-heads with the `brief` read family](spec/2026-12-24-spec-TOOL-dTwinnedHeads-1.md) | 1 | 2 | CLOSED | rev-3 | 2026-12-24 |
| [TOOL-dTwinnedHeads-2 — the closing review's batch over R18: a bounded checker run, remedies that clear their red, and a case for every branch](spec/2026-12-24-spec-TOOL-dTwinnedHeads-2.md) | 2 | 2 | CLOSED | rev-1 | 2026-12-24 |
<!-- /gen:build-units -->

Records: 14 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-dTwinnedHeads-1 TOOL-dTwinnedHeads-2.

Ids whose spec moved past its audited revision: none — 0 of 2 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-dTwinnedHeads-1` | no |
| 2 | `TOOL-dTwinnedHeads-2` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| the units | the units table above |
| briefs | `2026-12-24-prompt-TOOL-dTwinnedHeads-2-brief.md`, `2026-12-24-prompt-TOOL-dTwinnedHeads-1-fold.md` and 5 more under prompts/ |
| reviews | `2026-12-24-review-TOOL-dTwinnedHeads-1-diff-review-round1.md` (CLEAN WITH FIXES) |
| deviation | `2026-12-24-build-TOOL-dTwinnedHeads-2-deviation-3.md`, `2026-12-24-build-TOOL-dTwinnedHeads-1-deviation-2.md` and 1 more under build/ |
| logs | `2026-12-24-build-TOOL-dTwinnedHeads-2-1-acceptance-ledger.md`, `2026-12-24-build-TOOL-dTwinnedHeads-1-seen-red.md` and 1 more under build/ |
| card ref | `refs/gov/builds/dTwinnedHeads/card` |
<!-- /gen:build-routes -->
