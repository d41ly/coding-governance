# DEPL-dShippedRelease-61 deviation 1104 — read_install_from stood already, so S1 extends it

**Serves:** deviation DEPL-dShippedRelease-61

- **Departs from:** `DEPL-dShippedRelease-61@rev-4` [4 Inventory]
- **Hand-off:** spec-to-code
- **Before:** The function read_install_from is minted here, and DEPL-dShippedRelease-25 S3 holds the read as a literal at its call.
- **After:** The function DEPL-dShippedRelease-25 built under that name is extended by the variable. No call moved, and derive_install_source stays its one caller.
- **Cause:** builder discovery
- **Reason:** The parent unit landed the read as a function of the very name, with the rule for a target that has no commit in it.
- **Evidence:** `tools/govkit/govkit.py#derive_install_source`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-61
- **Made-by:** lease-dShippedRelease
- **Origin:** written
