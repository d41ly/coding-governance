# DEPL-dShippedRelease-25 deviation 1095 — the floor is read by the lib directory's read_floor, not by the playbook kit's read_python_floor

**Serves:** deviation DEPL-dShippedRelease-25

- **Departs from:** `DEPL-dShippedRelease-25@rev-7` [2 Scope S2]
- **Hand-off:** spec-to-code
- **Before:** python_floor holds read_python_floor(root).
- **After:** python_floor holds the same text from read_floor of the lib directory, which read_python_floor wraps, and null with a printed reason where it does not read.
- **Cause:** builder discovery
- **Reason:** read_python_floor sits in a sibling kit whose module loads the whole layer checker, and every apply and every step up would load it. A scratch gov holds no lib directory, and its installs must still finish.
- **Evidence:** `tools/govkit/govkit.py#read_floor_text`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-25
- **Made-by:** lease-dShippedRelease
- **Origin:** written
