# TOOL-dFurnishedOrders-12 deviation 810 — any exit 1 of the renderer refuses, and its other failures read not-installed

**Serves:** deviation TOOL-dFurnishedOrders-12

- **Departs from:** `TOOL-dFurnishedOrders-12@rev-5` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** S5 refuses the render on an exit of 1 under `refuse` alone and states no answer for another failure
- **After:** An exit of 1 refuses under either value of memory.map-overflow, and another exit, a run past its bound or an empty output reads not-installed with its reason
- **Cause:** builder discovery
- **Reason:** AC5 sets no overflow value and still asks for the refusal, the renderer exits 1 under `degrade` too where a fully folded map is over its budget, and the sibling slots read a failed reader as not-installed
- **Evidence:** `tools/roles/roles_lib.py#run_slot_reader`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-12
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
