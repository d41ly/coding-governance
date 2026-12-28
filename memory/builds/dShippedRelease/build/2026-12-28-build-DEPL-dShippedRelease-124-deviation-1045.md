# DEPL-dShippedRelease-124 deviation 1045 — a halt on a dead read is kept in the pass until its owner item can be raised

**Serves:** deviation DEPL-dShippedRelease-124

- **Departs from:** `DEPL-dShippedRelease-124@rev-5` [2 S5 and 6 AC4]
- **Hand-off:** spec-to-code
- **Before:** With the remote killed the route ends halted and raises one release-halted item.
- **After:** It does so in one step where the remote is back for the item. Where it is not, the item cannot be posted, so the route exits 2 with nothing recorded, the pass keeps that the floor did not read, and the next tick ends halted with the one item and rolls nothing back.
- **Cause:** builder discovery
- **Reason:** An owner item is a message on the same remote. Without the kept answer the next tick would read the floor again and roll back, so one failed verify would have two endings by when the remote came back.
- **Evidence:** `tools/integrations/release.py#run_release_rollback`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-124
- **Made-by:** lease-dShippedRelease
- **Origin:** written
