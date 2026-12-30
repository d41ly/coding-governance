# DEPL-dShippedRelease-144 deviation 1366 — a core that stops at exit 4 has the landing record written too

**Serves:** deviation DEPL-dShippedRelease-144

- **Departs from:** `DEPL-dShippedRelease-56@rev-6` [2 S1]
- **Hand-off:** spec-to-code
- **Before:** On exit 3 of the core the walk runs the record item and then stops; every other non-zero exit stops it at once. DEPL-dShippedRelease-106 S54 added exit 2.
- **After:** Exit 4 runs the record item as well, so each non-zero exit the core returns leaves the landing on record, and the walk still ends on the core's own exit.
- **Cause:** builder discovery
- **Reason:** The closing review's M6: a bar that died leaves its log, no lander starts one again, and each later walk of that clone stopped ahead of the one writer of the landing record.
- **Evidence:** `tools/loop/deploy_items.py#run_deploy_items`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-144
- **Made-by:** lease-dShippedRelease
- **Origin:** written
