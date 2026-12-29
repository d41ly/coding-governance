# DEPL-dShippedRelease-101 deviation 1127 — a rollback stopped partway, or one that undoes an update stopped partway, is not asked either

**Serves:** deviation DEPL-dShippedRelease-101

- **Departs from:** `DEPL-dShippedRelease-101@rev-3` [2 S1]
- **Hand-off:** spec-to-code
- **Before:** Of all rollbacks, only one to the receipt's prior_commit skips the check.
- **After:** A rollback to the receipt's own gov_commit skips it too, and so does one whose record stands while the receipt holds no prior_commit.
- **Cause:** builder discovery
- **Reason:** An update stopped partway leaves gov_commit unmoved, and help tells its reader to roll back to it. The down of govkit/receipt-schema-5 takes prior_commit out, so a rollback stopped past it could not be run again. Under the text of S1 both refuse, which F1 rejected its option (a) for.
- **Evidence:** `tools/govkit/govkit.py#test_vintage_run`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-101
- **Made-by:** lease-dShippedRelease
- **Origin:** written
