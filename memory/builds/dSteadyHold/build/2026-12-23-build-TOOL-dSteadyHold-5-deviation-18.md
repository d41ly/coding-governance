# TOOL-dSteadyHold-5 deviation 18 — the acceptance ledger is outside Files touched

**Serves:** deviation TOOL-dSteadyHold-5

- **Departs from:** `TOOL-dSteadyHold-5@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** Files touched names tools/branch-reconcile/selftest.py alone
- **After:** the pass also writes this unit's acceptance ledger, its deviation records and the regenerated index files the commit hooks read
- **Cause:** builder discovery
- **Reason:** closing the unit moves the generated index, and the memory-tree kit wants a closed unit's criteria evidenced by a record
- **Evidence:** memory/builds/dSteadyHold/build/2026-12-23-build-TOOL-dSteadyHold-5-1-acceptance-ledger.md
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dSteadyHold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyHold-5
- **Made-by:** lease-dSteadyHold
- **Origin:** written
