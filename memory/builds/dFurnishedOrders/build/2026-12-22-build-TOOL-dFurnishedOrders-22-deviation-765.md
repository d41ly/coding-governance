# TOOL-dFurnishedOrders-22 deviation 765 — reads spells its slots as field tags

**Serves:** deviation TOOL-dFurnishedOrders-22

- **Departs from:** `TOOL-dFurnishedOrders-22@rev-3` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** The role files spell a slot `input:spec` in their `reads` line, so an entry is compared with it as written
- **After:** The `reads` lines spell `field.input.spec`, so the check folds them through `parse_read_key`, while `subject-reads` keeps the `input:` spelling and refuses the other
- **Cause:** builder discovery
- **Reason:** The index carries an entry as written and the hook compares it with a work order heading, which is spelled `input:`
- **Evidence:** `tools/roles/roles_lib.py#parse_read_key`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-22
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
