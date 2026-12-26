# DEPL-dShippedRelease-21 deviation 796 — more readers of a descriptor name how they treat a not-installable one

**Serves:** deviation DEPL-dShippedRelease-21

- **Departs from:** `DEPL-dShippedRelease-21@rev-5` [S5]
- **Hand-off:** spec-to-code
- **Before:** S5 names the readers that state their treatment, and finds no other that needs one
- **After:** `govkit.py shipped` prints no row of a not-installable entry, selfcheck's bare-target and policy arms leave it out, and `practice_census.py` reads its home as gov's alone; the registry gains two `[[runbook_exempt]]` rows
- **Cause:** builder discovery
- **Reason:** each read the removed exemption or every registry entry: `shipped` would have handed the held-tier selection an owner with no shipped file, so a suite under govkit or lib would have been reused past a move its guard names, and the runbook parity count would have risen by the two entries
- **Evidence:** `tools/govkit/govkit.py#cmd_shipped`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-21
- **Made-by:** lease-dShippedRelease
- **Origin:** written
