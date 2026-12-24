# TOOL-dSteadyHold-8 deviation 30 — the map block and AC5 replay arms also expect the position and context lines

**Serves:** deviation TOOL-dSteadyHold-8

- **Departs from:** `TOOL-dSteadyHold-8@rev-1` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** S3 says the eight map block checks see the policy-kit NOTE ahead of the map
- **After:** the arms drop the NOTE lines and also expect the position and context lines a replay prints after the stored card
- **Cause:** builder discovery
- **Reason:** with the NOTE dropped the second check of each pair, and AC5 replay, still red on those two lines
- **Evidence:** skills/session-kickoff/manifest-check.test.sh#check_replay
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dSteadyHold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyHold-8
- **Made-by:** lease-dSteadyHold
- **Origin:** written
