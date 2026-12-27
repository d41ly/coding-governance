# DEPL-dShippedRelease-58 deviation 895 — the recommend verb takes the landed commit, and has states the spec leaves out

**Serves:** deviation DEPL-dShippedRelease-58

- **Departs from:** `DEPL-dShippedRelease-58@rev-4` [2, S1]
- **Hand-off:** spec-to-code
- **Before:** `--deploy recommend <slug>` exits as its callee does, commits its record, and names one that stands.
- **After:** It takes the landed commit as the items after the landing do, prints the dark line while `RUN_CLAIMS` is off, and exits 2 with nothing scored over an index holding other staged changes. A record left staged by a killed run or a refused commit is committed by the next run.
- **Cause:** builder discovery
- **Reason:** The compare with the landed tree needs that commit, a dark build has no records landing to carry the record, and a commit of the record alone cannot be made over another staged change.
- **Evidence:** `tools/unattended/unattended.sh#run_deploy_recommend`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-58
- **Made-by:** lease-dShippedRelease
- **Origin:** written
