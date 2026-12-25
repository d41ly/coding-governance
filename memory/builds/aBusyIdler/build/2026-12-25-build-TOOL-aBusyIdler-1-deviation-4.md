# TOOL-aBusyIdler-1 deviation 4 — the shipped rule carries the bound and the fold

**Serves:** deviation TOOL-aBusyIdler-1

- **Departs from:** `TOOL-aBusyIdler-1@rev-3` [4. Design, The rule, as the verbs guide will state it]
- **Hand-off:** spec-to-code
- **Before:** the quoted comparison bullet states no bound on a repeat, and the quoted close bullet lists what the commit holds and asks for no fold
- **After:** the comparison bullet says that one comparison takes the whole remaining set and a later one reads again only the units corrected, or whose named paths moved, since the last compared sha; the close bullet says that the same commit folds each deviation record, a `spec-to-code` one by the spec writer and a `spec-revised` one of editorial or additive risk by `build_records.py fold`; the bullet on the two commits of a unit counts this close as its fifth case
- **Cause:** review finding
- **Reason:** items 1, 2 and 3 of the closing review: the text left out the design's own bound and a step the routed-commits leg demands, and an older list contradicted it
- **Evidence:** `memory/builds/aBusyIdler/reviews/2026-12-25-review-TOOL-aBusyIdler-1-closing-diff-review-round1.md`
- **Risk:** additive
- **Approver:** author, the gov-builder fix pass of aBusyIdler under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aBusyIdler-1
- **Made-by:** owner
- **Origin:** written
