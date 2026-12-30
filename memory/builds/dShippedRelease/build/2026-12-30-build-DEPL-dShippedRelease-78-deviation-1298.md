# DEPL-dShippedRelease-78 deviation 1298 — an absent kit is said by the cadence, and no dispatcher of its own stands for a row

**Serves:** deviation DEPL-dShippedRelease-78

- **Departs from:** `DEPL-dShippedRelease-78@rev-15` [2 S44, 6 AC34]
- **Hand-off:** spec-to-code
- **Before:** Each shipped cadence row runs a dispatcher in the runtime kit that prints `not installed`.
- **After:** `cadence.py` itself resolves a row's kit before it reads anything or takes a lease, and prints `not installed`, by deviation 924 of DEPL-dShippedRelease-15.
- **Cause:** builder discovery
- **Reason:** One place answers for every row, one a project adds among them.
- **Evidence:** `tools/runtime/cadence.py#run_cadence_row`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-78
- **Made-by:** lease-dShippedRelease
- **Origin:** written
