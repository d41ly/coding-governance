# TOOL-aPunctualDriver-2 deviation 3 — an arm that dispatches another build still prints the card line

**Serves:** deviation TOOL-aPunctualDriver-2

- **Departs from:** TOOL-aPunctualDriver-2@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** the fixture's card routes its build, so the dispatch arms that stand today start nothing and print what they print today
- **After:** that holds for the arms that dispatch tRun as the fixture session in the fixture tree; a dispatch of tAskA, by another session or in a linked worktree adds the one line that the card was not given a route
- **Cause:** builder discovery
- **Reason:** one card routes one build for one session, and those arms look for a named text in the output, which the added line leaves in place
- **Evidence:** tools/unattended/unattended.test.sh, the tAskA dispatch, whose assertion is `dispatch declared`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aPunctualDriver under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aPunctualDriver-2
- **Made-by:** owner
- **Origin:** written
