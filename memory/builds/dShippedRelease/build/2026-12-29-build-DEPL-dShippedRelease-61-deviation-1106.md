# DEPL-dShippedRelease-61 deviation 1106 — the census adds a harness, and the change reaches files the list leaves out

**Serves:** deviation DEPL-dShippedRelease-61

- **Departs from:** `DEPL-dShippedRelease-61@rev-4` [4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** The list names the harnesses, the step program and one help page.
- **After:** Beyond it are tools/govkit/codex_targets.py, a fixture that builds its child environment without any GOV name and spawns apply and update, then tools/policy/README.md and the symbol map.
- **Cause:** builder discovery
- **Reason:** S2 takes in each other harness the census prints, and it prints that fixture. The README states what the reader-coverage arm reads, which ask DEPL-dShippedRelease-170 changed. No open unit holds one of them.
- **Evidence:** `tools/govkit/codex_targets.py#run_fixture`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-61
- **Made-by:** lease-dShippedRelease
- **Origin:** written
