# TOOL-dFurnishedOrders-61 deviation 879 — a deploy prefix of a single dot lands the kits at the root and apply then exits 1

**Serves:** deviation TOOL-dFurnishedOrders-61

- **Departs from:** `TOOL-dFurnishedOrders-61@rev-2` [8. Open questions]
- **Hand-off:** spec-to-code
- **Before:** F3 weighs an empty prefix and a new root value, and says deploy.toml cannot express a root install
- **After:** The runbook says so, as AC7 wants. The value . was probed too: apply writes the kits at the repository root with a ./ before each path, then exits 1 because no gate leg's argv matches a tracked path
- **Cause:** builder discovery
- **Reason:** The sentence holds, since no value gives an install that completes, but apply does not refuse the dot by name and leaves a receipt behind
- **Evidence:** `tools/govkit/upgrade_steps.py#target_context`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-61
- **Made-by:** owner
- **Origin:** written
