# DEPL-dShippedRelease-4 deviation 883 — the line after a landing names the landed commit

**Serves:** deviation DEPL-dShippedRelease-4

- **Departs from:** `DEPL-dShippedRelease-4@rev-8` [2, S1 and S10]
- **Hand-off:** spec-to-code
- **Before:** S10 prints `next: --deploy run <slug>`, and S1 reads the commit off a run-state file at `LANDING`.
- **After:** `print_deploy_next` prints the commit too, and names the lease release where no loop kit resolves to walk.
- **Cause:** builder discovery
- **Reason:** Under `primary` `--landed` moves the file to `LANDED`, so the walk would find no commit there and stop.
- **Evidence:** `tools/unattended/unattended.sh#print_deploy_next`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-4
- **Made-by:** lease-dShippedRelease
- **Origin:** written
