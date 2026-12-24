# TOOL-dFurnishedOrders-15 deviation 634 — two files the spec lists needed no edit

**Serves:** deviation TOOL-dFurnishedOrders-15

- **Departs from:** `TOOL-dFurnishedOrders-15@rev-5` [design]
- **Hand-off:** spec-to-code
- **Before:** the files-touched list names tools/roles/render_agents.py and tools/roles/handoff.py.
- **After:** neither is edited: the renderer reaches the arms through render_role_fields, and the two readers in handoff.py keep the refusal alone, as S1 says.
- **Cause:** builder discovery
- **Reason:** the factory sits under both callers, so the change is made once in the library.
- **Evidence:** `tools/roles/roles_lib.py#render_role_fields`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-15
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
