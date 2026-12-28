# DEPL-dShippedRelease-25 deviation 1098 — superseded records a carry made at schema 5 alone, and a run that moved nothing keeps prior_commit

**Serves:** deviation DEPL-dShippedRelease-25

- **Departs from:** `DEPL-dShippedRelease-25@rev-7` [2 Scope S2]
- **Hand-off:** spec-to-code
- **Before:** superseded holds one row per claim carried and prior_commit the commit the last update moved from.
- **After:** The carry is recorded where the claims move, on a receipt already at schema 5, and kept by every later run. A run that raises a receipt to schema 5 leaves its own carry out. prior_commit moves only when gov_commit does.
- **Cause:** builder discovery
- **Reason:** A run that is killed or ends on a finding has moved the claims already, so a carry recorded at the stamp would be lost or would differ from an unbroken run's. The upgrade walk compares the two.
- **Evidence:** `tools/govkit/govkit.py#derive_superseded`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-25
- **Made-by:** lease-dShippedRelease
- **Origin:** written
