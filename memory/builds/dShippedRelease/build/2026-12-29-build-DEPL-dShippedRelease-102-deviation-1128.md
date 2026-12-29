# DEPL-dShippedRelease-102 deviation 1128 — the harnesses were declared already, and later ones joined

**Serves:** deviation DEPL-dShippedRelease-102

- **Departs from:** `DEPL-dShippedRelease-102@rev-3` [2 Scope S4]
- **Hand-off:** spec-to-code
- **Before:** The landed harnesses carry no declaration until DEPL-dShippedRelease-106 assigns it at the last pass.
- **After:** DEPL-dShippedRelease-61 assigned it in each of them, so no harness is edited here. The census also lists codex_targets.py, steps/receipt_schema_5.py and the run-gates adopter suite, each declared.
- **Cause:** builder discovery
- **Reason:** Unit 61 landed after this spec was grounded, and declared every harness its own scope names.
- **Evidence:** `tools/govkit/codex_targets.py#run_fixture`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-102
- **Made-by:** lease-dShippedRelease
- **Origin:** written
