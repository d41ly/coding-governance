# TOOL-dIndexedDesign-4 deviation 567 — check 12 hands the selected specs to --reuse on standard input

**Serves:** deviation TOOL-dIndexedDesign-4

- **Departs from:** `TOOL-dIndexedDesign-4@rev-5` [§2 S5]
- **Hand-off:** spec-to-code
- **Before:** S5 passes the selected specs as arguments of the one --reuse call
- **After:** --reuse takes the specs as arguments as S4 says, or a lone - reading them from standard input, which is how the hygiene engine runs it
- **Cause:** builder discovery
- **Reason:** every spec past the key is one more argument, and a Windows process takes a bounded command line, so the leg would abort once the corpus outgrew it
- **Evidence:** `tools/memory-tree/design_lib.py#run_reuse_verb`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-4
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
