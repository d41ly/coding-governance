# TOOL-dFurnishedOrders-14 deviation 746 — a repair is handed once per order, keyed by its ask's last read key

**Serves:** deviation TOOL-dFurnishedOrders-14

- **Departs from:** `TOOL-dFurnishedOrders-14@rev-6` [§4 The carry]
- **Hand-off:** spec-to-code
- **Before:** the block follows each fact the repair covers and is keyed by the repair's `read=` key
- **After:** it follows the first such fact, and an ask holding two `read=` keys is keyed by the last
- **Cause:** builder discovery
- **Reason:** several blocks of one brief share a key, which would repeat one heading; and TOOL-dFurnishedOrders-7 files two disagreeing findings as one ask with both keys and both lines
- **Evidence:** `tools/roles/handoff.py#derive_repair_carry`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-14
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
