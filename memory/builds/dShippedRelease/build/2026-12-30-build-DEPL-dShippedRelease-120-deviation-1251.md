# DEPL-dShippedRelease-120 deviation 1251 — the kit has a second accepted stop, and the two agree about each path

**Serves:** deviation DEPL-dShippedRelease-120

- **Departs from:** `DEPL-dShippedRelease-120@rev-6` [4 Evidence]
- **Hand-off:** spec-to-code
- **Before:** The row of exit 3 is the kit's one stop, so the matrix's rule on two accepted stops of one descriptor does not meet it.
- **After:** The row `ci-file-not-ours` at exit 4 is a second one, and the rule reads the pair. Both name the emitter as present and neither requires what the other forbids. The row of exit 0 carries no `ok` and is no stop.
- **Cause:** builder discovery
- **Reason:** DEPL-dShippedRelease-89 gave a workflow of the project's own its exit after this spec was written.
- **Evidence:** `tools/govkit/matrix.py#check_outcome_probes`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-120
- **Made-by:** lease-dShippedRelease
- **Origin:** written
