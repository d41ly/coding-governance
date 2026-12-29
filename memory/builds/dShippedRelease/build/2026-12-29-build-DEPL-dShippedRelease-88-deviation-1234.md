# DEPL-dShippedRelease-88 deviation 1234 — the stop names the emitter and not the absent workflow, which its next unit takes

**Serves:** deviation DEPL-dShippedRelease-88

- **Departs from:** `DEPL-dShippedRelease-88@rev-6` [2 S1]
- **Hand-off:** spec-to-code
- **Before:** The row of `code = 3` has `probe = { must_not_exist = ".github/workflows/gov-bar.yml" }`.
- **After:** DEPL-dShippedRelease-87 landed the row with `probe = { must_exist = "{kit}/ci/ci_emit.py" }`, and it stands. The absence term is left to DEPL-dShippedRelease-89, which gives the file its line.
- **Cause:** builder discovery
- **Reason:** An absence alone is refused by the acceptance matrix. With the absence beside the emitter, `apply` and `update` fail over a project that asked for nothing and holds a file of that name, and no line says why until that unit writes one.
- **Evidence:** `tools/govkit/matrix.py#check_outcome_probes`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-88
- **Made-by:** lease-dShippedRelease
- **Origin:** written
