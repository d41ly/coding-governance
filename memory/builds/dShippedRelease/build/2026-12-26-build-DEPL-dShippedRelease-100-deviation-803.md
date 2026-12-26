# DEPL-dShippedRelease-100 deviation 803 — the generated files and the shell ledger move in the pass commit

**Serves:** deviation DEPL-dShippedRelease-100

- **Departs from:** `DEPL-dShippedRelease-100@rev-4` [4, Files touched]
- **Hand-off:** spec-to-code
- **Before:** the Files touched list names no file of `memory/map/generated/` and not `memory/project/shell-role.txt`.
- **After:** `symbols.json` of that directory is re-rendered by its own write mode, and the suite row of the shell ledger is widened to the measured lines through `ratchet.py widen`, with its record.
- **Cause:** builder discovery
- **Reason:** the checker gains one function, which that file renders, and the new arm grows a shell file the ledger holds at its row.
- **Evidence:** `tools/check-spec-tokens.py#read_ended_row` and `tools/gate-lint/sh_hygiene.py#measure_code_lines`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-100
- **Made-by:** lease-dShippedRelease
- **Origin:** written
