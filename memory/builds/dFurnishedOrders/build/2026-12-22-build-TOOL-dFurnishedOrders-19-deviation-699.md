# TOOL-dFurnishedOrders-19 deviation 699 — a refusal or a probe need carry neither rows field

**Serves:** deviation TOOL-dFurnishedOrders-19

- **Departs from:** `TOOL-dFurnishedOrders-19@rev-3` [scope]
- **Hand-off:** spec-to-code
- **Before:** Every return declares `establishes`, and a return handed rows answers each of them
- **After:** A return reading `refused` or `probe` may carry either field and is graded on what it carries, and is not required to carry them
- **Cause:** builder discovery
- **Reason:** Those two are read against their own arm's fields, a refusal has settled nothing, and unit 24 settles one schema branch per outcome
- **Evidence:** `tools/roles/roles_lib.py#load_return_arms`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-19
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
