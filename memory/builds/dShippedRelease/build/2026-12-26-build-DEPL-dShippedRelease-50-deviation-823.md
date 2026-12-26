# DEPL-dShippedRelease-50 deviation 823 — parent-deferred is re-planted, and the recorded move keeps a plant of its own

**Serves:** deviation DEPL-dShippedRelease-50

- **Departs from:** `DEPL-dShippedRelease-50@rev-4` [2, S2]
- **Hand-off:** spec-to-code
- **Before:** `parent-deferred` is a run record reading `phase: ABORTED`, and no other plant holds the recorded move it held.
- **After:** `parent-deferred` holds that record beside a README reading DEFERRED; `parent-moved-deferred` keeps the recorded move to deferred, `parent-incomplete` plants an abort halted `budget-exhausted`, and `spec-run-landing` and `spec-run-one-closed` plant AC3.
- **Cause:** builder discovery
- **Reason:** re-planting the case drops the one arm over a recorded move to deferred, a terminal word S1 keeps, and AC3 names no plant.
- **Evidence:** `tools/loop/deploy_items.py#PLANTS`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-50
- **Made-by:** lease-dShippedRelease
- **Origin:** written
