# DEPL-dShippedRelease-4 deviation 878 — an owner item keeps no mailbox open

**Serves:** deviation DEPL-dShippedRelease-4

- **Departs from:** `DEPL-dShippedRelease-4@rev-8` [2, S11]
- **Hand-off:** spec-to-code
- **Before:** S11 has `check_unleased` hold while any ref under the build's mail namespace remains.
- **After:** `check_unleased` passes over a mail ref whose every message is an owner item.
- **Cause:** builder discovery
- **Reason:** S13 raises an owner item about a build whose leases are over. It is posted on that build's mail, where nothing can prune it, so the build could never close after its wait ran out.
- **Evidence:** `tools/loop/deploy_items.py#check_unleased`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-4
- **Made-by:** lease-dShippedRelease
- **Origin:** written
