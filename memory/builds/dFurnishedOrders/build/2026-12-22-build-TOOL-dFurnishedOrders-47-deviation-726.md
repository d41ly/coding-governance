# TOOL-dFurnishedOrders-47 deviation 726 — the arm as unit 44 landed it already grades the receipt on an exit 1

**Serves:** deviation TOOL-dFurnishedOrders-47

- **Departs from:** `TOOL-dFurnishedOrders-47@rev-2` [edges]
- **Hand-off:** spec-to-code
- **Before:** the arm fails on any nonzero exit, and this unit replaces that line and the refusal sentence
- **After:** this unit replaces the looser check unit 44 landed, exit 0 or 1 with a receipt file present, with the outcome rule of S1
- **Cause:** builder discovery
- **Reason:** unit 44 met the same exit while building and recorded it as its deviation 716; its check passes on the receipt written ahead of CONFIGURE, which S1 does not
- **Evidence:** `tools/govkit/selftest.py#scan_apply_outcome`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-47
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
