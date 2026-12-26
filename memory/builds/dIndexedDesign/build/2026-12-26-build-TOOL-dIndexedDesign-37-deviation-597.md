# TOOL-dIndexedDesign-37 deviation 597 — the kit README also states the write-set reading

**Serves:** deviation TOOL-dIndexedDesign-37

- **Departs from:** `TOOL-dIndexedDesign-37@rev-3` [§4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched names design_lib.py, plan_streams.py, gen_build_index.py, one build README and the ledger note
- **After:** the pass also writes tools/memory-tree/README.md, whose stream-planner section said a file at the repository root is not read, and the index's re-render of memory/LIVE.md
- **Cause:** builder discovery
- **Reason:** the sentence is false from the pass tip, and the live index counts a non-terminal unit whose id product source names
- **Evidence:** tools/memory-tree/design_lib.py#check_meet_path
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-37
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
