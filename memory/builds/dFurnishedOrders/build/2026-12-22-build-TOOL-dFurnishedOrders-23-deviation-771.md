# TOOL-dFurnishedOrders-23 deviation 771 — the reads slots are folded from field tags

**Serves:** deviation TOOL-dFurnishedOrders-23

- **Departs from:** `TOOL-dFurnishedOrders-23@rev-3` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** S3 reads each `input:` slot off the `reads` line of the role as written
- **After:** The arm folds each entry of the `reads` line through `parse_read_key`, since the line spells `field.input.spec` and the index carries no `reads`
- **Cause:** builder discovery
- **Reason:** The role files moved to the field tag spelling before this pass, while a work order heading and `subject-reads` keep `input:`
- **Evidence:** `tools/roles/roles_lib.py#parse_read_key`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-23
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
