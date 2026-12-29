# DEPL-dShippedRelease-7 deviation 1115 — the route is a pure answer, and an item that was not raised is exit 1

**Serves:** deviation DEPL-dShippedRelease-7

- **Departs from:** `DEPL-dShippedRelease-7@rev-5` [2 Scope S4]
- **Hand-off:** spec-to-code
- **Before:** derive_on_behind_route(verdict, behind, root) acts past the bound.
- **After:** derive_on_behind_route(verdict, root) answers the route and write_behind_item(root, newest) raises the item; a raise that failed is exit 1, so the cadence asks again, and an absent runtime kit stays exit 0.
- **Cause:** builder discovery
- **Reason:** The route needs no count and the item needs the newest tag. An owner nobody asked must not read as a clean run.
- **Evidence:** `tools/run-gates/check_currency.py#write_behind_item`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-7
- **Made-by:** lease-dShippedRelease
- **Origin:** written
