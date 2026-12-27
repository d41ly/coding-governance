# DEPL-dShippedRelease-4 deviation 875 — the driver gains --deploy parents, so the walk before a landing holds on a parent

**Serves:** deviation DEPL-dShippedRelease-4

- **Departs from:** `DEPL-dShippedRelease-4@rev-8` [2, S1 and S15]
- **Hand-off:** spec-to-code
- **Before:** S1 gives the driver no verb for item.deploy.parents until DEPL-dShippedRelease-58, so the walk before a landing prints it unarmed and goes on, and S15 has the guide name that walk in place of the loop kit's own verb.
- **After:** `--deploy parents <slug>` runs the loop kit's `deploy_items.py parents`, so `--deploy run <slug> --to-land` stops on a parent that has not landed. Its adapter row stays DEPL-dShippedRelease-58's.
- **Cause:** builder discovery
- **Reason:** The guide told a run to ask its parents before it closes. Naming a walk that skips the question would have taken the hold away until a later unit lands.
- **Evidence:** `tools/unattended/unattended.sh#run_deploy_verb`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-4
- **Made-by:** lease-dShippedRelease
- **Origin:** written
