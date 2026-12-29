# DEPL-dShippedRelease-102 deviation 1124 — the argv written in place is read too, and a keyword argument is not

**Serves:** deviation DEPL-dShippedRelease-102

- **Departs from:** `DEPL-dShippedRelease-102@rev-3` [2 Scope S1]
- **Hand-off:** spec-to-code
- **Before:** A file is listed where a call's string arguments include the literal apply.
- **After:** A call counts by a positional string, or by an argv written in place in a call that starts a process, its first word not git. CENSUS_VERBS and CENSUS_SPAWN_CALLS, which DEPL-dShippedRelease-119 names, are built here; its plants and --selftest are not.
- **Cause:** builder discovery
- **Reason:** tools/govkit/upgrade_walk.py, which AC1 lists, spells its spawn as a list, and reading every nested or keyword string lists files that spawn nothing.
- **Evidence:** `tools/govkit/harness_census.py#check_deployer_spawn`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-102
- **Made-by:** lease-dShippedRelease
- **Origin:** written
