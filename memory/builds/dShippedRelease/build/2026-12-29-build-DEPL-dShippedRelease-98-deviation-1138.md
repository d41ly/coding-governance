# DEPL-dShippedRelease-98 deviation 1138 — four shapes the rule missed are repaired at the predicate, the strip and the block together

**Serves:** deviation DEPL-dShippedRelease-98

- **Departs from:** `DEPL-dShippedRelease-98@rev-3` [1, 2, 3, 4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** The unit adds a table and a check in tools/govkit/selftest.py alone, and the rule at each end stays as it stands.
- **After:** The predicate, its proxy form, the redactor and the block see a password behind an opening @, behind the bare user of an ssh address, with a raw slash in it, and in the scp form under a key that holds an address. The strip records null where an @ is left behind. tools/govkit/upgrade_steps.py, tools/govkit/govkit.py, tools/lib/remote_userinfo.py and tools/run-gates/receipt_fields.py change.
- **Cause:** builder discovery
- **Reason:** The ask DEPL-dShippedRelease-172 was handed to this unit: all three ends agreed on those shapes, and agreed wrongly, so a table alone would have held them to the wrong answer.
- **Evidence:** `tools/govkit/upgrade_steps.py#test_credential_bearing`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-98
- **Made-by:** lease-dShippedRelease
- **Origin:** written
