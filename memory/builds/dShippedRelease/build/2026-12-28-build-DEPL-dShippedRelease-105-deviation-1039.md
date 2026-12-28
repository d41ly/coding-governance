# DEPL-dShippedRelease-105 deviation 1039 — a rollback after a restart that failed reads the id anew, under the lease

**Serves:** deviation DEPL-dShippedRelease-105

- **Departs from:** `DEPL-dShippedRelease-105@rev-5` [2 S2]
- **Hand-off:** spec-to-code
- **Before:** The route after exit 5 goes on with the id unread again.
- **After:** No promote is tried again, so the id of the pick is not read for one. The rollback reads the deployment's id again before it names it, and drops the pass where the lease no longer stands after that read. It never takes a read-back of the target for a rollback done.
- **Cause:** builder discovery
- **Reason:** The environment holds the old deployment, still running, or the new one, down, and no pass made either id. An id read after a take-over is the next holder's, and naming it would undo the fence. A target that still runs has the failed image in the engine's file, which a reboot would start.
- **Evidence:** `tools/integrations/release.py#run_engine_move`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-105
- **Made-by:** lease-dShippedRelease
- **Origin:** written
