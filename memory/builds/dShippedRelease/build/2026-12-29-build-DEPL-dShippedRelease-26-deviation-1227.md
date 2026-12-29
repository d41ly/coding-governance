# DEPL-dShippedRelease-26 deviation 1227 — the template takes four new tokens and one repeated job

**Serves:** deviation DEPL-dShippedRelease-26

- **Departs from:** `DEPL-dShippedRelease-26@rev-8` [2 S8]
- **Hand-off:** spec-to-code
- **Before:** Two tokens join the kit row's `placeholders`, `PYTHON_FLOOR` and `ACTION_SETUP_PYTHON`.
- **After:** `PLATFORM` and `RUNS_ON` join them too. What stands below `jobs:` is one job, rendered once per platform, and `check` over the emitted file alone names the one pin it does not use.
- **Cause:** builder discovery
- **Reason:** A platform and its runner are values of the job, and each is held to an alphabet as the other values are.
- **Evidence:** `tools/integrations/ci/ci_emit.py#render_template`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-26
- **Made-by:** lease-dShippedRelease
- **Origin:** written
