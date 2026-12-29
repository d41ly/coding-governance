# DEPL-dShippedRelease-61 deviation 1105 — the deployer suite says any-commit in main, not in run

**Serves:** deviation DEPL-dShippedRelease-61

- **Departs from:** `DEPL-dShippedRelease-61@rev-4` [7 New arm]
- **Hand-off:** spec-to-code
- **Before:** The failing case is the assignment cut from the run helper of tools/govkit/selftest.py.
- **After:** The assignment is made once in main, beside GOVKIT_NO_REMOTE_PROBE, and once in STEPS_ENV, which is copied at import. The failing case is either of them cut, read by check_install_override.
- **Cause:** builder discovery
- **Reason:** Other helpers of the suite spawn the deployer from a copy of the process environment, and one arm calls it in process. An assignment in the one helper would leave them refused from the first tag on.
- **Evidence:** `tools/govkit/selftest.py#check_install_override`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-61
- **Made-by:** lease-dShippedRelease
- **Origin:** written
