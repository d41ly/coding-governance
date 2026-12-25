# TOOL-dFurnishedOrders-8 deviation 620 — a document's own envelope line is cut from a slice

**Serves:** deviation TOOL-dFurnishedOrders-8

- **Departs from:** `TOOL-dFurnishedOrders-8@rev-4` [scope]
- **Hand-off:** spec-to-code
- **Before:** a slice runs to the line before the next heading or to the end of the file.
- **After:** the same range, less any envelope line the document's own opener or closer puts in it.
- **Cause:** builder discovery
- **Reason:** M12 is the build method's last section, so its cut held that document's closing tag line, which inside an agent file would close an envelope nothing opened.
- **Evidence:** `tools/roles/roles_lib.py#check_slices`, through `tools/roles/roles_lib.py#read_envelopes`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-8
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
