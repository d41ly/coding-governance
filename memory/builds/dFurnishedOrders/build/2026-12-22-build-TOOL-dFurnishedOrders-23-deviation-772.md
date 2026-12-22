# TOOL-dFurnishedOrders-23 deviation 772 — the exemption sits in deriveAnswer

**Serves:** deviation TOOL-dFurnishedOrders-23

- **Departs from:** `TOOL-dFurnishedOrders-23@rev-3` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** The decision is re-keyed in `checkAnsweredCall`
- **After:** The decision is re-keyed in `deriveAnswer`, which `checkAnsweredCall` calls
- **Cause:** builder discovery
- **Reason:** The parent unit built the exemption step in that function
- **Evidence:** `tools/roles/answered-calls.js#deriveAnswer`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-23
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
