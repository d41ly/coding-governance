# DEPL-dShippedRelease-26 deviation 1225 — under bar the platform this host is counts as no miss of the leg

**Serves:** deviation DEPL-dShippedRelease-26

- **Departs from:** `DEPL-dShippedRelease-26@rev-8` [2 S6]
- **Hand-off:** spec-to-code
- **Before:** The leg exits 1 on a red, or on a platform this host cannot reach.
- **After:** The platform whose `uname` names this host is printed `unverified`, since its bar is the one that is running, and does not red the leg. No record is written for it, so `verify` still exits 1 under `bar`. Gov's row runs the planted cases before the leg.
- **Cause:** builder discovery
- **Reason:** Its `launch` is empty by S1, so a literal reading reds the leg on every host. The record of that platform is DEPL-dShippedRelease-78's S61.
- **Evidence:** `tools/run-gates/platform_matrix.py#run_bar`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-26
- **Made-by:** lease-dShippedRelease
- **Origin:** written
