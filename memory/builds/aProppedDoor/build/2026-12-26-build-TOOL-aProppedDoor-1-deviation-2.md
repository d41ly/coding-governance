# TOOL-aProppedDoor-1 deviation 2 — the verb refuses a folder that is not one build's own

**Serves:** deviation TOOL-aProppedDoor-1

- **Departs from:** `TOOL-aProppedDoor-1@rev-1` [§4 The expected bytes]
- **Hand-off:** spec-to-code
- **Before:** the verb refuses a folder that is absolute, holds `..` or is absent from the tree.
- **After:** it also refuses a folder that does not sit directly under the builds folder of the memory root, and check_opening_writes answers 2 for a slug that is empty, a dot name or holds a slash.
- **Cause:** builder discovery
- **Reason:** the folder is taken from the tree as it stands, so `memory` or `memory/builds` would carry the very files the question is about, which is the class containment-tested-one-way that the spec names.
- **Evidence:** `tools/run-gates/regen.py#run_expected`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aProppedDoor under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProppedDoor-1
- **Made-by:** lease-aProppedDoor
- **Origin:** written
