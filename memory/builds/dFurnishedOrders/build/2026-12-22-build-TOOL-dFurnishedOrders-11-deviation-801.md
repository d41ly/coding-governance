# TOOL-dFurnishedOrders-11 deviation 801 — the product class is read off the role the render composes

**Serves:** deviation TOOL-dFurnishedOrders-11

- **Departs from:** `TOOL-dFurnishedOrders-11@rev-8` [8. Open questions]
- **Hand-off:** spec-to-code
- **Before:** The roles that take the legacy slot are read off the rendered role index
- **After:** They are read off the writes key of the role file the render already holds, which the index is rendered from
- **Cause:** builder discovery
- **Reason:** The render reads no index, and a stale one would give a role the wrong slots
- **Evidence:** `tools/roles/handoff.py#render_handoff`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-11
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
