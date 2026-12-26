# DEPL-dShippedRelease-23 deviation 805 — S9's change record takes the number the door mints, not 232

**Serves:** deviation DEPL-dShippedRelease-23

- **Departs from:** `DEPL-dShippedRelease-23@rev-4` [S9]
- **Hand-off:** spec-to-code
- **Before:** the change record is deviation 232
- **After:** the change record is the one whose Departs from names `TOOL-dBoundRoles-1@rev-8` [S7], under the next free number of the build
- **Cause:** builder discovery
- **Reason:** `gov_record.py new deviation` mints its own number across the build and refuses a `--name`
- **Evidence:** `tools/memory-tree/gov_record.py`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-23
- **Made-by:** lease-dShippedRelease
- **Origin:** written
