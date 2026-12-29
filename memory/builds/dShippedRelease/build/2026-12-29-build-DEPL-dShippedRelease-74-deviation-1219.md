# DEPL-dShippedRelease-74 deviation 1219 — the accepted stop names the emitter too, and the row beside it is no stop

**Serves:** deviation DEPL-dShippedRelease-74

- **Departs from:** `DEPL-dShippedRelease-74@rev-7` [2 S1]
- **Hand-off:** spec-to-code
- **Before:** The row's probe is one absence, the workflow that is not there, and the kit gains that one row.
- **After:** The probe also requires the emitter to exist. The row `ci-rendered`, which DEPL-dShippedRelease-8 landed beside it, loses its `ok`.
- **Cause:** builder discovery
- **Reason:** The acceptance matrix refuses an accepted stop declared by an absence alone, and two accepted stops that disagree about one path. The two landed rows failed both. An exit of 0 needs no `ok` to be accepted.
- **Evidence:** `tools/govkit/matrix.py#check_outcome_probes`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-74
- **Made-by:** lease-dShippedRelease
- **Origin:** written
