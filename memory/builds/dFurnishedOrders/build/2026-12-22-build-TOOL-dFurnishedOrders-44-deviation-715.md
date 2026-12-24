# TOOL-dFurnishedOrders-44 deviation 715 — the lines the spec cites have moved

**Serves:** deviation TOOL-dFurnishedOrders-44

- **Departs from:** `TOOL-dFurnishedOrders-44@rev-2` [S1]
- **Hand-off:** spec-to-code
- **Before:** S1 and section 10 cite `run`, `DEPLOY_FULL`, `resolve_prefix_token` and the `--all` branch of the deployer engine by line
- **After:** each is reached by name
- **Cause:** builder discovery
- **Reason:** units landed since the base of the spec moved every line it cites
- **Evidence:** `tools/govkit/selftest.py#run`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-44
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
