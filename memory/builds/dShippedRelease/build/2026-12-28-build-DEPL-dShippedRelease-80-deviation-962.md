# DEPL-dShippedRelease-80 deviation 962 — the log is of each call of the driver's own trigger, which runs, and not of a stub

**Serves:** deviation DEPL-dShippedRelease-80

- **Departs from:** `DEPL-dShippedRelease-80@rev-6` [6 AC1, AC2, AC3, AC4]
- **Hand-off:** spec-to-code
- **Before:** The criteria read a stub log for `--trigger`.
- **After:** The case logs each call that `run_deploy_review` makes of the driver trigger, and the call goes through to this tree's own driver. The walk of AC1 is asked through the driver, and its whole output is compared, which would hold the line that a fired trigger prints.
- **Cause:** builder discovery
- **Reason:** A stub proves less: it would fire over a landing that the real trigger refuses. The other cases of this fixture drive the real driver too.
- **Evidence:** `tools/loop/deploy_fixture.py#check_review_first_walk`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-80
- **Made-by:** lease-dShippedRelease
- **Origin:** written
