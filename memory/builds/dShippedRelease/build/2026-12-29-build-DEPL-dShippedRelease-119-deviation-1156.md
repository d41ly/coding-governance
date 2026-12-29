# DEPL-dShippedRelease-119 deviation 1156 — the predicate stood already, and a third name is excused

**Serves:** deviation DEPL-dShippedRelease-119

- **Departs from:** `DEPL-dShippedRelease-119@rev-4` [2 Scope S1 to S3]
- **Hand-off:** spec-to-code
- **Before:** This unit builds both arms, and CENSUS_NOT_A_SPAWN stays get and run_git.
- **After:** DEPL-dShippedRelease-102 landed both arms and the constants. This unit adds the plants, --selftest and the pin. CENSUS_NOT_A_SPAWN keeps run_fixture_git, and a plant holds each of the three names.
- **Cause:** builder discovery
- **Reason:** tools/improve/selftest.py runs git's own apply through run_fixture_git, so without that row the census asks a non-spawn for a declaration.
- **Evidence:** `tools/govkit/harness_census.py#CENSUS_PLANTS`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-119
- **Made-by:** lease-dShippedRelease
- **Origin:** written
