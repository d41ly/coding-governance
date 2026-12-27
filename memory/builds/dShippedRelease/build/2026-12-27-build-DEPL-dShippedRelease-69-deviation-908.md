# DEPL-dShippedRelease-69 deviation 908 — a deferred unit's lease is handed over with its build's

**Serves:** deviation DEPL-dShippedRelease-69

- **Departs from:** `DEPL-dShippedRelease-69@rev-6` [2, S2 and S3]
- **Hand-off:** spec-to-code
- **Before:** The build lease alone is released on a carry-forward, and `check_unleased` accepts a released build lease and reads every other case as before.
- **After:** The lease of each unit the landing deferred is released too, and `check_unleased` takes a released unit lease of such a landing as ended. `--deploy unlease` asked again prints `already handed over`, exit 0, and `--deploy notify` posts nothing once the build is handed over.
- **Cause:** builder discovery
- **Reason:** A tombstone on a deferred unit's lease would refuse the next run the unit that landing owes it, and a lease left live would hold the close for good. A walk asked again meets both items a second time.
- **Evidence:** `tools/unattended/unattended.sh#write_unit_tombstones`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-69
- **Made-by:** owner
- **Origin:** written
