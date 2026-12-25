# TOOL-dSteadyHold-8 deviation 31 — the card clone falls back to a copy across volumes

**Serves:** deviation TOOL-dSteadyHold-8

- **Departs from:** `TOOL-dSteadyHold-8@rev-1` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** no scope item names the suite's clone of the repository
- **After:** the suite clones with no --local flag
- **Cause:** builder discovery
- **Reason:** node d's TEMP is on another volume than the repository, where --local refuses with Improper link instead of copying, so every card arm would red there
- **Evidence:** skills/session-kickoff/manifest-check.test.sh
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dSteadyHold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyHold-8
- **Made-by:** lease-dSteadyHold
- **Origin:** written
