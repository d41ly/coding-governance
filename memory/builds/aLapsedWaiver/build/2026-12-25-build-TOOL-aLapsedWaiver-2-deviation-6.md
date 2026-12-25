# TOOL-aLapsedWaiver-2 deviation 6 — the list that --grade-commits prints has a header of its own, and one way out where a limit is broken

**Serves:** deviation TOOL-aLapsedWaiver-2

- **Departs from:** TOOL-aLapsedWaiver-2@rev-3 [§4 At the push]
- **Hand-off:** spec-to-code
- **Before:** the verb prints the list of the merge arm with `git rebase` in its last line, so its header would say that the commit is not on the landed ref; and the message verb prints every finding and the way out.
- **After:** the header is `a listed commit breaks a rule`, and the last line is `change the commit on its branch with git rebase, and push again`. Where the commit being made is over a limit, the message verb prints the limit's way out alone, which names a unit too.
- **Cause:** builder discovery
- **Reason:** remote CI, a caller that section 4 names, lists commits that have landed, for which the header of the merge arm would be false. TOOL-aLapsedWaiver-1 AC10 asks for each way out once under a limit.
- **Evidence:** section 4 of TOOL-aLapsedWaiver-3 pipes the landed range of a push into the verb; the arm `TOOL-aLapsedWaiver-1 AC10` failed while both lines were printed.
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of TOOL-aLapsedWaiver-2, under `build.divergence` at `proceed-recorded`
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aLapsedWaiver-2
- **Made-by:** owner
- **Origin:** written
