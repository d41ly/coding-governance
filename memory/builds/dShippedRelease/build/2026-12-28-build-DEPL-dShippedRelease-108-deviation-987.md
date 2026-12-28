# DEPL-dShippedRelease-108 deviation 987 — the walk names its commit and ends on deploy.close itself, so no close is typed after it

**Serves:** deviation DEPL-dShippedRelease-108

- **Departs from:** `DEPL-dShippedRelease-108@rev-4` [2 S4, 6 AC1]
- **Hand-off:** spec-to-code
- **Before:** The case runs `--deploy run <slug>` and then `--deploy close`, which records its transition.
- **After:** At the default it runs `--deploy run <slug> <sha>`, whose last item is `--deploy close`. That close prints `not placed`, passes, and finds the transition that the records landing of `deploy.unlease` put on the default branch. The walk under `owed` names no commit.
- **Cause:** builder discovery
- **Reason:** The verb reads an unnamed commit off the commit that wrote LANDING. In this case that one is the side of the prepared merge and not the landing, since the case makes no close before it lands. `--landed` prints the same command with the commit named. A close typed after a walk that ended would only say again what stands.
- **Evidence:** `tools/loop/deploy_fixture.py#check_landing_written`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-108
- **Made-by:** lease-dShippedRelease
- **Origin:** written
