# TOOL-aLighterUnit-4 deviation 13 — five old rows of the build suite move, two of them red since unit 3

**Serves:** deviation TOOL-aLighterUnit-4

- **Departs from:** `TOOL-aLighterUnit-4@rev-1` [§7]
- **Hand-off:** spec-to-code
- **Before:** the New arm line adds the close words and names no older row
- **After:** three OC4 rows take the new close words, and the filter behind the two FF2 AC3 rows leaves out the checklist line and the close
- **Cause:** builder discovery
- **Reason:** the OC4 rows pinned the retired sentence, and the FF2 AC3 rows compare the prompt with a pinned old harness, which unit 3's checklist line had already made unequal
- **Evidence:** `tools/workflows/unattended-build.test.sh#read_outside_write_rule`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aLighterUnit under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aLighterUnit-4
- **Made-by:** owner
- **Origin:** written
