# DEPL-dShippedRelease-114 deviation 1007 — the transition of a reviewed close rides the records landing that brings its record

**Serves:** deviation DEPL-dShippedRelease-114

- **Departs from:** `DEPL-dShippedRelease-114@rev-5` [6 AC1]
- **Hand-off:** spec-to-code
- **Before:** The record lands, then --deploy close records its transition.
- **After:** The walk run again after the disposal lands the clean record and the build's transition in one landing, at its unlease step, and its close step then prints closed.
- **Cause:** builder discovery
- **Reason:** Since DEPL-dShippedRelease-59 a landing of records carries the transition where the close is due, so with the bar green and the review disposed nothing is left for the close to land. The case asserts the exit, the line, the record on the default branch and the commit that closed the build.
- **Evidence:** `tools/loop/deploy_fixture.py#check_review_returned`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-114
- **Made-by:** lease-dShippedRelease
- **Origin:** written
