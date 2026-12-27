# DEPL-dShippedRelease-4 deviation 874 — a records landing announces nothing

**Serves:** deviation DEPL-dShippedRelease-4

- **Departs from:** `DEPL-dShippedRelease-4@rev-8` [2, S7 and S8]
- **Hand-off:** spec-to-code
- **Before:** S7 lands the records through the lander as any landing, and S8 prunes a mail ref once each copy is on the default branch.
- **After:** `run_records_landing` sets `GOV_LANDING_NOTICE` to `off`, and the driver's `--mail landing` then builds no notice.
- **Cause:** builder discovery
- **Reason:** The lander sends each dependent a notice with every landing. The notice of the records landing is a message its own copies cannot hold, so the record door refuses the prune, and each re-run lands again and sends another.
- **Evidence:** `tools/unattended/unattended.sh#run_records_landing`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-4
- **Made-by:** lease-dShippedRelease
- **Origin:** written
