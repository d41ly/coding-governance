# TOOL-aHonedEdge-1 deviation 3 — a does-not-apply result has a null manifest key

**Serves:** deviation TOOL-aHonedEdge-1

- **Departs from:** `TOOL-aHonedEdge-1@rev-1` [§4]
- **Hand-off:** spec-to-code
- **Before:** manifest is null where the parent has no manifest
- **After:** manifest is null, and gate and owed are empty, also where the verdict is does-not-apply
- **Cause:** builder discovery
- **Reason:** S4 settles from the paths alone before a copy exists, and the manifest is read from the old copy
- **Evidence:** tools/improve/prove.py#measure_commit
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aHonedEdge under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aHonedEdge-1
- **Made-by:** lease-aHonedEdge
- **Origin:** written
