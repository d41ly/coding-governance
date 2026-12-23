# TOOL-dFurnishedOrders-16 deviation 844 — an unread source masks machine paths and remote addresses

**Serves:** deviation TOOL-dFurnishedOrders-16

- **Departs from:** `TOOL-dFurnishedOrders-16@rev-6` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** S1 has an unread source open unread: with the reason as the reader printed it
- **After:** The reason keeps its words and prints <path> for each absolute path and each remote address in it
- **Cause:** builder discovery
- **Reason:** The source is written into a committed decision row and a commit carries no machine path
- **Evidence:** `tools/roles/roles_lib.py#derive_attended`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-16
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
