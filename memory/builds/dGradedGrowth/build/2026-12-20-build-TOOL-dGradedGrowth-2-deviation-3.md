# TOOL-dGradedGrowth-2 deviation 3 — the files-touched list omits the widen record, which this pass writes itself

**Serves:** deviation TOOL-dGradedGrowth-2

- **Departs from:** `TOOL-dGradedGrowth-2@rev-1` [§4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched names `memory/project/shell-role.txt` alone for the suite row, and the paragraph under it lets one widen record at the close name units 1 and 2 together.
- **After:** The pass writes its own widen record under the build folder and raises the row from the 2694 unit 1 left to the measured 2741, so the list gains one record path.
- **Cause:** builder discovery
- **Reason:** Unit 1 widened the row in its own pass, and the pass legs grade the row after each pass commit, so a raise left to the close would leave that leg red between the two.
- **Evidence:** `tools/gate-lint/sh_hygiene.py#main`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dGradedGrowth under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dGradedGrowth-2
- **Made-by:** lease-dGradedGrowth
- **Origin:** written
