# DEPL-dShippedRelease-2 deviation 860 — the brief's DEPL-dShippedRelease-153 rides this unit: the deploy fixture runs its cases beside each other

**Serves:** deviation DEPL-dShippedRelease-2

- **Departs from:** `DEPL-dShippedRelease-2@rev-4` [4, Files touched]
- **Hand-off:** spec-to-code
- **Before:** The estimate gives `tools/loop/deploy_fixture.py` the cases of section 6 alone, and names no leg row.
- **After:** `run_every_case` runs `CASE_JOBS` cases at once, each in a process, an environment and a temp directory of its own, prints them whole and in the declared order, and names a case that crashed or passed `CASE_BOUND_S` as a miss. The `deploy items` ceiling is priced again, with `tools/gate-legs.json` rendered and the kickoff manifest stamped again for it.
- **Cause:** builder discovery
- **Reason:** The build brief hands this unit the ask, since the leg pays for the cases this unit adds.
- **Evidence:** `tools/loop/deploy_fixture.py#run_every_case`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-2
- **Made-by:** lease-dShippedRelease
- **Origin:** written
