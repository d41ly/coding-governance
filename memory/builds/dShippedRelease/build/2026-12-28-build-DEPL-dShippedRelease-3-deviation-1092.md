# DEPL-dShippedRelease-3 deviation 1092 — two sentences of the evidence were answered by DEPL-dShippedRelease-15

**Serves:** deviation DEPL-dShippedRelease-3

- **Departs from:** `DEPL-dShippedRelease-3@rev-5` [2 Scope S8, 4 Evidence]
- **Hand-off:** spec-to-code
- **Before:** No cadence item ships, S8's row is the first, and an argv is run as written today.
- **After:** One cadence row, release, shipped before this one, and run_cadence_row filled a row's argv already. This unit adds the second row and changes nothing of the filling.
- **Cause:** builder discovery
- **Reason:** The spec reads an older commit than the one this pass started from.
- **Evidence:** `tools/runtime/cadence.py#run_cadence_row`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-3
- **Made-by:** lease-dShippedRelease
- **Origin:** written
