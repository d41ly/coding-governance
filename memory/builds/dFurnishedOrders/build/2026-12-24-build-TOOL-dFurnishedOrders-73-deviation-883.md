# TOOL-dFurnishedOrders-73 deviation 883 — the answered-calls guard holds the roles library, which S9 of the hook's unit left out

**Serves:** deviation TOOL-dFurnishedOrders-73

- **Departs from:** `TOOL-dFurnishedOrders-6@rev-7` [S9]
- **Hand-off:** spec-to-code
- **Before:** the guard of `answered-calls self-test` leaves out `tools/roles/roles_lib.py`, so a change to that file alone does not run the leg
- **After:** the guard holds that file, `handoff.py`, the role files, their two schemas and the rendered role index, and the guards hits this makes on live specs of other builds are waived and asked
- **Cause:** builder discovery
- **Reason:** item M3 of the closing diff review: later units built the rows of the suite from those files, so the leg skipped a change that moves its verdict. The spec is CLOSED, so its sentence is recorded here and not edited
- **Evidence:** `tools/govkit/registry.toml#answered-calls self-test`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** new unit TOOL-dFurnishedOrders-73
- **Caused-by:** TOOL-dFurnishedOrders-73
- **Made-by:** owner
- **Origin:** written
