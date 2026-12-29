# DEPL-dShippedRelease-122 deviation 1257 — an exit of 0 is judged too, and a refusal says that no declared outcome accepts it

**Serves:** deviation DEPL-dShippedRelease-122

- **Departs from:** `DEPL-dShippedRelease-122@rev-9` [2 S1]
- **Hand-off:** spec-to-code
- **Before:** A refused exit prints the `FAILED` line and returns 1, as today, and section 5 says that only an entry with no row keeps today's reading.
- **After:** An exit of 0 whose own row asks for a result that is not there is refused, as `update` refuses it, where `mint` accepted every 0 before. Under the `FAILED` line one more line names the entry whose rows accept no such exit, since `regenerate exited 0` alone does not read as a failure.
- **Cause:** builder discovery
- **Reason:** S1 routes each exit through the pair and names no exception for 0. S31 of DEPL-dShippedRelease-138 asks for every 0 to stand again and for a key on the row that `mint` may accept, and that unit is still to be built.
- **Evidence:** tools/govkit/govkit.py#outcome_accepted
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-122
- **Made-by:** lease-dShippedRelease
- **Origin:** written
