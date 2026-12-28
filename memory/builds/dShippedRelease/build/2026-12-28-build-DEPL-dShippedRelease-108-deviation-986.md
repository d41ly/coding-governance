# DEPL-dShippedRelease-108 deviation 986 — a fired review is counted by the line that the driver's own trigger prints, and not in the log of a stub

**Serves:** deviation DEPL-dShippedRelease-108

- **Departs from:** `DEPL-dShippedRelease-108@rev-4` [6 AC1, AC2, AC3]
- **Hand-off:** spec-to-code
- **Before:** The criteria read a stub's log for `--trigger`, and AC3 reads it for a `--deploy review` line.
- **After:** The walk runs the real driver, whose trigger prints one line for a review it fires, and the case counts that line in the walk's output. For AC3 the case compares the items that the walk names with the three ahead of the landing.
- **Cause:** builder discovery
- **Reason:** The walk starts each verb as a process of its own, so nothing in the case could stand in for the trigger. The real one also refuses a landing that a stub would fire for.
- **Evidence:** `tools/loop/deploy_fixture.py#check_review_first_walk`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-108
- **Made-by:** lease-dShippedRelease
- **Origin:** written
