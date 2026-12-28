# DEPL-dShippedRelease-130 deviation 1041 — the case review-reason-record is a name of engine-walk, and its records landing is pushed with no lander

**Serves:** deviation DEPL-dShippedRelease-130

- **Departs from:** `DEPL-dShippedRelease-130@rev-4` [6 AC1 AC3]
- **Hand-off:** spec-to-code
- **Before:** AC1 counts the lines of an intake stub's log, and AC3 runs a case of its own that walks the record through the records landing.
- **After:** The name is one of CASE_NAMES over the case engine-walk, which counts the request files the real intake wrote. The records landing is run by its program, landing-records, and its commits are pushed by git, then --deploy close is asked through the driver.
- **Cause:** builder discovery
- **Reason:** The build brief asks for no new case and no new walk of the leg. The lander around a records landing is the one that landing-written walks with a clean record.
- **Evidence:** `tools/loop/deploy_fixture.py#check_reason_record`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-130
- **Made-by:** lease-dShippedRelease
- **Origin:** written
