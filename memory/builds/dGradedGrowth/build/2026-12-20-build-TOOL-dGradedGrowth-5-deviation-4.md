# TOOL-dGradedGrowth-5 deviation 4 — the roles arms' code is probed directly and the suite's slice is left to the main loop

**Serves:** deviation TOOL-dGradedGrowth-5

- **Departs from:** `TOOL-dGradedGrowth-5@rev-1` [§4 How each kind is run, AC1]
- **Hand-off:** spec-to-code
- **Before:** arms 51, 53, 54 and 55 run as written in `slice.sh`, cut from the suite, red on breaks O1 to O4 and green restored, each a seen-red line
- **After:** a direct probe of `handoff.py` and `check_roles.py` shows O1 to O4 red on the break and green restored; each is a plain bullet, not a seen-red line, and the arms inside the suite stay owed at `VERIFYING` and in the ask
- **Cause:** builder discovery
- **Reason:** the dispatch forbids a slice of any suite inside a pass and says it overrides the spec, so AC1 is not observed as written
- **Evidence:** `tools/workflows/unattended-unit.js#PROMPT`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dGradedGrowth under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dGradedGrowth-5
- **Made-by:** lease-dGradedGrowth
- **Origin:** written
