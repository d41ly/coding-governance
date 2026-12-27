# DEPL-dShippedRelease-95 deviation 950 — the lease's own record names the landing that handed it over

**Serves:** deviation DEPL-dShippedRelease-95

- **Departs from:** `DEPL-dShippedRelease-95@rev-6` [2 S1]
- **Hand-off:** spec-to-code
- **Before:** S1 writes the hand-over's epoch to the landing record as the last step, and section 4 rejects reading a hand-over off the lease ref's chain.
- **After:** The release that hands a build lease over ends its record on the line `handover: <landed sha>`, and `deploy_items.py handover-epoch` finds the epoch by that line. `run_unlease` asks it before anything else and again after the release, then writes the field.
- **Cause:** builder discovery
- **Reason:** A walk killed between the release and the write leaves the field unset, and by the next walk another run may hold the lease one epoch on, so neither the lease nor a bare `released` record says which epoch was this landing's. The rejected reading fails on a slug that landed twice; a record that names its landing does not.
- **Evidence:** `tools/loop/deploy_items.py#read_handover_epoch`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-95
- **Made-by:** lease-dShippedRelease
- **Origin:** written
