# TOOL-aLapsedWaiver-1 deviation 2 — the routed-commits self-test starts the run-gates kit's regen.py, and its leg's guard does not name that kit

**Serves:** deviation TOOL-aLapsedWaiver-1

- **Departs from:** TOOL-aLapsedWaiver-1@rev-4 [7. Gates]
- **Hand-off:** spec-to-code
- **Before:** the AC6, S3 and AC13 arms join `routed_commits.py --selftest`, and neither section 4 nor section 7 names the guard of the leg `routed-commits selftest`.
- **After:** the arms are built and start the real `regen.py`, `held_halves.py` and `profile_bar.py`. The guard stays as it is, so a change to those files alone does not select the leg. The arms 1t-f to 1t-j of the run-gates canary grade the same verb and are selected. TOOL-aLapsedWaiver-3 can add the three files to the guard, since it holds the descriptor.
- **Cause:** builder discovery
- **Reason:** the guard is declared in `tools/memory-tree/kit.toml` and rendered into `tools/gate-legs.json`. The open unit TOOL-aLapsedWaiver-3 declares both files, and a builder writes no path another open unit holds.
- **Evidence:** the `[gate_leg.gov]` guard of the leg in `tools/memory-tree/kit.toml` lists no path of the run-gates kit, read at c32506e3e8 (PINNED 2026-12-25).
- **Risk:** additive
- **Approver:** author, the gov-builder pass of TOOL-aLapsedWaiver-1, under `build.divergence` at `proceed-recorded`
- **Follow-through:** usage spec-to-code
- **Caused-by:** TOOL-aLapsedWaiver-1
- **Made-by:** owner
- **Origin:** written
