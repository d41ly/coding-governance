# DEPL-dShippedRelease-57 deviation 1217 — the baseline step stood before this pass and is widened here

**Serves:** deviation DEPL-dShippedRelease-57

- **Departs from:** `DEPL-dShippedRelease-57@rev-6` [2 S1]
- **Hand-off:** spec-to-code
- **Before:** This unit writes `check_fixture_baseline`, the plants that pass `--workflow` and the line that prints both exits.
- **After:** DEPL-dShippedRelease-8 built all three. Here the step answers the exit it read, a plant's line prints that value and no literal, and three plants of a render that read no baseline of their own read one.
- **Cause:** builder discovery
- **Reason:** The parent was told of this unit before it was built, and its line stated a baseline that two plants had never read.
- **Evidence:** `tools/integrations/ci/ci_emit.py#check_planted`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-57
- **Made-by:** lease-dShippedRelease
- **Origin:** written
