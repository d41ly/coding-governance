# DEPL-dShippedRelease-78 deviation 1384 — the down of receipt schema 5 waits by the order gov declares its steps in

**Serves:** deviation DEPL-dShippedRelease-78

- **Departs from:** `DEPL-dShippedRelease-25@rev-8` [2 S8]
- **Hand-off:** spec-to-code
- **Before:** The down exits 1 while `steps` holds an applied row after its own.
- **After:** The down exits 1 while `steps` holds an applied row of a step declared after it, or of an id gov neither declares nor retired, wherever the row stands. A step declared earlier and a retired id hold nothing.
- **Cause:** builder discovery
- **Reason:** `set_step_state` moves a row to the end at each write, so its place says when it was recorded. A kit added later put its older steps after this one, and no rollback past schema 5 could finish.
- **Evidence:** `tools/govkit/steps/receipt_schema_5.py#derive_later_steps`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-78
- **Made-by:** lease-dShippedRelease
- **Origin:** written
