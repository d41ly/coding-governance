# DEPL-dShippedRelease-78 deviation 1387 — a hook that was not wired is a finding, but for a target that took no settings-merge kit

**Serves:** deviation DEPL-dShippedRelease-78

- **Departs from:** `DEPL-dShippedRelease-27@rev-9` [2 S8]
- **Hand-off:** spec-to-code
- **Before:** `run_fragment_merges` prints one line where a harness's settings file is not written, and the run ends as if it had been.
- **After:** Each of its four ways out adds a row to a list of the caller's. `update` and `apply` fail on each row, and `install` puts each on its order. A target that claims no settings-merge kit is the exception: `update` and `apply` print its line and keep their exit, and `install` puts it on the order.
- **Cause:** builder discovery
- **Reason:** The review asks a finding of all four. The runtime kit's `requires_if` declares that its fragments land unwired where settings-merge is not selected, and `apply --kits check-wiring` is asserted to end at exit 0 by the acceptance matrix, so that choice is no fault of a run.
- **Evidence:** `tools/govkit/govkit.py#run_fragment_merges`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-78
- **Made-by:** lease-dShippedRelease
- **Origin:** written
