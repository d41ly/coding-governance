# DEPL-dShippedRelease-60 deviation 937 — the fired reviews are counted off the trigger's printed line, not a stub's log

**Serves:** deviation DEPL-dShippedRelease-60

- **Departs from:** `DEPL-dShippedRelease-60@rev-4` [6 AC1, AC2]
- **Hand-off:** spec-to-code
- **Before:** AC1 and AC2 count `--trigger` in the stub's log.
- **After:** The case drives this tree's own driver, with no stub of it, and counts the one `"trigger": ` line that each fired trigger prints. The planted arms in `check_review_values` record each call of the trigger.
- **Cause:** builder discovery
- **Reason:** The world of `engine-two-runs-queue` runs the real driver, and a stub in it would prove less. The verb prints each line the trigger says.
- **Evidence:** `tools/loop/deploy_fixture.py#check_carried_close`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-60
- **Made-by:** lease-dShippedRelease
- **Origin:** written
