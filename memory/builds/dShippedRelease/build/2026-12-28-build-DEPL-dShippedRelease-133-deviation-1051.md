# DEPL-dShippedRelease-133 deviation 1051 — the return is driven after the walk of landing-written, over that landing planted pending again

**Serves:** deviation DEPL-dShippedRelease-133

- **Departs from:** `DEPL-dShippedRelease-133@rev-4` [6 AC1 AC3]
- **Hand-off:** spec-to-code
- **Before:** AC1 has the case review-harness-return drive a return with an absolute report to a close, and AC3 is asked by a python call alone.
- **After:** The name is one of CASE_NAMES over the case landing-written, whose landing is planted pending again once its own walk has ended. The report is pushed by git and the close is asked in the case's process. The spellings of AC3 are a table in the case engine-walk.
- **Cause:** builder discovery
- **Reason:** The build brief asks for no new case and no new walk of the leg, and the clean return that the case drives already needs the walk.
- **Evidence:** `tools/loop/deploy_fixture.py#check_review_elsewhere`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-133
- **Made-by:** lease-dShippedRelease
- **Origin:** written
