# TOOL-dIndexedDesign-8 deviation 602 — a unit's write is held inside its feature's boundary, never merely meeting it

**Serves:** deviation TOOL-dIndexedDesign-8

- **Departs from:** `TOOL-dIndexedDesign-8@rev-7` [§2 S5]
- **Hand-off:** spec-to-code
- **Before:** arm (f) finds a declared write path outside every boundary by check_writes_intersect
- **After:** a path is inside a boundary where it equals it or lies under it, so a directory wider than the boundary is a finding, planted as boundary-wide
- **Cause:** builder discovery
- **Reason:** check_writes_intersect holds in both directions, so a unit declaring the boundary's parent directory would pass, the containment-tested-one-way bug class
- **Evidence:** `tools/memory-tree/design_lib.py#check_feature_designs`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-8
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
