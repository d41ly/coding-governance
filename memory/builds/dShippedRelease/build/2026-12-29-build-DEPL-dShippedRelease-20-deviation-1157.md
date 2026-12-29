# DEPL-dShippedRelease-20 deviation 1157 — a hook's row holds its reason, and the memory-tree one reads the kit token

**Serves:** deviation DEPL-dShippedRelease-20

- **Departs from:** `DEPL-dShippedRelease-20@rev-4` [4 Design The hooks]
- **Hand-off:** spec-to-code
- **Before:** A row of KIT_HOOKS is four values, {prefix} is the only token, and read_kit_hooks returns the rows that apply.
- **After:** A row has the reason as its fifth value. The memory-tree command reads {kit}, as that kit's own files land. read_kit_hooks answers the rows and the notes.
- **Cause:** builder discovery
- **Reason:** render_attended_order takes a reason and nothing held one. An install may set kit.memory-tree.kit, and the path by {prefix} would then name no file.
- **Evidence:** `tools/govkit/govkit.py#KIT_HOOKS`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-20
- **Made-by:** lease-dShippedRelease
- **Origin:** written
