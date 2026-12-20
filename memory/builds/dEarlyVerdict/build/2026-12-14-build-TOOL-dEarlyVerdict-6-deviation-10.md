# TOOL-dEarlyVerdict-6 deviation 10 — the P1 detail text moves into two minted helpers the inventory does not list

**Serves:** deviation TOOL-dEarlyVerdict-6

- **Departs from:** `TOOL-dEarlyVerdict-6@rev-1` [§4 Inventory]
- **Hand-off:** spec-to-code
- **Before:** the inventory mints check_staged_names, read_rename_sources, the --staged mode and st_instruments
- **After:** also mints render_verb_detail and render_unruled_tail, which measure_pass and check_staged_names both call, so the refusal text has one home; the bar's text is byte-identical
- **Cause:** builder discovery
- **Reason:** the charter's reuse rule extracts at the second instance rather than copying the DEBT text into the staged mode; both names answered OK from the lexicon on 2026-12-14
- **Evidence:** tools/lexicon/lexicon.py#render_verb_detail
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dEarlyVerdict under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyVerdict-6
- **Made-by:** lease-dEarlyVerdict
