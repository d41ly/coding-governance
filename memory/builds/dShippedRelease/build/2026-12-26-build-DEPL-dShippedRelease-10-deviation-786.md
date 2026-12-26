# DEPL-dShippedRelease-10 deviation 786 — an install's exemption follows each kit onto the wiring leg

**Serves:** deviation DEPL-dShippedRelease-10

- **Departs from:** `DEPL-dShippedRelease-10@rev-8` [S10]
- **Hand-off:** spec-to-code
- **Before:** S10 folds the wiring legs into one owned by run-gates and names no reader in the deployer.
- **After:** `exempt_leg` reads the wiring leg as red for each selected kit whose own check fails and excuses it only where every one of them holds an open gate hole or had its configure skipped.
- **Cause:** builder discovery
- **Reason:** `apply` excuses a leg red after an install by the holes of the kit that owns it, so a first install of a kit with an unfilled hole, process-monitor for one, would have failed on a leg whose owner holds none.
- **Evidence:** `tools/govkit/govkit.py#exempt_leg`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-10
- **Made-by:** lease-dShippedRelease
- **Origin:** written
