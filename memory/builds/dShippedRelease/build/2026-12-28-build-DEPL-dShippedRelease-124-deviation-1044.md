# DEPL-dShippedRelease-124 deviation 1044 — the dead read's line carries its reason and exits 2, and a lease the same remote does not take back is said

**Serves:** deviation DEPL-dShippedRelease-124

- **Departs from:** `DEPL-dShippedRelease-124@rev-5` [2 S3 and 4, How a read ends]
- **Hand-off:** spec-to-code
- **Before:** The tick prints nothing, dead probe, and releases the lease.
- **After:** The line ends with why the read is dead, and the tick exits 2, as it did for that read before this unit. Where the remote is still gone, the driver queues the release of the lease on this node, a line ahead says so, and the hub's lease stays live until the next write of this node. The kit's README states the rule beside the help page.
- **Cause:** builder discovery
- **Reason:** A job of the project's own reads the exit, and a dead read that exits 0 looks like a tick with nothing to do. The failure to hand the lease over used to take the place of the reason.
- **Evidence:** `tools/integrations/release.py#run_over_environments`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-124
- **Made-by:** lease-dShippedRelease
- **Origin:** written
