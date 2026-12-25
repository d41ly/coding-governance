# TOOL-dFurnishedOrders-20 deviation 829 — the block's reader is one function keyed by the block's name

**Serves:** deviation TOOL-dFurnishedOrders-20

- **Departs from:** `TOOL-dFurnishedOrders-20@rev-5` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** S6 widens read_upstream_rows and names no change beside it
- **After:** extract_upstream_lines became extract_block_lines, which takes the block's key, and run_slot_reader takes a program and a stdin text
- **Cause:** builder discovery
- **Reason:** The second block read the same way and the second program run under the same environment and bound are second instances, so the reader is widened and not copied
- **Evidence:** `tools/roles/roles_lib.py#extract_block_lines`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-20
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
