# DEPL-dShippedRelease-54 deviation 1213 — the arm and its skip line stood before this pass

**Serves:** deviation DEPL-dShippedRelease-54

- **Departs from:** `DEPL-dShippedRelease-54@rev-5` [2 S1]
- **Hand-off:** spec-to-code
- **Before:** This unit writes `check_rows_used` and the line that says row use is not graded.
- **After:** Nothing of S1 or S2 was written here. DEPL-dShippedRelease-8 built both, by its deviation 1208, and its cases `rows` and `pins` observe them.
- **Cause:** builder discovery
- **Reason:** The parent was told of this unit before it was built, and a second build of the arm would be a copy.
- **Evidence:** `tools/integrations/ci/ci_emit.py#check_rows_used`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-54
- **Made-by:** lease-dShippedRelease
- **Origin:** written
