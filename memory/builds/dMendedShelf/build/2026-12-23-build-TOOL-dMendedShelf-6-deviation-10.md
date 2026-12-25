# TOOL-dMendedShelf-6 deviation 10 — the kit version bump moves three more map renders than files touched names

**Serves:** deviation TOOL-dMendedShelf-6

- **Departs from:** `TOOL-dMendedShelf-6@rev-1` [4. Design, Files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched names memory/map/generated/symbols.json as the one render the next gen_map.py --write moves
- **After:** the pass also commits memory/map/generated/CARDS.md, MAP.md and inventories.json, whose codebase-map@ stamp the KIT_CODEBASE_MAP_VERSION bump to 1.45 moves
- **Cause:** builder discovery
- **Reason:** every generated map artifact carries the engine version in its header, so the bump the list itself names restales all four renders, and the map gate reds on any left behind
- **Evidence:** tools/codebase-map/map_lib.py#KIT_CODEBASE_MAP_VERSION
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dMendedShelf under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dMendedShelf-6
- **Made-by:** lease-dMendedShelf
- **Origin:** written
