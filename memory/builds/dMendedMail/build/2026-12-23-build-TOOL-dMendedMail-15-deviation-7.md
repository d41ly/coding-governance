# TOOL-dMendedMail-15 deviation 7 — the symbol map is regenerated with the new functions

**Serves:** deviation TOOL-dMendedMail-15

- **Departs from:** `TOOL-dMendedMail-15@rev-2` [4. Design, Files touched]
- **Hand-off:** spec-to-code
- **Before:** the files-touched list names twelve paths, none of them under `memory/map/`
- **After:** `memory/map/generated/symbols.json` is written too, by its generator, with the rows of the functions this unit adds
- **Cause:** builder discovery
- **Reason:** the symbol map lists every function under `tools/`, and the pre-commit freshness check refuses a commit whose new functions are absent from it.
- **Evidence:** `memory/map/generated/symbols.json`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dMendedMail under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dMendedMail-15
- **Made-by:** owner
- **Origin:** written
