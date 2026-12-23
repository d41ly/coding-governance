# TOOL-dSteadyHold-7 deviation 24 — the acceptance ledger is written outside Files touched

**Serves:** deviation TOOL-dSteadyHold-7

- **Departs from:** `TOOL-dSteadyHold-7@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** Files touched lists tools/drift-audit/drift_report.py alone
- **After:** the pass commit also carries this unit's acceptance ledger under the build folder
- **Cause:** builder discovery
- **Reason:** a CLOSED spec's criteria owe an evidence record, as each earlier unit of this build wrote one
- **Evidence:** memory/builds/dSteadyHold/build/2026-12-23-build-TOOL-dSteadyHold-7-1-acceptance-ledger.md
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dSteadyHold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyHold-7
- **Made-by:** lease-dSteadyHold
- **Origin:** written
