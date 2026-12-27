# DEPL-dShippedRelease-15 deviation 922 — a rollback that cannot be shown to work halts the environment

**Serves:** deviation DEPL-dShippedRelease-15

- **Departs from:** `DEPL-dShippedRelease-15@rev-8` [2, S10]
- **Hand-off:** spec-to-code
- **Before:** rollback-and-ask runs the rollback, verifies again and ends rolled-back, and halts only where no commit was verified there.
- **After:** It ends halted, with the owner item, where the verify after the rollback is not green, where the engine refused or did not answer twice, and where deploy.runs is operator, which runs no engine from a pass.
- **Cause:** builder discovery
- **Reason:** A record that reads rolled-back over an environment whose check is red, or over an engine nobody ran, would let the next pass promote into it.
- **Evidence:** `tools/integrations/release.py#run_release_rollback`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-15
- **Made-by:** lease-dShippedRelease
- **Origin:** written
