# TOOL-dFurnishedOrders-24 deviation 721 — an arm's return with no establishes fails the schema and passes the return check

**Serves:** deviation TOOL-dFurnishedOrders-24

- **Departs from:** `TOOL-dFurnishedOrders-24@rev-4` [scope]
- **Hand-off:** spec-to-code
- **Before:** The shared member requires `establishes` of every outcome, a refusal and a probe included
- **After:** The schema requires it as the spec says, and `check_return` still refuses no refusal or probe for lacking it
- **Cause:** builder discovery
- **Reason:** No criterion asks the return check for it, the line a role file renders for an arm names no such field, and the refusal the runtime breaker writes carries none, so each such refusal would be sent back
- **Evidence:** `tools/runtime/breaker.py#write_breaker_return`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-24
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
