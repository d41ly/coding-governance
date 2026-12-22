# TOOL-dFurnishedOrders-9 deviation 782 — the derivation reads the actor itself

**Serves:** deviation TOOL-dFurnishedOrders-9

- **Departs from:** `TOOL-dFurnishedOrders-9@rev-5` [2. Scope S1]
- **Hand-off:** spec-to-code
- **Before:** Each actor is read through resolve_item_declaration
- **After:** derive_role_matrix splits the actor and derive_actor_slot takes a repository role's prefix off; resolve_item_declaration resolves the inputs and return alone; an actor of no known kind is listed undeclared too
- **Cause:** builder discovery
- **Reason:** The cited function reads no actor, and every item has to land in one place
- **Evidence:** `tools/loop/loop_items.py#derive_role_matrix`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-9
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
