# DEPL-dShippedRelease-23 deviation 804 — the item arm admits an expansion role on its registering row's program

**Serves:** deviation DEPL-dShippedRelease-23

- **Departs from:** `TOOL-dBoundRoles-1@rev-8` [S7]
- **Hand-off:** spec-to-code
- **Before:** an item whose actor `role:<slot>` names a role an expansion row registers, or a role whose `layer` is no core row, is a refusal naming the item and the role
- **After:** an expansion row registering a role may list `programs`, `kits` on `layer.distribution` and `release` on `layer.integrations`; an item whose tag's program a layer row registering its role lists under `programs` meets neither the registered-role refusal nor the not-core-layer refusal of `tools/loop/loop_items.py#check_item_roles`; the three refusals of AC6 are unchanged
- **Cause:** design defect
- **Reason:** cl-dClosedLoop-0433 gives the deployer two jobs that are items of its expansions, and S7 with AC6 refused every such item; the parent build is terminal, so this unit writes the change record that its ask DEPL-dShippedRelease-44 names
- **Evidence:** `tools/loop/loop_items.py#check_item_roles`, `tools/playbook/check_layers.py#check_layer_roles` and the plants `role-program`, `role-program-core` and `role-layer` of `tools/loop/loop_items.py#PLANTS`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** ask DEPL-dShippedRelease-44
- **Caused-by:** DEPL-dShippedRelease-23
- **Supersedes:** 2026-10-30-build-DEPL-dShippedRelease-23-deviation-231
- **Made-by:** lease-dShippedRelease
- **Origin:** written
