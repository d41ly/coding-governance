# TOOL-dFurnishedOrders-36 deviation 683 — a reader of the withheld names already exists

**Serves:** deviation TOOL-dFurnishedOrders-36

- **Departs from:** `TOOL-dFurnishedOrders-36@rev-2` [reuse audit]
- **Hand-off:** spec-to-code
- **Before:** The reuse audit finds no reader of the `project-owned` rows of a descriptor
- **After:** The step reads them through `derive_withheld_names` of its by-path govkit load, and turns the refusal of a descriptor that does not parse into its own exit
- **Cause:** builder discovery
- **Reason:** The function landed with TOOL-dLandedOwners-4, after the spec base
- **Evidence:** `tools/govkit/govkit.py#derive_withheld_names`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-36
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
