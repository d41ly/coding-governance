# DEPL-dShippedRelease-22 deviation 1261 — asks in the shards layout are a dead probe

**Serves:** deviation DEPL-dShippedRelease-22

- **Departs from:** `DEPL-dShippedRelease-22@rev-9` [2 Scope, S2]
- **Hand-off:** spec-to-code
- **Before:** A non-zero exit, or no ask read from a tree that holds a BACKLOG.md, refuses.
- **After:** An index that answers with the shards layout refuses too, by its own line, and so does one whose answer is not its shape.
- **Cause:** builder discovery
- **Reason:** That layout keeps the asks where the index does not read them, so it answers an empty list at exit 0, and the mirror would say that nothing is open.
- **Evidence:** `tools/integrations/tracker_mirror.py#derive_ask_mirror`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-22
- **Made-by:** lease-dShippedRelease
- **Origin:** written
