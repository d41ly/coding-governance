# DEPL-dShippedRelease-10 deviation 784 — the requires arm reads resolver calls alone and resolves names kit ids

**Serves:** deviation DEPL-dShippedRelease-10

- **Departs from:** `DEPL-dShippedRelease-10@rev-8` [S2, S3 and the arms table]
- **Hand-off:** spec-to-code
- **Before:** S2 says `resolves` lists sibling homes, and the arms table grades every `probe` edge, a kind whose detector also reads path literals.
- **After:** `resolves` lists entry ids, as `requires` does, and the arm reads literal `resolve_kit_dir` calls outside the inline copies of shared primitives; every edge found went to `resolves`, none to `requires`.
- **Cause:** builder discovery
- **Reason:** the Evidence section's predicate and AC5 both name `resolve_kit_dir` calls; a home may differ from its id, as `playbook` and `playbook-render` do; and in a scratch install holding only its `requires`, the loop, runtime, policy, drift-audit and memory-recall kits each passed their own check, so no miss refuses the kit.
- **Evidence:** `tools/playbook/check_layers.py#derive_resolver_edges`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-10
- **Made-by:** lease-dShippedRelease
- **Origin:** written
