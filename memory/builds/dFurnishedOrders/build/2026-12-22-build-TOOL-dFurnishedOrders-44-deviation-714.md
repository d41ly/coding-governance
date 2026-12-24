# TOOL-dFurnishedOrders-44 deviation 714 — the target factory the spec names is `build_target`

**Serves:** deviation TOOL-dFurnishedOrders-44

- **Departs from:** `TOOL-dFurnishedOrders-44@rev-2` [S1]
- **Hand-off:** spec-to-code
- **Before:** S1 and section 10 build the scratch target with `make_target` of the deployer suite
- **After:** the arm builds it with `build_target`, the factory the suite imports
- **Cause:** builder discovery
- **Reason:** no `make_target` exists; the suite takes its scratch targets from one shared factory
- **Evidence:** `tools/govkit/fixture_target.py#build_target`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-44
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
