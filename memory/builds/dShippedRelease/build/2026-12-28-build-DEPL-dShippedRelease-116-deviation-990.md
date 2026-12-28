# DEPL-dShippedRelease-116 deviation 990 — the filing of AC2 is read off the real intake

**Serves:** deviation DEPL-dShippedRelease-116

- **Departs from:** `DEPL-dShippedRelease-116@rev-6` [6 AC2]
- **Hand-off:** spec-to-code
- **Before:** AC2 reads two lines in the log of an intake stub.
- **After:** The case runs the shipped intake and reads the two patch requests it leaves in the clone, their texts and the count in the field together.
- **Cause:** builder discovery
- **Reason:** The world of the case has no intake stub: DEPL-dShippedRelease-14 filed through the real one, and a stub would show less.
- **Evidence:** `tools/loop/deploy_fixture.py#check_review_disposed`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-116
- **Made-by:** lease-dShippedRelease
- **Origin:** written
