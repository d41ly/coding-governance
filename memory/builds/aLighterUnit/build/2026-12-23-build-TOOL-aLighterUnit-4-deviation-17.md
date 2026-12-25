# TOOL-aLighterUnit-4 deviation 17 — the fix-pass text of the build Skill says to close the reopened unit

**Serves:** deviation TOOL-aLighterUnit-4

- **Departs from:** `TOOL-aLighterUnit-1@rev-2` [§4]
- **Hand-off:** spec-to-code
- **Before:** the fix-pass text sets the unit back to INPROGRESS and dispatches it
- **After:** it also orders the main loop to close that unit again once it returns committed
- **Cause:** builder discovery
- **Reason:** the closing review's M6: no text said who closes a unit that a fix pass reopened
- **Evidence:** `tools/roles/SKILL.template.md`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aLighterUnit under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aLighterUnit-4
- **Made-by:** owner
- **Origin:** written
