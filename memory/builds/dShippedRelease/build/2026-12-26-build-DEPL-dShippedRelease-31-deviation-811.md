# DEPL-dShippedRelease-31 deviation 811 — one generated map record names the renamed functions

**Serves:** deviation DEPL-dShippedRelease-31

- **Departs from:** `DEPL-dShippedRelease-31@rev-5` [2 S6]
- **Hand-off:** spec-to-code
- **Before:** S6 lists the two generated records of `memory/map/generated/` as readers by name
- **After:** `memory/map/generated/symbols.json` alone named them, and it is re-rendered; no other generated map file moved
- **Cause:** builder discovery
- **Reason:** at the pass a grep for the old function names over the generated map finds that file and no other
- **Evidence:** `tools/codebase-map/gen_map.py`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-31
- **Made-by:** lease-dShippedRelease
- **Origin:** written
