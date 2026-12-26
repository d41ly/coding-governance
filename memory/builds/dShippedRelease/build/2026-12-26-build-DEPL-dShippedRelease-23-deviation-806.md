# DEPL-dShippedRelease-23 deviation 806 — the role and workflow rows are written by hand, not by the two factories

**Serves:** deviation DEPL-dShippedRelease-23

- **Departs from:** `DEPL-dShippedRelease-23@rev-4` [S3]
- **Hand-off:** spec-to-code
- **Before:** `core.py new workflow` and `core.py new role` write the role file and the two `deploy` rows
- **After:** the role file, the row of `tools/roles/workflows.toml` and the row of `tools/loop/loop.toml` are written by hand in the shape the factories write
- **Cause:** builder discovery
- **Reason:** each factory runs `check_roles.py`, a gate the builder role is refused, and puts its files back on a red; a workflow entry naming a role with no file reds R8 and a role naming a workflow with no entry is refused, so neither can go first
- **Evidence:** `tools/loop/factories.py#write_kind_instance` and `tools/loop/factories.py#write_role`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-23
- **Made-by:** lease-dShippedRelease
- **Origin:** written
