# DEPL-dShippedRelease-68 deviation 904 — the mode asks its own two tests in place of the queue, and again before the push

**Serves:** deviation DEPL-dShippedRelease-68

- **Departs from:** `DEPL-dShippedRelease-68@rev-5` [2, S1]
- **Hand-off:** spec-to-code
- **Before:** The mode skips the build-lease fence, takes the turn, and is refused unless the lease reads terminal and `test_records_landing` holds.
- **After:** `check_records_after_close` asks both tests before the turn is taken, where any other landing asks the queue, and again before each push. The queue itself is not asked, so the lander's own exit 5 does not arise under the flag. A remote that does not answer the lander's own read of the tip, the first one or the one after the turn is taken, is its exit 3, as for every flag. The exit 1 is that of the reads `check_records_after_close` makes.
- **Cause:** builder discovery
- **Reason:** The queue admits a landing of records alone whatever the order, and would queue a refused one. The wait for the turn may be long, so what held before it is read again after it.
- **Evidence:** `tools/push-main.sh#check_records_after_close`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-68
- **Made-by:** lease-dShippedRelease
- **Origin:** written
