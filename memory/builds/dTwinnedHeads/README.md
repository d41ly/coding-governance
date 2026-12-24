---
slug: dTwinnedHeads
slug-grammar: words=1-3 style=humorous date=none
opened: 2026-12-24
ids: TOOL-dTwinnedHeads-1
authorized-by: slug
status: OPEN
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

## Parked decisions

none

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-dTwinnedHeads-1` | the roles catalogue checker joins the brief skeleton's sub-heads with the `brief` read family, a sub-head no role is handed being declared with its reason |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** OPEN · 0 unit(s) · node d · opened 2026-12-24 · streams tooling
ids TOOL-dTwinnedHeads-1

<!-- gen:build-units -->
*No spec under this build carries a status header; the status above is declared in the front matter.*
<!-- /gen:build-units -->

Records: 1 bound to this build, across 1 record folder(s).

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
| briefs | `2026-12-24-prompt-TOOL-dTwinnedHeads-1-brief.md` |
| card ref | `refs/gov/builds/dTwinnedHeads/card` |
<!-- /gen:build-routes -->
