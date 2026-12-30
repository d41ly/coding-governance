# DEPL-dShippedRelease-78 deviation 1299 — a step whose command is a recipe says so by its exit

**Serves:** deviation DEPL-dShippedRelease-78

- **Departs from:** `DEPL-dShippedRelease-78@rev-15` [2 S19, 6 AC12]
- **Hand-off:** spec-to-code
- **Before:** A step whose `up` is a recipe prints it and stops the walk as `attended`.
- **After:** The up and the down of such a step exit 3, `RECIPE_EXIT`, and `attend` stops there with no item and the step's row as it stood. The case is `backlog-step` under `--stub terminal`.
- **Cause:** builder discovery
- **Reason:** Nothing told a recipe from a command that failed, and DEPL-dShippedRelease-17 raised `step-failed` for it. A key of the step's row would change the grammar of every step.
- **Evidence:** `tools/govkit/upgrade_steps.py#RECIPE_EXIT`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-78
- **Made-by:** lease-dShippedRelease
- **Origin:** written
