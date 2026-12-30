# DEPL-dShippedRelease-22 deviation 1446 — a measure of the releases behind that records and raises nothing

**Serves:** deviation DEPL-dShippedRelease-22

- **Departs from:** `DEPL-dShippedRelease-7@rev-6` [2 S4]
- **Hand-off:** spec-to-code
- **Before:** `measure` writes its record and then acts as `currency.on-behind` says, so under `owner-item` a count over the bound raises an owner item.
- **After:** `measure --record-only` writes the same record, prints the same line, reads no `currency.on-behind` and raises nothing. A `measure` without the word is as it was.
- **Cause:** builder discovery
- **Reason:** The closing review's H5: a runner and the mirror of a plain bar owe the leg a record, and neither is a place to ask an owner from.
- **Evidence:** `tools/run-gates/check_currency.py#check_record_only_case`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-22
- **Made-by:** lease-dShippedRelease
- **Origin:** written
