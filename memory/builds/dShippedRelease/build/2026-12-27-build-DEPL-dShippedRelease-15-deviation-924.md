# DEPL-dShippedRelease-15 deviation 924 — a cadence row's argv is filled as a command adapter's is

**Serves:** deviation DEPL-dShippedRelease-15

- **Departs from:** `DEPL-dShippedRelease-15@rev-8` [2, S3 and S13]
- **Hand-off:** spec-to-code
- **Before:** The run of the slot's row and of the cadence row is python, the prefix, the kit's folder and release.py tick, and no file of the runtime kit's code is named.
- **After:** Both rows carry kit and anchor, and their run is filled by supervise.py's render_adapter_argv. cadence.py fills a row's run so before it reads anything, and a row whose kit is not installed prints not installed and takes no lease.
- **Cause:** builder discovery
- **Reason:** The cadence tick ran a row's words as they stand, so no spelling of the program's path held at another prefix, and a shipped file may not spell another kit's path. The runtime kit also reaches a project that does not install this one.
- **Evidence:** `tools/runtime/cadence.py#run_cadence_row`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-15
- **Made-by:** lease-dShippedRelease
- **Origin:** written
