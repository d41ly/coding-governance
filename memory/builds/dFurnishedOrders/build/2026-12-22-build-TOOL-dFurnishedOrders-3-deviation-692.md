# TOOL-dFurnishedOrders-3 deviation 692 — the kit resolver was already inline in the run-log kit

**Serves:** deviation TOOL-dFurnishedOrders-3

- **Departs from:** `TOOL-dFurnishedOrders-3@rev-4` [design]
- **Hand-off:** spec-to-code
- **Before:** The rollout lands an inline copy of resolve_kit_dir in the run-log kit's library
- **After:** The copy stood already in the library and in the extractor, so read_notices_value runs the policy reader through the extractor's own run_kit_verb and no copy is added
- **Cause:** builder discovery
- **Reason:** A sibling's verb-running seam landed after the spec's base
- **Evidence:** `tools/runlog/extract.py#run_kit_verb`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-3
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
