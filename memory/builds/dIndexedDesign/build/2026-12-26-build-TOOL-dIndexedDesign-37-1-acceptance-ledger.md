# TOOL-dIndexedDesign-37 — acceptance ledger

**Serves:** log TOOL-dIndexedDesign-37
**Caused-by:** TOOL-dIndexedDesign-37

Every observation is the builder's, on 2026-12-26, node d, over this tree at base `6f74c84af4` with the pass's edits in
place. The step verdicts were read by a probe that passes every spec of every build through `parse_spec` and each declared
step through `derive_parallel_step`, before the edit and after it.

**Evidences:** TOOL-dIndexedDesign-37
- AC1 — `design_lib.check_meet_path` — True for `.memory-tree.conf`, `README.md`, `.gitattributes`,
  `tools/memory-tree/design_lib.py` and `tools/x/`; False for `tools/`, `src/*.py` and `../x`.
- AC2 — `python plan_streams.py --fixture --plant pair-root-file` — `write` exited 1 with one `pairing —` line naming
  `TOOL-tPlan-1` in `left`, `TOOL-tPlan-2` in `right` and `.memory-tree.conf`, no plan was written, and the case printed `PASS`.
- AC3 — `--plant parallel-step` — the root-file step read `no`, `derive_write_meet` returned the pair on
  `.memory-tree.conf`, and the case printed `PASS`.
- AC4 — `python gen_build_index.py --check` — it exited 0 with no stale region after the re-render, and step 17 of the
  aRepatriatedFork README reads `no`. The probe found that step flipped, `yes` to `no`, and no other step of any build.
- AC5 — `grep -n "TOOL-dIndexedDesign-37 S3"` — OWED to the close, as the criterion's permission line says: the ledger of
  TOOL-dIndexedDesign-15 gains its line under AC8 there, written by the main loop.

The staged break the spec names was seen by the builder: with the two-segment reading put back in `check_meet_path`'s place,
`pair-root-file` and `parallel-step` printed `FAIL` and every other case still passed.

Owed to the close: the legs of the spec's Gates section and the RED-first reading of the two `--selftest` arms, since no
self-test runs inside a pass.
