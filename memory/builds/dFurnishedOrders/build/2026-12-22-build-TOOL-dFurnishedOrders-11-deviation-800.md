# TOOL-dFurnishedOrders-11 deviation 800 — the slot subprocesses share the runner a later unit names

**Serves:** deviation TOOL-dFurnishedOrders-11

- **Departs from:** `TOOL-dFurnishedOrders-11@rev-8` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** The inventory lists the renderers, the index reader and the cut, and leaves the shared runner to TOOL-dFurnishedOrders-29
- **After:** run_slot_reader and read_item_seed are minted here under the names that unit gives them, with read_slot_setting and render_slot_names
- **Cause:** builder discovery
- **Reason:** The seed, the ledger and the index each need the same bounded run, and a second runner here would be one more to fold
- **Evidence:** `tools/roles/roles_lib.py#run_slot_reader`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-11
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
