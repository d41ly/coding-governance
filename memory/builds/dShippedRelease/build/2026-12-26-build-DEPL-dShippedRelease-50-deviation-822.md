# DEPL-dShippedRelease-50 deviation 822 — the loop kit's README states the exemption and the narrowed row

**Serves:** deviation DEPL-dShippedRelease-50

- **Departs from:** `DEPL-dShippedRelease-50@rev-4` [4, Files touched]
- **Hand-off:** spec-to-code
- **Before:** the change touches `tools/loop/deploy_items.py` and `help/loop.md`.
- **After:** it also touches `tools/loop/README.md`, held by no open unit.
- **Cause:** builder discovery
- **Reason:** the module's docstring sends its reader to that README for the reads and for what they do not check, and both moved.
- **Evidence:** `tools/loop/deploy_items.py#run_deploy_parents`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-50
- **Made-by:** lease-dShippedRelease
- **Origin:** written
