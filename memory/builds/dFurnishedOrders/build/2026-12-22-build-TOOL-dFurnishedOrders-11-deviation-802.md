# TOOL-dFurnishedOrders-11 deviation 802 — a ledger read that fails is a state of its own

**Serves:** deviation TOOL-dFurnishedOrders-11

- **Departs from:** `TOOL-dFurnishedOrders-11@rev-8` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** The four legacy states name no answer for a population whose read does not exit clean
- **After:** With no row held the slot is not-installed naming that population and why, and with rows held a last line names each population not read whole
- **Cause:** builder discovery
- **Reason:** A failed read counted as no row would render searched-empty
- **Evidence:** `tools/roles/roles_lib.py#render_legacy_slot`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-11
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
