# TOOL-dFurnishedOrders-19 deviation 704 — a rows file holding a line that is no row is refused, and a row is read with or without its marker

**Serves:** deviation TOOL-dFurnishedOrders-19

- **Departs from:** `TOOL-dFurnishedOrders-19@rev-3` [scope]
- **Hand-off:** spec-to-code
- **Before:** The rows read are the ids of the block the renderer writes, and nothing says what an unreadable line does
- **After:** `read_handed_rows` refuses such a line by name at both doors, and the row pattern admits the unmarked line the loop kit's rows verb prints beside the marked one
- **Cause:** builder discovery
- **Reason:** The pattern as built admitted only a marked row, so the verb's own output handed no id, and a line the schema cannot name would be a row no return is held to
- **Evidence:** `tools/roles/roles_lib.py#UPSTREAM_ROW_RE`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-19
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
