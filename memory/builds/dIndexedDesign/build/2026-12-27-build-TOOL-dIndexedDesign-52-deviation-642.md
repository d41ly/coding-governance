# TOOL-dIndexedDesign-52 deviation 642 — the fixture slug of AC1 names no chain build, so the probe ran over another

**Serves:** deviation TOOL-dIndexedDesign-52

- **Departs from:** `TOOL-dIndexedDesign-52@rev-4` [§6 AC1]
- **Hand-off:** spec-to-code
- **Before:** AC1 runs `gen_build_index.py --design-exit tFix` and expects a refusal and a lens line
- **After:** the probe runs `--design-exit dFix` over a fixture in the folder the criterion names; the code is unchanged
- **Cause:** builder discovery
- **Reason:** the design view admits a build whose slug opens with `d` alone, so a view row for `tFix` is refused as no row of its grammar and the opt-in is never read; each expected answer holds over `dFix`
- **Evidence:** `tools/memory-tree/design_lib.py#VIEW_ROW`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-52
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
