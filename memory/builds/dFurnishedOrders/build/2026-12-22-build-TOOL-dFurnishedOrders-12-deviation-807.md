# TOOL-dFurnishedOrders-12 deviation 807 — the role sets are read off the role files, never the role index

**Serves:** deviation TOOL-dFurnishedOrders-12

- **Departs from:** `TOOL-dFurnishedOrders-12@rev-5` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** S1 and AC1 derive `every-role` over the role index
- **After:** derive_role_set takes the catalogue in the shape load_roles returns, and render_map_slot hands it the roles kit's own role files
- **Cause:** builder discovery
- **Reason:** The index is rendered from those files and holds no field they lack, and a role a repository excludes from its composition would otherwise refuse every other role's work order
- **Evidence:** `tools/roles/roles_lib.py#derive_role_set`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-12
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
