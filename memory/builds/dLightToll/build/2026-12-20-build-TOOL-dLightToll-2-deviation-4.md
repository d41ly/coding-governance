# TOOL-dLightToll-2 deviation 4 — the AC4 arms stand in test_leg_rows, where an index exists

**Serves:** deviation TOOL-dLightToll-2

- **Departs from:** `TOOL-dLightToll-2@rev-1` [7. Gates]
- **Hand-off:** spec-to-code
- **Before:** the roster arms gain the second-family call, the widened conf and the conf-less root beside the text of the refusal
- **After:** the second-family call, the widened conf and the conf-less root are one arm of test_leg_rows; the refusal arms alone stand beside the roster arms
- **Cause:** builder discovery
- **Reason:** the roster arms run over a fixture with no tag index, where every read parses and an index count of 0 after a widened conf would hold whatever the key
- **Evidence:** `tools/memory-tree/gen_build_index.py#test_leg_rows`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dLightToll under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dLightToll-2
- **Made-by:** owner
- **Origin:** written
