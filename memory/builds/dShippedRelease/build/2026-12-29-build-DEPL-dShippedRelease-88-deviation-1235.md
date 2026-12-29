# DEPL-dShippedRelease-88 deviation 1235 — the opting case drives update too, where an unsatisfied row of exit 0 is refused

**Serves:** deviation DEPL-dShippedRelease-88

- **Departs from:** `DEPL-dShippedRelease-88@rev-6` [6 AC2]
- **Hand-off:** spec-to-code
- **Before:** The case `apply-opting` drives `apply`, which would print `landed-but-inert` where a row of exit 0 is not satisfied, and the kit reports `adopted`.
- **After:** The case drives `apply` and two updates: one over a pin that moved, which is accepted, and one whose render exits 0 over no file, which is refused. This kit reads `landed-unmeasured`, since its `[check]` states a reason and no argv.
- **Cause:** builder discovery
- **Reason:** `apply` refuses no exit of 0 by its row, and both words come from a check the kit does not have, so neither can be seen there. The one place that refuses such a row is the render of `update`.
- **Evidence:** `tools/govkit/govkit.py#run_kit_check`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-88
- **Made-by:** lease-dShippedRelease
- **Origin:** written
