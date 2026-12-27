# DEPL-dShippedRelease-58 deviation 892 — the parents verb already stood, and only its adapter row was missing

**Serves:** deviation DEPL-dShippedRelease-58

- **Departs from:** `DEPL-dShippedRelease-58@rev-4` [2, S1 and S2]
- **Hand-off:** spec-to-code
- **Before:** The set defines no `--deploy parents`, `--deploy land` or `--deploy recommend`, and the landed `record-door` adapter row is still there to retire.
- **After:** `--deploy parents` and the adapter rows of the other core items were landed by DEPL-dShippedRelease-4, which also retired `record-door`. This unit built `land` and `recommend`, and the rows of `parents`, `recommend` and `released`.
- **Cause:** builder discovery
- **Reason:** The spec was re-grounded before DEPL-dShippedRelease-4 was built, and that unit named the walk in the verbs guide and so needed the verb.
- **Evidence:** `tools/unattended/unattended.sh#run_deploy_verb`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-58
- **Made-by:** lease-dShippedRelease
- **Origin:** written
