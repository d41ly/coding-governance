# DEPL-dShippedRelease-3 deviation 1088 — a landing's wake runs under the period budget too

**Serves:** deviation DEPL-dShippedRelease-3

- **Departs from:** `DEPL-dShippedRelease-3@rev-5` [2 Scope S13]
- **Hand-off:** spec-to-code
- **Before:** Where the landing record exists the tick runs run_cadence_period for the tip.
- **After:** The tip's key goes through the lease read and the budget that the row's own period goes through, then run_cadence_period. An exhausted key ends as the policy says.
- **Cause:** builder discovery
- **Reason:** A program that keeps failing would else be run again at every tick for as long as that tip stands. One path serves both keys.
- **Evidence:** `tools/runtime/cadence.py#run_row_period`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-3
- **Made-by:** lease-dShippedRelease
- **Origin:** written
