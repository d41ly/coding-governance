# TOOL-dGradedGrowth-3 deviation 2 — the files touched omit five generated files the class, the status and a moved function re-render

**Serves:** deviation TOOL-dGradedGrowth-3

- **Departs from:** `TOOL-dGradedGrowth-3@rev-1` [§4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** the list names `memory/map/generated/symbols.json` as the one generated map file, and no generated build file or code-purpose ledger.
- **After:** the pass also re-renders `memory/map/generated/MAP.md`, `memory/map/generated/CARDS.md` and `memory/map/generated/inventories.json` for S8's class and claim, `memory/builds/dGradedGrowth/README.md` for the status header, and `memory/project/code-purpose-pending.txt` for the nested function the shared fixture writer replaces.
- **Cause:** builder discovery
- **Reason:** each is a render of a file this unit changes, and its freshness check reds where it is left stale.
- **Evidence:** `tools/codebase-map/gen_map.py`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dGradedGrowth under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dGradedGrowth-3
- **Made-by:** lease-dGradedGrowth
- **Origin:** written
