# TOOL-aHonedEdge-14 deviation 28 — the key of several imports holds their depth too

**Serves:** deviation TOOL-aHonedEdge-14

- **Departs from:** `TOOL-aHonedEdge-14@rev-1` [§4]
- **Hand-off:** spec-to-code
- **Before:** an alias with several imports in one scope is keyed by all of them, in source order
- **After:** the key lists the sources by the depth of the import and then by its line, and an alias whose imports all name one source has that source as its key
- **Cause:** builder discovery
- **Reason:** in source order alone the key loses which import is nested, which the code before this unit saw; and import importlib beside import importlib.util is one source
- **Evidence:** tools/improve/prove.py#scan_constant
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aHonedEdge under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aHonedEdge-14
- **Made-by:** owner
- **Origin:** written
