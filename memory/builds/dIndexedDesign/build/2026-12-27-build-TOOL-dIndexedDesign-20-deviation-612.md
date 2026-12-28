# TOOL-dIndexedDesign-20 deviation 612 — a feature declaring one interface name twice, and a slug naming no build, are refused

**Serves:** deviation TOOL-dIndexedDesign-20

- **Departs from:** `TOOL-dIndexedDesign-20@rev-6` [§2 S2, S5]
- **Hand-off:** spec-to-code
- **Before:** S2 keys the diff by interface name and S5 lists the exits, neither saying what a repeated name or an unknown slug answers
- **After:** parse_feature_design refuses a second interface of one name at both bindings, and --reentry exits 1 on a slug no commit of the pair holds a build for
- **Cause:** builder discovery
- **Reason:** a repeated key would drop one interface from the diff in silence, and an unknown slug would read as a build that classified nothing
- **Evidence:** `tools/memory-tree/design_lib.py#parse_feature_design`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-20
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
