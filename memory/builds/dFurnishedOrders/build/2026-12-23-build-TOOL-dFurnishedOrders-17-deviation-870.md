# TOOL-dFurnishedOrders-17 deviation 870 — the code slot reads not-installed for every reader failure

**Serves:** deviation TOOL-dFurnishedOrders-17

- **Departs from:** `TOOL-dFurnishedOrders-17@rev-6` [2. Scope]
- **Hand-off:** spec-to-code
- **Before:** S3 ties the not-installed state to a reader that exits 2
- **After:** The state is given whenever run_slot_reader answers a reason: no reader, a non-zero exit of any code, or a reader past its bound, the reason standing in notes
- **Cause:** builder discovery
- **Reason:** A reader that fails by another exit holds no answer either, and reading it as searched would report a search nobody made
- **Evidence:** `tools/roles/roles_lib.py#render_code_slot` at commit b782fb3c5b
- **Risk:** additive
- **Approver:** author, the main loop of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-17
- **Made-by:** owner
- **Origin:** written
