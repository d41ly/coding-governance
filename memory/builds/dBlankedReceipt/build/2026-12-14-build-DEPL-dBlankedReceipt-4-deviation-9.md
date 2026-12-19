# DEPL-dBlankedReceipt-4 deviation 9 — the codebase map's symbols.json is re-rendered, a path the Files touched estimate omits

**Serves:** deviation DEPL-dBlankedReceipt-4

- **Departs from:** `DEPL-dBlankedReceipt-4@rev-2` [§4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched lists govkit.py, selftest.py, registry.toml, gate-legs.json, SESSION-KICKOFF.md and WIRE-INTO-PROJECT.md
- **After:** memory/map/generated/symbols.json is re-rendered by gen_map.py --write in the same commit, naming the five new selftest functions
- **Cause:** builder discovery
- **Reason:** the codebase map indexes every module-level function, so the five functions S5, S8, S9 and S10 mint move its generated symbols.json, as DEPL-dBlankedReceipt-3 commit 731f34996 re-rendered it; the main loop had already declared the path in the dispatch
- **Evidence:** tools/codebase-map/gen_map.py#main
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dBlankedReceipt under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dBlankedReceipt-4
- **Made-by:** lease-dBlankedReceipt
