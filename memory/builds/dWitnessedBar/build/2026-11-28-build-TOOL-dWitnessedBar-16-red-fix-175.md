# TOOL-dWitnessedBar-16 red-fix 175 — drift-audit selftest fixed in 0ff31edc

**Serves:** red-fix TOOL-dWitnessedBar-16

- **Leg:** drift-audit selftest
- **Red line:** FAIL citations: the report returns in a tree with drift-audit and no id grammar kit — the fixture unexpectedly has an id grammar kit beside it
- **Files:** tools/drift-audit/selftest.py
- **Commit:** 0ff31edcf6edc8afcc32818eedc85e225bf0b461
- **Rerun:** python i6_probe.py: over a make_repo citations tree, whose memory-tree/ dir exists without id_grammar.py, the new predicate reads True where the directory predicate read False · as stated
- **Caused-by:** TOOL-dWitnessedBar-16
