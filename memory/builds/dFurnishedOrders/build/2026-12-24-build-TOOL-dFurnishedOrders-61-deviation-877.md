# TOOL-dFurnishedOrders-61 deviation 877 — check reads the wrong-typed descriptors of AC10 over an installed target

**Serves:** deviation TOOL-dFurnishedOrders-61

- **Departs from:** `TOOL-dFurnishedOrders-61@rev-2` [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** AC10 runs both apply and check over one set of scratch targets, and wants no install receipt after apply
- **After:** The check half was read over a target installed first, its deploy.toml then rewritten to hold each value; the apply half over fresh targets. AC12 was read the same way
- **Cause:** builder discovery
- **Reason:** check reports NOT LANDED and stops before it loads the descriptor where the target holds no receipt, so on a target whose apply was refused it can name no key
- **Evidence:** `tools/govkit/govkit.py#cmd_check`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-61
- **Made-by:** owner
- **Origin:** written
