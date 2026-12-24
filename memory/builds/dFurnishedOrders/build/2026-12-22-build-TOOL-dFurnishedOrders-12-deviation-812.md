# TOOL-dFurnishedOrders-12 deviation 812 — a second reader of memory.project-map already judges the structural roles

**Serves:** deviation TOOL-dFurnishedOrders-12

- **Departs from:** `TOOL-dFurnishedOrders-12@rev-5` [10. Reuse audit]
- **Hand-off:** spec-to-code
- **Before:** The audit finds no role-set reader in the tree
- **After:** derive_role_set is built as specified, and the runtime kit's map-read count is left as it is, still judging a role by its write class
- **Cause:** builder discovery
- **Reason:** That counter names itself a stand-in until this slot lands, its kit is outside this unit's scope, and until it reads the set it counts no read by a role such as the researcher, which is handed no map
- **Evidence:** `tools/runtime/map_reads.py#check_map_in_slice`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-12
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
