# TOOL-dFurnishedOrders-18 deviation 831 — the notes reader takes the delivery value as a third argument

**Serves:** deviation TOOL-dFurnishedOrders-18

- **Departs from:** `TOOL-dFurnishedOrders-18@rev-7` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** S4 mints read_code_notes(root, features) and S5 swaps its rows for query lines under on-demand, naming no place for the swap
- **After:** read_code_notes(root, features, delivery) holds both, delivery defaulting to work-order, so the two-argument call of AC4 reads as the spec has it
- **Cause:** builder discovery
- **Reason:** The query lines and the cut line's rest are one list, and building it in two places would let them differ
- **Evidence:** `tools/roles/handoff.py#read_code_notes`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-18
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
