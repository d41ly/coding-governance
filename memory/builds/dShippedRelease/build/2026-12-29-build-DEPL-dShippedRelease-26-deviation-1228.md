# DEPL-dShippedRelease-26 deviation 1228 — a tree declares its own floor and no receipt still refuses

**Serves:** deviation DEPL-dShippedRelease-26

- **Departs from:** `DEPL-dShippedRelease-26@rev-8` [6 AC11]
- **Hand-off:** spec-to-code
- **Before:** The fixture is rendered from gov's own tree with no receipt.
- **After:** The floor is the receipt's, else what the target's own tree declares, by `read_python_floor`. The fixture of that case keeps a receipt that holds the prefix and no floor, as gov's own does.
- **Cause:** builder discovery
- **Reason:** The render reads the install prefix from the receipt, and refuses with none, since DEPL-dShippedRelease-8. Reading gov's floor for a target that lacks the field would hide the refusal of AC10.
- **Evidence:** `tools/integrations/ci/ci_emit.py#read_render_floor`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-26
- **Made-by:** lease-dShippedRelease
- **Origin:** written
