# TOOL-aLighterUnit-4 deviation 11 — the settings row of the policy kit moves to stage 2

**Serves:** deviation TOOL-aLighterUnit-4

- **Departs from:** `TOOL-aLighterUnit-4@rev-1` [§4]
- **Hand-off:** spec-to-code
- **Before:** the generated row keeps stage 1, because no row of stage 1 writes AGENTS.md
- **After:** the row is at stage 2, and its comment and the kit README say so
- **Cause:** builder discovery
- **Reason:** the playbook kit's regenerate row writes AGENTS.md at stage 1, and regen.py runs the items of one stage at once, so a landing that changes the trailer could render the setting from the old charter
- **Evidence:** `tools/playbook/kit.toml#regenerate`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aLighterUnit under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aLighterUnit-4
- **Made-by:** owner
- **Origin:** written
