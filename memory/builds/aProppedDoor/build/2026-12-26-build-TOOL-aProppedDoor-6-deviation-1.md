# TOOL-aProppedDoor-6 deviation 1 — the symbol map needs no change

**Serves:** deviation TOOL-aProppedDoor-6

- **Departs from:** `TOOL-aProppedDoor-6@rev-1` [Files touched]
- **Hand-off:** spec-to-code
- **Before:** the files touched name memory/map/generated/symbols.json
- **After:** the map was regenerated with gen_map.py --write and came out byte for byte the same, so the pass commit does not hold it
- **Cause:** builder discovery
- **Reason:** the one new function, _check_app_notice, is private, and the symbol map lists no private name
- **Evidence:** `tools/runlog/extract.py#_check_app_notice`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aProppedDoor under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProppedDoor-6
- **Made-by:** lease-aProppedDoor
- **Origin:** written
