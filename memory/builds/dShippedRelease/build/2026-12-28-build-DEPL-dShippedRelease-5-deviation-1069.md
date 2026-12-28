# DEPL-dShippedRelease-5 deviation 1069 — a hold that ended goes on by the walk from past the snapshot, and only on a build whose lease is over

**Serves:** deviation DEPL-dShippedRelease-5

- **Departs from:** `DEPL-dShippedRelease-5@rev-6` [2 S5]
- **Hand-off:** spec-to-code
- **Before:** S5 runs the walk, --deploy run <slug> <sha>, from the wake.
- **After:** run_deploy_items runs from after item.deploy.snapshot, so unlease and close, and only where test_lease_ended says that the lease is over or was handed over. A close that answers 3 is asked again by the same wait an hour on.
- **Cause:** builder discovery
- **Reason:** The recommend and snapshot items commit in the tree they run in, and a sweep's tree is whatever one the tick runs in. Those items are done before a lease is over. An exit 3, another landing ahead among its causes, would otherwise be asked by nobody.
- **Evidence:** `tools/loop/deploy_items.py#run_released_wake`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-5
- **Made-by:** lease-dShippedRelease
- **Origin:** written
