# TOOL-dFurnishedOrders-7 deviation 735 — a producer segment that is no slug is refused

**Serves:** deviation TOOL-dFurnishedOrders-7

- **Departs from:** `TOOL-dFurnishedOrders-7@rev-7` [§2 S5]
- **Hand-off:** spec-to-code
- **Before:** the segment under the builds folder names the producer
- **After:** a segment that is no slug raises, naming the key
- **Cause:** builder discovery
- **Reason:** an agent wrote the key and the driver makes a path of the segment, so it is checked at this boundary; TOOL-dFurnishedOrders-29 S28 adds its README test
- **Evidence:** `tools/roles/roles_lib.py#derive_repair_producer`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-7
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
