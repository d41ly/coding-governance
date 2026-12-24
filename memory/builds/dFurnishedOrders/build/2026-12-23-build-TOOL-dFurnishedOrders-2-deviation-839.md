# TOOL-dFurnishedOrders-2 deviation 839 — the batch's bound is a function of its own

**Serves:** deviation TOOL-dFurnishedOrders-2

- **Departs from:** `TOOL-dFurnishedOrders-2@rev-5` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** The inventory mints three functions in handoff.py
- **After:** A fourth, check_batch_bound, holds the key read, the item, the spec flag, the matrix and the limit of S1, S2 and S5; the naming lexicon answers OK for it
- **Cause:** builder discovery
- **Reason:** The refusals are one decision made before any value is read, and render_handoff would otherwise hold them inline
- **Evidence:** `tools/roles/handoff.py#check_batch_bound`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-2
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
