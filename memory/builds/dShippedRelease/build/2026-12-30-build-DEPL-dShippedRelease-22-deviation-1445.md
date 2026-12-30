# DEPL-dShippedRelease-22 deviation 1445 — the emitted workflow measures the releases behind before it runs the bar

**Serves:** deviation DEPL-dShippedRelease-22

- **Departs from:** `DEPL-dShippedRelease-8@rev-9` [2 S2]
- **Hand-off:** spec-to-code
- **Before:** The one job of the emitted workflow checks out with the full history and runs the repository's merge bar.
- **After:** A step between the two runs `check_currency.py measure --record-only` of the project's own run-gates kit. It is left out where that file is absent, and its exit never ends the job.
- **Cause:** builder discovery
- **Reason:** The closing review's H5: the currency leg reads a record of its own clone, a runner's clone holds none, and under `currency.on-behind = "red"` every job was red for a reason unrelated to the commit.
- **Evidence:** `tools/integrations/ci/ci_emit.py#run_measure_plants`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-22
- **Made-by:** lease-dShippedRelease
- **Origin:** written
