# TOOL-dFurnishedOrders-20 deviation 823 — a problem whose ref ends in no 12-hex id is counted malformed

**Serves:** deviation TOOL-dFurnishedOrders-20

- **Departs from:** `TOOL-dFurnishedOrders-20@rev-5` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** Section 4 counts only a record with no subject line as malformed
- **After:** A record whose last ref component is not 12 hex digits is counted malformed too and handed nowhere
- **Cause:** builder discovery
- **Reason:** The id becomes an allowed value of the return schema and one token of a row, so an id the register's writer never makes would be handed as a row no return could answer or a line that parses as another
- **Evidence:** `tools/unattended/unattended.sh#read_problems_for`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-20
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
