# DEPL-dShippedRelease-4 deviation 879 — the unit leases of a landed build end after its mail refs

**Serves:** deviation DEPL-dShippedRelease-4

- **Departs from:** `DEPL-dShippedRelease-4@rev-8` [2, S8, and 4]
- **Hand-off:** spec-to-code
- **Before:** S8 writes the unit leases before the copies, and section 4's order of the one commit writes them after the prunes.
- **After:** Under `--as landed` `run_unlease` writes them after the prunes, under `--as withdrawn` before the copies, as the landed closer did.
- **Cause:** builder discovery
- **Reason:** The two passages give two orders. The later one leaves every lease as it was where the records landing is held.
- **Evidence:** `tools/unattended/unattended.sh#run_unlease`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-4
- **Made-by:** lease-dShippedRelease
- **Origin:** written
