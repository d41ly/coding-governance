# DEPL-dShippedRelease-101 deviation 1128 — the check on an update stood already, so the pass changes the rollback alone

**Serves:** deviation DEPL-dShippedRelease-101

- **Departs from:** `DEPL-dShippedRelease-101@rev-3` [2 S1, S2]
- **Hand-off:** spec-to-code
- **Before:** The pass makes _cmd_update run the check on the resolved commit, ahead of its first write, and writes the case source-update. Section 4 quotes a sentence of DEPL-dShippedRelease-62 S2.
- **After:** DEPL-dShippedRelease-62 landed the call, its place and that case. The pass changes which rollbacks are asked, adds the cases update-no-to and rollback-prior, and leaves source-update as it was. The quoted sentence was gone before the pass.
- **Cause:** builder discovery
- **Reason:** The parent was built after this spec was grounded.
- **Evidence:** `tools/govkit/govkit.py#_cmd_update`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-101
- **Made-by:** lease-dShippedRelease
- **Origin:** written
