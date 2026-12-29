# DEPL-dShippedRelease-121 deviation 1154 — the guard is the last observation of every case, and env-grading reads that one of each

**Serves:** deviation DEPL-dShippedRelease-121

- **Departs from:** `DEPL-dShippedRelease-121@rev-4` [2 S3, 6 AC2]
- **Hand-off:** spec-to-code
- **Before:** A case env-grading of its own runs with the variable assigned in the parent and asserts it is absent in each grading case's child.
- **After:** Each case runs with the variable assigned in its own process, whoever starts it, and every process it starts is read as it starts: its last observation says that none was handed what the case did not tell it. env-grading runs every case and prints that line of each, stopping at the first that misses. It is no row of CASES, so the suite does not run the cases twice. With the line taken out the first it names is step-bytes, which grades no exit.
- **Cause:** builder discovery
- **Reason:** What a case starts is known only by running it, and the suite runs each one already. A child started with no environment, or with a helper's, is seen too, which an assertion on the world's own environment would miss.
- **Evidence:** `tools/govkit/steps/receipt_schema_5.py#build_watched_world`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-121
- **Made-by:** lease-dShippedRelease
- **Origin:** written
