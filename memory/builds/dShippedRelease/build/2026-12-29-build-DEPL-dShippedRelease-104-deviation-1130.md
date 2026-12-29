# DEPL-dShippedRelease-104 deviation 1130 — adopt and update asked already, so the pass moves the check of adopt ahead of its lock and adds two cases

**Serves:** deviation DEPL-dShippedRelease-104

- **Departs from:** `DEPL-dShippedRelease-104@rev-3` [1, 2 S1, S2]
- **Hand-off:** spec-to-code
- **Before:** adopt --write from an untagged commit writes the receipt with no refusal, and the pass builds the refusal of adopt and of an update preview.
- **After:** DEPL-dShippedRelease-25 and DEPL-dShippedRelease-62 landed the refusal of adopt --write and the whole update half. The pass resolves the commit and asks ahead of the write lock, on a preview of adopt too, and the case update-preview proves what stood, a rollback preview with it.
- **Cause:** builder discovery
- **Reason:** Two parents were built after this spec was grounded. The check of adopt stood below the lock, which left an empty .governance/outbox/ in a target it refused.
- **Evidence:** `tools/govkit/govkit.py#_cmd_adopt`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-104
- **Made-by:** lease-dShippedRelease
- **Origin:** written
