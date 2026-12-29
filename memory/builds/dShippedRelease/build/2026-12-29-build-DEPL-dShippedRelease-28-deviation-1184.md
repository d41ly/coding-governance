# DEPL-dShippedRelease-28 deviation 1184 — an input that is there and does not read is named, and the scan exits 1

**Serves:** deviation DEPL-dShippedRelease-28

- **Departs from:** `DEPL-dShippedRelease-28@rev-5` [5]
- **Hand-off:** spec-to-code
- **Before:** The scan names an absent input on one line and an empty scan in one more.
- **After:** An input that does not parse is one line not read, the other sources are still scanned, and the exit is 1. A conf value that only a shell can read is one of them, since the scan sources nothing.
- **Cause:** builder discovery
- **Reason:** Such a file would have read as an empty one, and the customizations in it would have been lost with nothing said.
- **Evidence:** `tools/playbook/adopt_declarations.py#scan_declarations`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-28
- **Made-by:** lease-dShippedRelease
- **Origin:** written
