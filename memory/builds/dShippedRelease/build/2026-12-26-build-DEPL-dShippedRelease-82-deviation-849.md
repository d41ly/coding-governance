# DEPL-dShippedRelease-82 deviation 849 — the walk is the parents verb, since --to-land is not in this tree

**Serves:** deviation DEPL-dShippedRelease-82

- **Departs from:** `DEPL-dShippedRelease-82@rev-3` [2, S1; 6, AC2]
- **Hand-off:** spec-to-code
- **Before:** The case runs --deploy run <slug> --to-land, and VERBS.template.md states the flip ahead of that command.
- **After:** The case runs `deploy_items.py parents --build fixture`, and `tools/unattended/VERBS.template.md` states the flip ahead of that verb.
- **Cause:** builder discovery
- **Reason:** The driver holds no --deploy run: DEPL-dShippedRelease-4 builds it later, and DEPL-dShippedRelease-58 S3 states the order there. The verb is the program that walk runs for its parents item, so the hold and the pass are the same reads, and the guide names no command a reader cannot run.
- **Evidence:** `tools/loop/deploy_items.py#run_deploy_parents`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-82
- **Made-by:** lease-dShippedRelease
- **Origin:** written
