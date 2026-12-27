# TOOL-dIndexedDesign-53 deviation 643 — the parity arm stands over the design exit's chain fixture

**Serves:** deviation TOOL-dIndexedDesign-53

- **Departs from:** `TOOL-dIndexedDesign-53@rev-3` [§2 S7]
- **Hand-off:** spec-to-code
- **Before:** the spec-audit fixtures of `tools/unattended/unattended.test.sh` run `--design-exit` beside `--preflight`
- **After:** the arm runs both readers over `dFix`, the chain build the design-exit arms of that suite already plant, on a branch of its own origin
- **Cause:** builder discovery
- **Reason:** `--design-exit` reads no coverage for a build the design view does not name, and the build of the spec-audit fixtures, `tRun`, is none, so it would answer every fixture alike
- **Evidence:** `tools/memory-tree/gen_build_index.py#cmd_design_exit`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-53
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
