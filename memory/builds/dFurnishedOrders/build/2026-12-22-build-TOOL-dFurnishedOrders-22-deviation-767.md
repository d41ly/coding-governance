# TOOL-dFurnishedOrders-22 deviation 767 — the cited line ranges have moved

**Serves:** deviation TOOL-dFurnishedOrders-22

- **Departs from:** `TOOL-dFurnishedOrders-22@rev-3` [10. Reuse audit]
- **Hand-off:** spec-to-code
- **Before:** The seams are cited by line range at the base of the spec
- **After:** The same seams were extended by symbol, `render_roles_index` and the reads walk of `check_roles`
- **Cause:** builder discovery
- **Reason:** Earlier units of the run moved the lines, and the symbols still hold the seams
- **Evidence:** `tools/roles/render_agents.py#render_roles_index`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-22
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
