# TOOL-dFurnishedOrders-6 deviation 758 — a work order is judged only under exactly one marker

**Serves:** deviation TOOL-dFurnishedOrders-6

- **Departs from:** `TOOL-dFurnishedOrders-6@rev-5` [S2]
- **Hand-off:** spec-to-code
- **Before:** The hook reads the work order's marker through `extractHandoffMarker`, as one marker.
- **After:** The reader returns a list, and the hook judges a call only where the list holds one marker; none, or several, runs the call.
- **Cause:** builder discovery
- **Reason:** Which of two markers names the role and item cannot be decided at the call, and running is the direction the hook errs in.
- **Evidence:** `tools/hooks/scratch-guard.js#extractHandoffMarker`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-6
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
