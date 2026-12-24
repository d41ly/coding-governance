# TOOL-dFurnishedOrders-47 deviation 724 — the problem count is read from the total `apply` prints, not from its `govkit: ` lines

**Serves:** deviation TOOL-dFurnishedOrders-47

- **Departs from:** `TOOL-dFurnishedOrders-47@rev-2` [S2]
- **Hand-off:** spec-to-code
- **Before:** the arm counts the `govkit: ` lines `Report.emit` prints, without the total
- **After:** the count is the total, and the ids come from that many lines just before it
- **Cause:** builder discovery
- **Reason:** `Report.emit` prints its notes first under the same prefix, and a bare target draws one per unresolved pin, so a count of the lines is over the total AC1 holds the arm to; S8 and S9 of TOOL-dFurnishedOrders-52 read it the same way
- **Evidence:** `tools/govkit/govkit.py#Report.emit`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-47
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
