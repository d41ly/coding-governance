# TOOL-dIndexedDesign-46 deviation 650 — the bounded reads run through the shared runner's inline block

**Serves:** deviation TOOL-dIndexedDesign-46

- **Departs from:** `TOOL-dIndexedDesign-46@rev-7` [§4 Design]
- **Hand-off:** spec-to-code
- **Before:** the closing review's M1 asks for the shape of run_bounded in gotchas.py, extended to return the output, at each of its four calls
- **After:** design_lib.py carries the canonical run_bounded_py block and the run_tree_kill_py block it calls, and the four calls go through that one function
- **Cause:** builder discovery
- **Reason:** gov's lib dir already holds that runner with its output returned and its parity row, so an extended copy would have been a second one; the kit's own gotchas.py keeps its discard-only form
- **Evidence:** tools/memory-tree/design_lib.py#run_bounded
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-46
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
