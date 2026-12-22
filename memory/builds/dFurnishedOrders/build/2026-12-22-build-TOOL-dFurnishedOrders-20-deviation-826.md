# TOOL-dFurnishedOrders-20 deviation 826 — an item that seeds no path reads not-installed in the slot

**Serves:** deviation TOOL-dFurnishedOrders-20

- **Departs from:** `TOOL-dFurnishedOrders-20@rev-5` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** S4 reads searched-empty where the seed held no path, and S5 pipes every seed that is not unarmed to the verb
- **After:** The verb reads searched-empty for an empty stdin as S4 says; the slot reads not-installed with the seed reader's own reason, the item seeds no path, and runs no verb
- **Cause:** builder discovery
- **Reason:** read_item_seed answers a seed of no path as a reason and not as an empty list, the legacy and code slots of the same order print it so, and a register nobody searched for that item is no searched-empty
- **Evidence:** `tools/roles/handoff.py#read_item_seed`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-20
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
