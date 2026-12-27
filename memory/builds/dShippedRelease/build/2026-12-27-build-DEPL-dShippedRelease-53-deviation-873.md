# DEPL-dShippedRelease-53 deviation 873 — the pages that state the exit of deploy.core move with it

**Serves:** deviation DEPL-dShippedRelease-53

- **Departs from:** `DEPL-dShippedRelease-53@rev-5` [4, Files touched]
- **Hand-off:** spec-to-code
- **Before:** Three files are touched, and user docs are N/A.
- **After:** `help/deploy.md`, `tools/loop/README.md`, `tools/unattended/VERBS.template.md` and its installed copy `memory/guides/UNATTENDED-VERBS.md` state the `record pending` tail too.
- **Cause:** builder discovery
- **Reason:** Each said that exit 0 means the answer is on the record, which is no longer so before the record exists. No open unit holds any of the four.
- **Evidence:** `tools/loop/deploy_items.py#run_deploy_core`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-53
- **Made-by:** lease-dShippedRelease
- **Origin:** written
