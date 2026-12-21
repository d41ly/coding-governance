# TOOL-dWellOiledMachine-93 deviation 932 — the Gates pattern is carried in design_lib as a gated copy of the arm_walk block, not moved out of the checker

**Serves:** deviation TOOL-dWellOiledMachine-93

- **Departs from:** TOOL-dWellOiledMachine-93@rev-4 [§2 S1, S2]
- **Hand-off:** spec-to-code
- **Before:** S1 moves `GATES_HEAD` whole from `tools/check-spec-tokens.py` into `tools/memory-tree/design_lib.py` and moves `scan_arm_covers`' arm-line loop there as `read_spec_arm_lines`; S2 has the checker bind `GATES_HEAD` from the kit as it binds `NOT_A_TOKEN`.
- **After:** `design_lib.py` carries the checker's `arm_walk` block (`GATES_HEAD`, `extract_gates`, `scan_arm_lines`) byte-identical, and `read_spec_arm_lines(text)` reads arm lines through it. The checker keeps the block as its canonical copy, and its `read_arm_lines`, which `scan_arm_covers` and `scan_arm_labels` read, now reads its lines from `load_design_lib().read_spec_arm_lines`. So both callers read one arm-line parse and one Gates pattern, and the `arm_walk` row of `resolve-python.test.sh`'s parity table holds every copy to the canonical.
- **Cause:** builder discovery
- **Reason:** since this spec's base, TOOL-dWitnessedBar-51 S20 has made `GATES_HEAD` and the arm walk the `arm_walk` parity block, canonical in the checker and carried inline by `seen_red.py`. Moving the pattern out of the checker would leave that row's canonical without its block. Re-pointing the row means editing `tools/lib/resolve-python.test.sh`, which this pass's dispatch does not declare. Also, `scan_arm_covers` no longer holds its own loop: it reads `read_arm_lines` (TOOL-dFairHearing-48 S9).
- **Evidence:** the arm_walk block in `tools/check-spec-tokens.py` and `tools/memory-tree/seen_red.py`; the `arm_walk` row in `tools/lib/resolve-python.test.sh`; a `diff` of the block extracted from the checker against the one in `design_lib.py`, which printed nothing; the AC3 probe that the acceptance ledger `memory/builds/dWellOiledMachine/build/2026-12-06-build-TOOL-dWellOiledMachine-93-acceptance-ledger.md` records.
- **Risk:** additive
- **Approver:** author, the gov-builder pass of TOOL-dWellOiledMachine-93, recorded in its acceptance ledger
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Caused-by:** TOOL-dWellOiledMachine-62
