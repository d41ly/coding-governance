# DEPL-dShippedRelease-78 deviation 1301 — a pass whose swap was refused hands its lease back where it still holds it

**Serves:** deviation DEPL-dShippedRelease-78

- **Departs from:** `DEPL-dShippedRelease-78@rev-15` [2 S59, 2 S70, 6 AC49, 6 AC60]
- **Hand-off:** spec-to-code
- **Before:** Still the holder re-picks under a new id or raises an item.
- **After:** The pass ends, the lease is released, and the next tick of any session picks over what stands there. No item is raised. Both roads print the one line `stale`.
- **Cause:** builder discovery
- **Reason:** The pick is the item that reads an id, and a tick runs it. The lease kept by a session that ends would hold the environment until it ages.
- **Evidence:** `tools/integrations/release.py#run_stale_drop`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-78
- **Made-by:** lease-dShippedRelease
- **Origin:** written
