# TOOL-dSteadyHold-5 deviation 16 — the failing arms are rebuilt in a probe, not called

**Serves:** deviation TOOL-dSteadyHold-5

- **Departs from:** `TOOL-dSteadyHold-5@rev-1` [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** AC2 and AC3 call arm_census and each failing arm function alone, as the pass's probe
- **After:** a scratch probe rebuilt the arms' reads from the suite's module-level helpers and called no arm function; the arms' own green is owed to the held suite's run
- **Cause:** builder discovery
- **Reason:** the pass's task admits no slice of a suite and overrides any criterion that says otherwise
- **Evidence:** tools/branch-reconcile/selftest.py#build_dir
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dSteadyHold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyHold-5
- **Made-by:** lease-dSteadyHold
- **Origin:** written
