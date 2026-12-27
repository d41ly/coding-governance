# DEPL-dShippedRelease-95 deviation 953 — the notice asks the lease's history whether the mailbox is closed

**Serves:** deviation DEPL-dShippedRelease-95

- **Departs from:** `DEPL-dShippedRelease-95@rev-6` [2 S3]
- **Hand-off:** spec-to-code
- **Before:** The scope names the close's term alone; the notice reads a mailbox as closed where the build lease reads terminal or released.
- **After:** `test_lease_ended`, which only the notice still calls, reads it as closed where the lease is terminal or its history names this landing's hand-over, whoever holds the lease now.
- **Cause:** builder discovery
- **Reason:** Run again beside the next run, the walk would post its missing notices into a mailbox that is the next run's by then, or be refused there and never reach the close.
- **Evidence:** `tools/loop/deploy_items.py#test_lease_ended`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-95
- **Made-by:** lease-dShippedRelease
- **Origin:** written
