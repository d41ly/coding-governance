# TOOL-aLapsedWaiver-2 deviation 11 — an amend of a merge that keeps the merge's subject passes the commit hook

**Serves:** deviation TOOL-aLapsedWaiver-2

- **Departs from:** TOOL-aLapsedWaiver-2@rev-3 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** the section "At the commit" grades every commit that changes a product path with HEAD as its parent, and names three amends that pass wrongly and none that is refused wrongly.
- **After:** where HEAD is a merge and the message has no `Red-fix:` trailer, a message that keeps HEAD's subject passes with one line that says why. Under another subject the commit is refused, and one more line names the two steps that amend the merge. A new commit that repeats the subject passes too, and the push grades it.
- **Cause:** review finding
- **Reason:** an amended merge has two parents, and no rule grades a merge. Read with one parent it was refused for naming no unit, and the message told its author to name one.
- **Evidence:** item M2 of `memory/builds/aLapsedWaiver/reviews/2026-12-25-review-TOOL-aLapsedWaiver-1-diff-review-round1.md`, and the arm over the fixture `mergeamend` in `tools/memory-tree/routed_commits.py`.
- **Risk:** loosening
- **Approver:** author, the gov-builder fix pass of TOOL-aLapsedWaiver-2, under `build.divergence` at `proceed-recorded`
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aLapsedWaiver-2
- **Made-by:** owner
- **Origin:** written
