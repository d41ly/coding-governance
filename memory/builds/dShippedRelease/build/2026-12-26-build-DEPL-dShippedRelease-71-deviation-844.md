# DEPL-dShippedRelease-71 deviation 844 — no exit row where the queue refuses its own read, since the class admission-error does not exist

**Serves:** deviation DEPL-dShippedRelease-71

- **Departs from:** `DEPL-dShippedRelease-71@rev-3` [3, Edges]
- **Hand-off:** spec-to-code
- **Before:** The `admission-error` class of DEPL-dShippedRelease-72 stays off the exit row.
- **After:** That unit landed its refused admissions as the class `refused`. `write_refused_exit` asks the queue again and writes no row where the read is refused. An admission that crashed or was stubbed still writes one.
- **Cause:** builder discovery
- **Reason:** The outcome record does not tell a gate refusal from an admission refusal, and the second read does for each refused value or read. DEPL-dShippedRelease-103 S3 owns the rest.
- **Evidence:** `tools/loop/deploy_items.py#write_refused_exit`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-71
- **Made-by:** lease-dShippedRelease
- **Origin:** written
