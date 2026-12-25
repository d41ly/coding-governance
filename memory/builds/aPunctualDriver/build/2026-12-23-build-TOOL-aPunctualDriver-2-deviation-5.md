# TOOL-aPunctualDriver-2 deviation 5 — the staged break of the failure arm sets the exit status

**Serves:** deviation TOOL-aPunctualDriver-2

- **Departs from:** TOOL-aPunctualDriver-2@rev-1 [7. Gates]
- **Hand-off:** spec-to-code
- **Before:** the arm of AC3 is staged by the function's status returned to the verb
- **After:** it is staged by a failure that sets the driver's `status`, and by a failure that prints nothing
- **Cause:** builder discovery
- **Reason:** the driver exits with its own `status` variable and drops the status a verb returns, so the break as written changes nothing and leaves the arm green
- **Evidence:** tools/unattended/unattended.sh#main; the arms ran green over that break and red over the two
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aPunctualDriver under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aPunctualDriver-2
- **Made-by:** owner
- **Origin:** written
