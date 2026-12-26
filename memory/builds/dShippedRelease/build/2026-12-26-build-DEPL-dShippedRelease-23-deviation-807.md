# DEPL-dShippedRelease-23 deviation 807 — the README's catalogue rows are written by hand

**Serves:** deviation DEPL-dShippedRelease-23

- **Departs from:** `DEPL-dShippedRelease-23@rev-4` [S7]
- **Hand-off:** spec-to-code
- **Before:** the catalogue region of `tools/roles/README.md` is rendered by `check_roles.py --write`
- **After:** its `deploy` row and its `gov-deployer` row are written by hand in the renderer's shape, and the main loop runs `check_roles.py`, whose R11 compares the region
- **Cause:** builder discovery
- **Reason:** the hook refuses `check_roles.py` to the builder role
- **Evidence:** `tools/roles/check_roles.py#check_catalogue_region`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-23
- **Made-by:** lease-dShippedRelease
- **Origin:** written
