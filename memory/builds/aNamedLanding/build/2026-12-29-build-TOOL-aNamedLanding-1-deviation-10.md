# TOOL-aNamedLanding-1 deviation 10 — arms for three readers and a guard that had none

**Serves:** deviation TOOL-aNamedLanding-1

- **Departs from:** `TOOL-aNamedLanding-1@rev-3` [§7]
- **Hand-off:** spec-to-code
- **Before:** no arm covers the driver's `resolve_overlap_anchor` or the renderer's refusal, and the push hook's exit for a refused declaration is in no row of the run-log suite's table
- **After:** `tools/unattended/unattended.test.sh` runs `--overlaps` and `--lease acquire` under a declaration, `tools/govkit/selftest.py#check_declared_default` covers `derive_default_branch`, `.githooks/pre-push.test.sh` pushes two branches and a source holding a space through the guard of TOOL-aNamedLanding-3, and `.githooks/pre-push.runlog.test.sh` gains the row of the exit
- **Cause:** review finding
- **Reason:** findings M6, M7 and M8 of the closing review's round 1 report, and one row outside it that the pass brief names. The code each covers was right and nothing would have shown it broken
- **Evidence:** each arm red over the staged break the report names, listed in this unit's acceptance ledger
- **Risk:** additive
- **Approver:** author, the gov-builder fix pass of TOOL-aNamedLanding-1 under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aNamedLanding-1
- **Made-by:** owner
- **Origin:** written
