# TOOL-dFurnishedOrders-60 deviation 873 — check reads the wrong-typed descriptors of AC14 over an installed target

**Serves:** deviation TOOL-dFurnishedOrders-60

- **Departs from:** `TOOL-dFurnishedOrders-60@rev-3` [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** AC14 runs both apply and check over one set of scratch targets, and wants no install receipt after apply
- **After:** The check half was read over a target installed first, its deploy.toml then rewritten to hold each value; the apply half over fresh targets
- **Cause:** builder discovery
- **Reason:** check reports NOT LANDED and stops before it loads the descriptor where the target holds no receipt, so on a target whose apply was refused it can name no key
- **Evidence:** `tools/govkit/govkit.py#cmd_check`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-60
- **Made-by:** owner
- **Origin:** written
