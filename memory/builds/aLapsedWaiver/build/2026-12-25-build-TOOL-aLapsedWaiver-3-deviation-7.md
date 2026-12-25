# TOOL-aLapsedWaiver-3 deviation 7 — the guard of the leg routed-commits selftest names the three run-gates files its arms start, which the spec does not mention

**Serves:** deviation TOOL-aLapsedWaiver-3

- **Departs from:** TOOL-aLapsedWaiver-3@rev-3 [7. Gates]
- **Hand-off:** spec-to-code
- **Before:** sections 4 and 7 name the `reads` reason of the leg in `tools/memory-tree/kit.toml` and no change of a guard.
- **After:** the `[gate_leg.gov]` guard of the leg `routed-commits selftest` also lists `regen.py`, `held_halves.py` and `profile_bar.py` of the run-gates kit, so a change to one of them selects the leg.
- **Cause:** builder discovery
- **Reason:** the arms of TOOL-aLapsedWaiver-1 start those three files, and this unit holds the descriptor. The work order asks for it.
- **Evidence:** deviation 2 of TOOL-aLapsedWaiver-1, which left the change to this unit.
- **Risk:** additive
- **Approver:** author, the gov-builder pass of TOOL-aLapsedWaiver-3, under `build.divergence` at `proceed-recorded`
- **Follow-through:** usage spec-to-code
- **Caused-by:** TOOL-aLapsedWaiver-3
- **Made-by:** owner
- **Origin:** written
