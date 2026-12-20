# TOOL-dGradedGrowth-1 deviation 1 — the files-touched list omits the codebase map's other generated files, which the class's map claim re-renders

**Serves:** deviation TOOL-dGradedGrowth-1

- **Departs from:** `TOOL-dGradedGrowth-1@rev-1` [Design]
- **Hand-off:** spec-to-code
- **Before:** Files touched names `memory/map/generated/symbols.json` as the one generated map file the change re-renders.
- **After:** `gen_map.py --write` also re-rendered `memory/map/generated/MAP.md`, `memory/map/generated/CARDS.md` and `memory/map/generated/inventories.json`, and the pass commits all four.
- **Cause:** builder discovery
- **Reason:** a new gotcha class claimed by a dossier is a key of the map inventory, its claimant table and its cards, so leaving those three out would leave the map stale.
- **Evidence:** `tools/codebase-map/gen_map.py#main`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dGradedGrowth under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dGradedGrowth-1
- **Made-by:** lease-dGradedGrowth
- **Origin:** written
