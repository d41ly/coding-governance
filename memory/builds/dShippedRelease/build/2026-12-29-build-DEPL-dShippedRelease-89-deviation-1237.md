# DEPL-dShippedRelease-89 deviation 1237 — the absence joins the row of exit 3, beside the presence it had

**Serves:** deviation DEPL-dShippedRelease-89

- **Departs from:** `DEPL-dShippedRelease-89@rev-6` [2 S2]
- **Hand-off:** spec-to-code
- **Before:** The row of `code = 3` holds a `must_not_exist` on the workflow, as DEPL-dShippedRelease-88 was specified to leave it.
- **After:** It held the emitter's presence alone. This pass adds the absence and keeps the presence, which is the row DEPL-dShippedRelease-120 S1 states.
- **Cause:** builder discovery
- **Reason:** DEPL-dShippedRelease-88 left the absence to this unit, which gives the file its line. An accepted stop that names an absence alone is refused by the acceptance matrix.
- **Evidence:** `tools/govkit/matrix.py#check_outcome_probes`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-89
- **Made-by:** lease-dShippedRelease
- **Origin:** written
