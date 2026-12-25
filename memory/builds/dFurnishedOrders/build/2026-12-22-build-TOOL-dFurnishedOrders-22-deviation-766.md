# TOOL-dFurnishedOrders-22 deviation 766 — the loop kit writes the field too

**Serves:** deviation TOOL-dFurnishedOrders-22

- **Departs from:** `TOOL-dFurnishedOrders-22@rev-3` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** The files list holds the roles kit, its help page and the renders
- **After:** The role factory and the repository role fixture of the loop kit carry the field as well
- **Cause:** builder discovery
- **Reason:** The field is required on every role, so a role the factory writes and the planted repository role would each be refused without it
- **Evidence:** `tools/loop/factories.py#write_role`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-22
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
