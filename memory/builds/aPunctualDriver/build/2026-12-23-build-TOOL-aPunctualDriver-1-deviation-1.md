# TOOL-aPunctualDriver-1 deviation 1 — the probe fixture binds its session

**Serves:** deviation TOOL-aPunctualDriver-1

- **Departs from:** TOOL-aPunctualDriver-1@rev-1 [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** the fixture is a scratch repository with a bare remote, RUN_CLAIMS on, a live run, one fresh task and a due claim
- **After:** the fixture also binds its session through the binding store and runs as a user the fleet names, in the probe and in both arms
- **Cause:** builder discovery
- **Reason:** the record door refuses a claim write from a session with no binding, so the fixture as written reads FULL with the reason claim on a correct wake
- **Evidence:** tools/unattended/unattended.test.sh#write_writer_binding and tools/memory-tree/gov_record.py#check_writer_binding
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aPunctualDriver under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aPunctualDriver-1
- **Made-by:** owner
- **Origin:** written
