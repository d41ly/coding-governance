# TOOL-dSteadyHold-8 deviation 27 — the K2 S1 reader refusals needed a launcher the resolver accepts, not a PATH spelling

**Serves:** deviation TOOL-dSteadyHold-8

- **Departs from:** `TOOL-dSteadyHold-8@rev-1` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** S1 says the POSIX PATH entry reaches the four K2 S1 reader refusals
- **After:** the two reader arms name a shim by GOV_PYTHON that runs the real python for every call but the id reader's; the git arm alone is the PATH spelling
- **Cause:** builder discovery
- **Reason:** resolve_python now runs each candidate for its version and prints the interpreter it names, so a shim that answers only a bare -c probe, or echo, is passed over whatever PATH holds
- **Evidence:** skills/session-kickoff/manifest-check.sh#resolve_python
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dSteadyHold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyHold-8
- **Made-by:** lease-dSteadyHold
- **Origin:** written
