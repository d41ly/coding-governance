# TOOL-dFurnishedOrders-45 deviation 861 — the refused-prefix case of unit 40 AC2 has no control copy

**Serves:** deviation TOOL-dFurnishedOrders-45

- **Departs from:** `TOOL-dFurnishedOrders-45@rev-3` [scope]
- **Hand-off:** spec-to-code
- **Before:** S5 has each arm of unit 40 AC2 run a control copy lacking only `unattended-unit.js` and expect exit 0
- **After:** the first target of unit 40 AC2 has that control, and its refused-prefix case has none
- **Cause:** builder discovery
- **Reason:** that case exits 1 because the prefix is refused before any scan, so its exit does not depend on the plant and a copy lacking the name exits 1 too
- **Evidence:** `tools/govkit/selftest.py#check_retired_args_step`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-45
- **Made-by:** owner
- **Origin:** written
