# TOOL-dFurnishedOrders-8 deviation 613 — the gov-session role S8 and AC6 name is retired

**Serves:** deviation TOOL-dFurnishedOrders-8

- **Departs from:** `TOOL-dFurnishedOrders-8@rev-4` [scope]
- **Hand-off:** spec-to-code
- **Before:** S8 rewrites gov-session's second paragraph and AC6 greps gov-session.agent.md for re-verify.
- **After:** neither runs: no such file exists, and no role file under tools/roles/agents holds re-verify.
- **Cause:** builder discovery
- **Reason:** TOOL-dWellOiledMachine-42 retired the role after the spec's base, so the edit and the grep have no subject.
- **Evidence:** `tools/roles/roles_lib.py#load_roles` returns twelve slots and none is gov-session
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-8
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
