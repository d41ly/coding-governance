# DEPL-dShippedRelease-12 deviation 829 — the change reaches files the spec does not list

**Serves:** deviation DEPL-dShippedRelease-12

- **Departs from:** `DEPL-dShippedRelease-12@rev-6` [4, Files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched holds no `tools/govkit/usage.toml`, `tools/loop/README.md`, `tools/loop/kit.toml`, `help/runtime.md` or `tools/run-gates/selftest-budgets.txt`.
- **After:** Each is changed: a usage row per new verb, the kit's own page, the policy keys the kit now reads, the wait kind's sentence and the lander suite's budget row.
- **Cause:** builder discovery
- **Reason:** The docs leg reads a shown verb off its usage row, the kit's descriptor names the keys its code reads, the help page counts the wait kinds, and the suite gains rows its budget did not price. No open unit of the run holds one of them.
- **Evidence:** `tools/loop/deploy_items.py#main`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-12
- **Made-by:** lease-dShippedRelease
- **Origin:** written
