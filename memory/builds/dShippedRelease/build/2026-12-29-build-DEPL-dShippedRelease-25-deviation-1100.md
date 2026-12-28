# DEPL-dShippedRelease-25 deviation 1100 — the change reaches files the list leaves out, and leaves one of its files alone

**Serves:** deviation DEPL-dShippedRelease-25

- **Departs from:** `DEPL-dShippedRelease-25@rev-7` [4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** The list names tools/run-gates/kit.toml and stops at memory/project/docs-undocumented.txt.
- **After:** tools/run-gates/kit.toml is unchanged, since its whole-directory rule ships receipt_fields.py. Beyond the list are tools/govkit/upgrade_walk.py, tools/govkit/usage.toml, tools/run-gates/README.md, help/deploy.md, memory/project/landed-steps.txt and the symbol map.
- **Cause:** builder discovery
- **Reason:** A new step id owes its row in the landed-steps ledger, a command a page shows owes a usage row, the kit's README lists each of its files, and the brief adds the usage row of placement.py. No open unit holds one of them.
- **Evidence:** `memory/project/landed-steps.txt`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-25
- **Made-by:** lease-dShippedRelease
- **Origin:** written
