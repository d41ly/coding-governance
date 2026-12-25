# TOOL-aLighterUnit-4 deviation 19 — the fix pass writes files and cases the spec does not list

**Serves:** deviation TOOL-aLighterUnit-4

- **Departs from:** `TOOL-aLighterUnit-4@rev-3` [§4, §7]
- **Hand-off:** spec-to-code
- **Before:** Files touched and the New arm lines cover the four texts and the settings key
- **After:** the pass also corrects the texts that still close a spec in its pass commit, in the index generator with the arm that pins its line, the spec-token checker, both unattended conf files and the verbs guide, and adds twelve rows to the build suite and the case settings-after-charter to the policy fixtures
- **Cause:** builder discovery
- **Reason:** the closing review's M5, M7 and L2 to L4: unit 4 moved the rule and its inventory missed those readers, and four behaviours had no check
- **Evidence:** `tools/policy/check_policy.py#run_settings_stage`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aLighterUnit under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aLighterUnit-4
- **Made-by:** owner
- **Origin:** written
