# TOOL-dFurnishedOrders-11 deviation 814 — the legacy slot names an empty write set and a line it cannot read

**Serves:** deviation TOOL-dFurnishedOrders-11

- **Departs from:** `TOOL-dFurnishedOrders-11@rev-9` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** The legacy states table says nothing of a seed naming no path, nor of a line that is no row in a read that exits clean
- **After:** A seed that names no path reads `not-installed` with that reason, and a line that is no row leaves its population named as not read whole, or `not-installed` where nothing else is held
- **Cause:** builder discovery
- **Reason:** Both cases read as a clean answer before the pass's second commit, and a clean answer nobody searched for is the class the slot exists to refuse
- **Evidence:** `tools/roles/roles_lib.py#render_legacy_slot`
- **Risk:** additive
- **Approver:** author, the main loop of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-11
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
