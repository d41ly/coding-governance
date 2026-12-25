# TOOL-dFurnishedOrders-40 deviation 688 — the root widening the goal reports was already closed when this unit was built

**Serves:** deviation TOOL-dFurnishedOrders-40

- **Departs from:** `TOOL-dFurnishedOrders-40@rev-2` [goal]
- **Hand-off:** spec-to-code
- **Before:** a merged or seed row at the root makes the root a kit home, so AC1 fails on the tree this unit starts from
- **After:** the base tree already refuses a root row as a home, so AC1 passes there; AC3 and the refused prefix of AC2 fail there, and AC1 fails on the row-directory rule with no root exception
- **Cause:** builder discovery
- **Reason:** deviation 682 of TOOL-dFurnishedOrders-36 built the root exception ahead of this unit, which replaces the whole row-directory rule
- **Evidence:** `tools/govkit/selftest.py#check_retired_args_step`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-40
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
