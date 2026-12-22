# TOOL-dFurnishedOrders-5 deviation 627 — render_agents.py --check wrote the tree it was asked to grade

**Serves:** deviation TOOL-dFurnishedOrders-5

- **Departs from:** `TOOL-dFurnishedOrders-5@rev-5` [design]
- **Hand-off:** spec-to-code
- **Before:** the spec builds on the render_agents.py unit 8 left and names no defect in it.
- **After:** run_mode keeps its own mode in one name and the instructions.slices value in another, so --check again writes nothing and exits 1 on a drifted agent file.
- **Cause:** builder discovery
- **Reason:** unit 8 assigned the slices value to the parameter naming the run's mode, so every --check ran as --write and exited 0, and the render AC3 observes could not be graded.
- **Evidence:** `tools/roles/render_agents.py#run_mode`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-5
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
