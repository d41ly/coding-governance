# TOOL-aLighterUnit-2 deviation 5 — a fifth fixture takes empty parents, and the suite reads the label the harness spawns

**Serves:** deviation TOOL-aLighterUnit-2

- **Departs from:** TOOL-aLighterUnit-2@rev-1 [7. Gates]
- **Hand-off:** spec-to-code
- **Before:** four fixtures take an empty parents list
- **After:** the EL5-AC9 fixture takes it too, and the runner of the suite cuts the input print where it stands now, before the stage
- **Cause:** builder discovery
- **Reason:** without the list EL5-AC9 passes over no pathless unit; at base the runner cut a print at the end of the label, so 25 assertions of the GH33 group were red (PINNED 2026-12-23) and no arm could read a writer label
- **Evidence:** tools/workflows/unattended-build.test.sh
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aLighterUnit under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aLighterUnit-2
- **Origin:** written
