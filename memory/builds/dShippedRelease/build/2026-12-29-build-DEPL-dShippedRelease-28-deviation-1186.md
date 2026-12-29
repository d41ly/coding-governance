# DEPL-dShippedRelease-28 deviation 1186 — the scan composes in its own process and also asks git

**Serves:** deviation DEPL-dShippedRelease-28

- **Departs from:** `DEPL-dShippedRelease-28@rev-5` [5]
- **Hand-off:** spec-to-code
- **Before:** The scan spawns check_roles.py --print-rows, overlay_rows.py compose and policy.py get, and nothing else.
- **After:** It calls the composition as a function, so it spawns no compose, and it runs git for the rows at HEAD and the tracked rulings. A `--rule` also asks git for the state of the tree.
- **Cause:** builder discovery
- **Reason:** The module sits in the same kit as the composition. A process for each read would cost the owner and each fixture case more, and answer the same.
- **Evidence:** `tools/playbook/adopt_declarations.py#Tree`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-28
- **Made-by:** lease-dShippedRelease
- **Origin:** written
