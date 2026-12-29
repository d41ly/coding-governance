# DEPL-dShippedRelease-120 deviation 1252 — the two corrections of S4 stand here, and the two specs are left to their writer

**Serves:** deviation DEPL-dShippedRelease-120

- **Departs from:** `DEPL-dShippedRelease-120@rev-6` [2 S4]
- **Hand-off:** spec-to-code
- **Before:** Two sentences read corrected, one in section 3 of the spec of DEPL-dShippedRelease-89 and one in the Evidence of the spec of DEPL-dShippedRelease-88.
- **After:** Neither spec is edited. DEPL-dShippedRelease-89, first non-goal: the gate it calls one that no clause of this build names is there, `check_outcome_probes`, which refuses an accepted stop declared by an absence alone at every exit code. DEPL-dShippedRelease-88, third Evidence bullet: the row `seed-and-stop` it cites as the grammar carries `must_exist` beside its `must_not_exist`, so that grammar has a presence in it.
- **Cause:** builder discovery
- **Reason:** Specs are written by the spec writer alone, and both of these are CLOSED. Both sentences read at HEAD as they did when this spec was written.
- **Evidence:** `tools/govkit/matrix.py#check_outcome_probes`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-120
- **Made-by:** lease-dShippedRelease
- **Origin:** written
