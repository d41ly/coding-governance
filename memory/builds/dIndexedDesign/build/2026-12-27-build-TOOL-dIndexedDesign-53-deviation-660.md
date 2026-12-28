# TOOL-dIndexedDesign-53 deviation 660 — unit 44 built nothing, and the refused opt-in's exit code has an arm

**Serves:** deviation TOOL-dIndexedDesign-53

- **Departs from:** `TOOL-dIndexedDesign-53@rev-4` [§3 Edges and §7 Gates]
- **Hand-off:** spec-to-code
- **Before:** the edge on TOOL-dIndexedDesign-44 consumes its pass commit, and no New arm line names the exit code of a refused opt-in
- **After:** that edge consumes the counts alone, since unit 44 closed on landed code with no pass commit; the driver suite's parity arm holds the exit code 2 of --design-exit over a refused opt-in
- **Cause:** builder discovery
- **Reason:** unit 44's criteria were observed at unit 16's pass, and the exit code was held as a repair of unit 53's own pass
- **Evidence:** `tools/memory-tree/gen_build_index.py#cmd_design_exit`
- **Risk:** editorial
- **Approver:** author, the unattended run of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-53
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
