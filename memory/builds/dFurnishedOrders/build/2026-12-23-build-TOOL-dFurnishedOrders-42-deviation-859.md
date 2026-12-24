# TOOL-dFurnishedOrders-42 deviation 859 — the wrapped call is matched whatever its indent

**Serves:** deviation TOOL-dFurnishedOrders-42

- **Departs from:** `TOOL-dFurnishedOrders-42@rev-6` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** S18 joins each line ending in a backslash with the next and matches owner-question --kind with one space between
- **After:** scan_door_calls joins the lines and admits any run of blanks before --kind, joins no comment line, reads only a lone trailing backslash as a wrap, and names the first line of the call
- **Cause:** builder discovery
- **Reason:** A wrapped call is indented in every script of the kit, and the join keeps that indent, so the one-space match would still pass it
- **Evidence:** `tools/unattended/unattended.test.sh#scan_door_calls`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-42
- **Made-by:** owner
- **Origin:** written
