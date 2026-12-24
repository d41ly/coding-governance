# TOOL-dFurnishedOrders-24 deviation 722 — the two readers of the schema's top level read its shared member

**Serves:** deviation TOOL-dFurnishedOrders-24

- **Departs from:** `TOOL-dFurnishedOrders-24@rev-4` [design]
- **Hand-off:** spec-to-code
- **Before:** The files list names `roles_lib.py`, its suite and its README, and a non-goal calls the rows line unchanged
- **After:** `handoff.py` cuts the rows line from the shared member and prints the same line, and `check_upstream_answers` and arm 62 of the adopter suite read the member too
- **Cause:** builder discovery
- **Reason:** Moving `establishes` and `upstream` into the shared member leaves nothing at the top level those readers cut from, so each would have raised
- **Evidence:** `tools/roles/handoff.py#print_return_schema`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-24
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
