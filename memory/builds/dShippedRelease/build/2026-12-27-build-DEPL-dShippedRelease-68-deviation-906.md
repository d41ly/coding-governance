# DEPL-dShippedRelease-68 deviation 906 — the cases stand in two worlds that exist, and the change is told on four files more

**Serves:** deviation DEPL-dShippedRelease-68

- **Departs from:** `DEPL-dShippedRelease-68@rev-5` [4, Files touched, 6 and 7]
- **Hand-off:** spec-to-code
- **Before:** The files are the lander, its suite, the driver, `deploy_items.py`, `deploy_fixture.py` and the verbs guide, with `engine-late-close` and `engine-late-close-held` as cases.
- **After:** `engine-late-close` names the case `engine-records` and `engine-late-close-held` the case `engine-close`. AC2 is the plant `records-after-close` of `deploy_items.py`, row 104 of the lander's suite. `help/deploy.md`, `help/landing.md`, the loop kit `README.md` and the suite's row in `selftest-budgets.txt` change too.
- **Cause:** builder discovery
- **Reason:** Each full bar pays for a new world, and both worlds already hold the landing a late close needs. The help pages said that `close` lands from the run branch, and a new row of the suite moves its budget.
- **Evidence:** `tools/loop/deploy_fixture.py#check_late_close`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-68
- **Made-by:** lease-dShippedRelease
- **Origin:** written
