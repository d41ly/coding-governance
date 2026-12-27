# DEPL-dShippedRelease-56 deviation 888 — two pages that describe the walk say that it passes one hold

**Serves:** deviation DEPL-dShippedRelease-56

- **Departs from:** `DEPL-dShippedRelease-56@rev-4` [4, Files touched]
- **Hand-off:** spec-to-code
- **Before:** The estimate names the two programs of the loop kit, and section 5 says that no surface a reader of `help/` meets changes.
- **After:** `help/deploy.md` says that the record step runs first while the bar runs, and the loop kit's README names `WALK_RECORD_ON_HOLD` and what it does not pass.
- **Cause:** builder discovery
- **Reason:** The help page's table told a reader that a running bar stops the run at `core`, so the record line printed after it would read as a fault.
- **Evidence:** `tools/loop/deploy_items.py#run_deploy_items`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-56
- **Made-by:** lease-dShippedRelease
- **Origin:** written
