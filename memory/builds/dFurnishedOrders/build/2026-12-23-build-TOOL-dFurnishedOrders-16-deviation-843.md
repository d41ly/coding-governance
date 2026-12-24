# TOOL-dFurnishedOrders-16 deviation 843 — the landed re-entry check refused every item, so it is corrected here

**Serves:** deviation TOOL-dFurnishedOrders-16

- **Departs from:** `TOOL-dFurnishedOrders-16@rev-6` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** S8 and S9 reuse check_reenters_item as it stands, and S10 calls the block landed and reused
- **After:** check_reenters_item and check_ask_filed build their pattern from the id pattern itself, .ID.pattern, so a well-formed item is admitted
- **Cause:** builder discovery
- **Reason:** Both interpolated the lazy pattern object, whose text is no regular expression of an id, so no well-formed item passed and S8 could not place an answer
- **Evidence:** `tools/loop/placement.py#check_reenters_item`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-16
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
