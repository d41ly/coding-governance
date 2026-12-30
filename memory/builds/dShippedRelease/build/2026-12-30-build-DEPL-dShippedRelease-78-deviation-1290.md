# DEPL-dShippedRelease-78 deviation 1290 — the integrations kit reads its policy through the loop kit, and run-gates keeps its reader at a commit

**Serves:** deviation DEPL-dShippedRelease-78

- **Departs from:** `DEPL-dShippedRelease-78@rev-15` [2 S42, 6 AC32]
- **Hand-off:** spec-to-code
- **Before:** Each kit mints one adapter named `read_policy_value`, and the grep prints one definition a kit.
- **After:** The integrations kit defines none and calls the loop kit's, by deviations 1229 and 1263, and refuses where that kit is absent. The run-gates kit has `read_policy_value` and `verdict_flow.py`'s `read_policy_at`, which answers for a commit that is not landed.
- **Cause:** builder discovery
- **Reason:** An adapter of its own would be the second home the finding asks to remove. The two readers of run-gates answer two questions.
- **Evidence:** `tools/run-gates/verdict_flow.py#read_policy_at`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-78
- **Made-by:** lease-dShippedRelease
- **Origin:** written
