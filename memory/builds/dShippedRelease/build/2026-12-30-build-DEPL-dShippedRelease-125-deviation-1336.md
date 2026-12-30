# DEPL-dShippedRelease-125 deviation 1336 — files beyond the spec's list

**Serves:** deviation DEPL-dShippedRelease-125

- **Departs from:** `DEPL-dShippedRelease-125@rev-11` [4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** The list names the files.
- **After:** Also `tools/workflows/review_pin.py` with its README, `tools/policy/README.md`, `tools/loop/README.md`, `tools/runtime/owner_items.py`, `help/loop.md`, the generated map and the kickoff manifest's stamp. `tools/loop/loop.toml` gains the claim of the hook `session-tick.sh`, a red DEPL-dShippedRelease-78 left. Of the files listed, `tools/unattended/SKILL.template.md`, the protocol, `tools/integrations/kit.toml`, the engine, `ci_emit.py`, `receipt_schema_5.py`, `record-kinds.toml`, `help/release.md`, `adopt-run-gates.test.sh` and `push-main.test.sh` are not touched, since their items stood.
- **Cause:** builder discovery
- **Reason:** Each would be wrong without its line, and no open unit holds one.
- **Evidence:** `tools/loop/loop.toml`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-125
- **Made-by:** lease-dShippedRelease
- **Origin:** written
