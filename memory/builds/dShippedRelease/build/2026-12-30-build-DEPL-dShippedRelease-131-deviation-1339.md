# DEPL-dShippedRelease-131 deviation 1339 — the world of the case

**Serves:** deviation DEPL-dShippedRelease-131

- **Departs from:** `DEPL-dShippedRelease-131@rev-4` [6 AC1 to AC3, 7]
- **Hand-off:** spec-to-code
- **Before:** The cases are added to the fixture, the walk's end being `--deploy close`.
- **After:** `review-owed-linear-history` is a case with a world of its own, a landing pushed with no prepared merge and walked by the driver, before the reason and after it, to its close. The check of DEPL-dShippedRelease-125 AC21 moves there out of `core-routes`, the longest case. `review-none-pin-answers` is a name of it, and AC3's reports are rows in it.
- **Cause:** builder discovery
- **Reason:** A close needs a landing that the driver can walk, which the world of the core routes has not.
- **Evidence:** `tools/loop/deploy_fixture.py#check_linear_landing`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-131
- **Made-by:** lease-dShippedRelease
- **Origin:** written
