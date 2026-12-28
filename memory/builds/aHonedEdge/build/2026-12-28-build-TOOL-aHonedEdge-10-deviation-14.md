# TOOL-aHonedEdge-10 deviation 14 — an empty folder under .git is not seen either

**Serves:** deviation TOOL-aHonedEdge-10

- **Departs from:** `TOOL-aHonedEdge-10@rev-1` [§4]
- **Hand-off:** spec-to-code
- **Before:** the documents name an empty folder outside .git as a blind spot
- **After:** they name an empty folder with no limit of place
- **Cause:** builder discovery
- **Reason:** an empty folder that a run makes under .git is removed and gives no entry, seen by a probe on 2026-12-28
- **Evidence:** tools/improve/prove.py#derive_left
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aHonedEdge under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aHonedEdge-10
- **Made-by:** lease-aHonedEdge
- **Origin:** written
