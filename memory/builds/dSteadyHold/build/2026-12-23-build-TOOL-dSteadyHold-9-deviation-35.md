# TOOL-dSteadyHold-9 deviation 35 — the kit copies also lack presets.py, which is why no mirror was written

**Serves:** deviation TOOL-dSteadyHold-9

- **Departs from:** `TOOL-dSteadyHold-9@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** mirror --write refuses because the census holds no row for the fixture's budget
- **After:** READER_FILES carries presets.py too, which validate imports for every file
- **Cause:** builder discovery
- **Reason:** with both census rows and no presets.py the write still refuses; with presets.py and no census row it succeeds over the last valid revision
- **Evidence:** tools/policy/check_policy.py#READER_FILES
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dSteadyHold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyHold-9
- **Made-by:** lease-dSteadyHold
- **Origin:** written
