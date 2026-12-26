# DEPL-dShippedRelease-81 deviation 847 — the entry writes parents-admit before fleet-tag, not after it

**Serves:** deviation DEPL-dShippedRelease-81

- **Departs from:** `DEPL-dShippedRelease-81@rev-3` [4, The entry]
- **Hand-off:** spec-to-code
- **Before:** The entry's lines end with fleet-tag, then parents-admit.
- **After:** The entry's lines end with parents-admit, then fleet-tag.
- **Cause:** builder discovery
- **Reason:** The driver call that commits a queue row appends this node's own fleet-tag as its last line, for an entry and an exit row alike. The entry is read by key, so the order decides nothing.
- **Evidence:** `tools/loop/deploy_items.py#WRITE_QUEUE_SH`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-81
- **Made-by:** lease-dShippedRelease
- **Origin:** written
