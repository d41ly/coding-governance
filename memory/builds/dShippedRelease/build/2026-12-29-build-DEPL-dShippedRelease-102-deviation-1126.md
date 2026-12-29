# DEPL-dShippedRelease-102 deviation 1126 — the shell half is read for the one verb, as S1 says and section 4 does not

**Serves:** deviation DEPL-dShippedRelease-102

- **Departs from:** `DEPL-dShippedRelease-102@rev-3` [4 Evidence]
- **Hand-off:** spec-to-code
- **Before:** S1 walks every tracked shell file, and the Evidence gives the shell half to DEPL-dShippedRelease-125.
- **After:** A shell line that runs apply on a path to the deployer, or on GK or GOVKIT, lists its file. The verbs adopt and update, the lander's exception and the plants stay with DEPL-dShippedRelease-125.
- **Cause:** builder discovery
- **Reason:** The two statements cannot both hold, and a shell harness added before that unit would be refused at the first release unseen, which is what the goal closes.
- **Evidence:** `tools/govkit/harness_census.py#derive_deployer_spawns`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-102
- **Made-by:** lease-dShippedRelease
- **Origin:** written
