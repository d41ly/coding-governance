# TOOL-dMendedMail-7 deviation 2 — the symbol map is regenerated with the new function

**Serves:** deviation TOOL-dMendedMail-7

- **Departs from:** `TOOL-dMendedMail-7@rev-1` [4. Design, Files touched]
- **Hand-off:** spec-to-code
- **Before:** the files-touched list names `tools/loop/loop_witness.py` and `tools/loop/guard.py` alone
- **After:** `memory/map/generated/symbols.json` is written too, by its generator: one row, for `read_fixture_git`
- **Cause:** builder discovery
- **Reason:** the symbol map lists every function under `tools/`, and the pre-commit freshness check refused the commit while the new one was absent from it.
- **Evidence:** `memory/map/generated/symbols.json`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dMendedMail under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dMendedMail-7
- **Made-by:** owner
- **Origin:** written
