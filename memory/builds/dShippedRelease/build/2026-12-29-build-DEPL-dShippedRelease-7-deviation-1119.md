# DEPL-dShippedRelease-7 deviation 1119 — a record is written where the reading changed, and an offer is looked for on the whole ref

**Serves:** deviation DEPL-dShippedRelease-7

- **Departs from:** `DEPL-dShippedRelease-7@rev-5` [2 Scope S8]
- **Hand-off:** spec-to-code
- **Before:** One commit per (key, release), and a tip with route offered for that tag is not offered again.
- **After:** A reading equal to the tip's, its receipt-sha aside, writes no commit, and a changed one writes one over it. An offer of the release on any record of the ref stops a second. With no offer program the route is recorded and a why field says that it is not installed.
- **Cause:** builder discovery
- **Reason:** An adopter that updates under one release would keep its old record, and one failed read after an offer would push the branch again.
- **Evidence:** `tools/govkit/adopter_reading.py#run_adopter_row`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-7
- **Made-by:** lease-dShippedRelease
- **Origin:** written
