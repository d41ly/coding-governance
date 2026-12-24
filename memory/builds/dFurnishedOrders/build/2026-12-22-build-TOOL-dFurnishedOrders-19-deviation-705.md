# TOOL-dFurnishedOrders-19 deviation 705 — the unit harness hands back the rows its schema asked for

**Serves:** deviation TOOL-dFurnishedOrders-19

- **Departs from:** `TOOL-dFurnishedOrders-19@rev-3` [scope]
- **Hand-off:** spec-to-code
- **Before:** `returnRows` adds two fields to the builder's schema, and nothing says what the harness does with them
- **After:** The harness's return carries `establishes`, and `upstream` where the builder answered rows, only where `returnRows` was passed
- **Cause:** builder discovery
- **Reason:** The harness builds its return field by field, so both would be required of the builder and then dropped before the caller unit 30 reads them from
- **Evidence:** `tools/workflows/unattended-unit.js#addUpstreamSchema`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-19
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
