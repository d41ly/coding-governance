# TOOL-dFurnishedOrders-7 deviation 729 — route-repair's JSON line carries reoffer and fields beside S6's keys

**Serves:** deviation TOOL-dFurnishedOrders-7

- **Departs from:** `TOOL-dFurnishedOrders-7@rev-7` [§2 S6]
- **Hand-off:** spec-to-code
- **Before:** the JSON line of `route-repair` holds n, actor, route, producer, family, handed and read
- **After:** it also holds `reoffer` and `fields`, the outcome table's own answers
- **Cause:** builder discovery
- **Reason:** AC4 and the driver's route line read the re-offer bound, and the route's item or its reason, which S6's keys do not carry
- **Evidence:** `tools/roles/handoff.py#print_repair_routes`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-7
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
