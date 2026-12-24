# TOOL-dFurnishedOrders-3 deviation 695 — a notice label passes the redaction table too

**Serves:** deviation TOOL-dFurnishedOrders-3

- **Departs from:** `TOOL-dFurnishedOrders-3@rev-4` [S1]
- **Hand-off:** spec-to-code
- **Before:** Every label passes the label shape or is left out
- **After:** Every label passes the label shape and the redaction table, through the extractor's own label function, or is left out
- **Cause:** builder discovery
- **Reason:** A server name is text a user chose, and every other label the extractor stores already passes both
- **Evidence:** `tools/runlog/extract.py#_derive_label`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-3
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
