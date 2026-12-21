# TOOL-dLightToll-1 deviation 1 — the files-touched list omits the generated symbol map the change moves

**Serves:** deviation TOOL-dLightToll-1

- **Departs from:** `TOOL-dLightToll-1@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** Files touched names six files under tools/ and no file of the codebase map
- **After:** memory/map/generated/symbols.json is re-rendered by gen_map.py --write in the same commit, with the rows of the eight new functions and of the suite's read_tally_key
- **Cause:** builder discovery
- **Reason:** the codebase-map coverage + freshness leg has a precommit form that compares the rendered map with the tracked one, so a commit adding a function to a mapped module moves it
- **Evidence:** tools/codebase-map/test_codebase_map.py
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dLightToll under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dLightToll-1
- **Made-by:** owner
- **Origin:** written
