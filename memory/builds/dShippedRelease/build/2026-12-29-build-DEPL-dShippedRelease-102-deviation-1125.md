# DEPL-dShippedRelease-102 deviation 1125 — a third name is excused, and an excused or a listed name that is gone is a finding

**Serves:** deviation DEPL-dShippedRelease-102

- **Departs from:** `DEPL-dShippedRelease-102@rev-3` [4 Inventory]
- **Hand-off:** spec-to-code
- **Before:** CENSUS_NOT_A_SPAWN holds the literals get and run_git.
- **After:** It holds run_fixture_git too, each name with its reason, and CENSUS_PAGE_RUNNERS does the same. A name no file calls, and a listed file that is gone, are findings.
- **Cause:** builder discovery
- **Reason:** tools/improve/selftest.py landed since and runs git's own apply through that name, and an excuse for a name that is gone would hide the next file to take it.
- **Evidence:** `tools/improve/selftest.py#run_fixture_git`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-102
- **Made-by:** lease-dShippedRelease
- **Origin:** written
