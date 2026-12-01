# TOOL-dWitnessedBar-16 red-fix 173 — drift-audit selftest fixed in a8a6d45b

**Serves:** red-fix TOOL-dWitnessedBar-16

- **Leg:** drift-audit selftest
- **Red line:** FAIL a waived spec is silent — not a ledger row, so it waives nothing; then FileExistsError at (r / _mt).mkdir() in test_backlog_ask_signals
- **Files:** memory/map/generated/symbols.json, tools/drift-audit/selftest.py
- **Commit:** a8a6d45b05c6aa924bf36e7d7898cffa4e2a85b8
- **Rerun:** python i4_probe.py: legacy_ledger.read_rows(path, 2) over the row render_waiver_row returns reads 1 keyed and 0 refused for both fixture units, the old three-field row 0 keyed and 1 refused; mkdir(exist_ok=True) over the existing dir passes where a bare mkdir raises FileExistsError · as stated
- **Caused-by:** TOOL-dWitnessedBar-16
