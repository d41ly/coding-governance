# DEPL-dShippedRelease-51 deviation 920 — the workflows kit's descriptor names the loop kit among the kits it resolves

**Serves:** deviation DEPL-dShippedRelease-51

- **Departs from:** `DEPL-dShippedRelease-51@rev-4` [4, Files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched names the pin module, the deploy fixture and the workflows README alone.
- **After:** The workflows kit's descriptor also declares resolves = ["loop"].
- **Cause:** builder discovery
- **Reason:** The kit descriptor check reds a kit whose shipped file calls resolve_kit_dir for a kit its descriptor leaves out, and the pin now makes that call for the loop kit.
- **Evidence:** `tools/playbook/kit_factory.py#check_sibling_edges`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-51
- **Made-by:** lease-dShippedRelease
- **Origin:** written
