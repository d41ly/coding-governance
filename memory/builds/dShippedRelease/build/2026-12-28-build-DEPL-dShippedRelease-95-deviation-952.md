# DEPL-dShippedRelease-95 deviation 952 — a unit lease given back under an ended build lease holds no close

**Serves:** deviation DEPL-dShippedRelease-95

- **Departs from:** `DEPL-dShippedRelease-95@rev-6` [2 S3]
- **Hand-off:** spec-to-code
- **Before:** Every case but a hand-over stands as DEPL-dShippedRelease-4 S11 says, so each unit lease has to be terminal.
- **After:** Where the build lease is terminal, a unit lease that reads `released` holds nothing. One that is live, held or stale still holds the close.
- **Cause:** builder discovery
- **Reason:** DEPL-dShippedRelease-161, which the brief gives this unit: the closer finds nothing to write on such a lease and the build lease is over, so no act would ever end it. Nobody holds it.
- **Evidence:** `tools/loop/deploy_items.py#check_unleased`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-95
- **Made-by:** lease-dShippedRelease
- **Origin:** written
