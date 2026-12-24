# TOOL-dMendedMail-10 deviation 4 — the symbol map is regenerated with the arm's planted function

**Serves:** deviation TOOL-dMendedMail-10

- **Departs from:** `TOOL-dMendedMail-10@rev-1` [4. Design, Files touched]
- **Hand-off:** spec-to-code
- **Before:** the files-touched list names the driver, its suite, the verbs template with its installed copy, and `help/loop.md`
- **After:** `memory/map/generated/symbols.json` is written too, by its generator: one row, for the `derive_message_id` the new arm plants in `tools/unattended/unattended.test.sh`
- **Cause:** builder discovery
- **Reason:** the symbol map lists every function under `tools/`, and the pre-commit freshness check refused the commit while the planted one, which section 7 asks for as the arm's failing case, was absent from it.
- **Evidence:** `memory/map/generated/symbols.json`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dMendedMail under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dMendedMail-10
- **Made-by:** owner
- **Origin:** written
