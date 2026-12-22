# TOOL-dFurnishedOrders-17 deviation 816 — a reader printing no row of the grammar is not-installed

**Serves:** deviation TOOL-dFurnishedOrders-17

- **Departs from:** `TOOL-dFurnishedOrders-17@rev-5` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** S3 drops each printed line outside the grammar and counts it on the block's last line, and says nothing of a print holding no row at all
- **After:** Where every printed line is outside the grammar the slot reads not-installed, counting the lines
- **Cause:** builder discovery
- **Reason:** A filled slot holding only a count would hand a reader's failure as an answer
- **Evidence:** `tools/roles/roles_lib.py#render_code_slot`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-17
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
