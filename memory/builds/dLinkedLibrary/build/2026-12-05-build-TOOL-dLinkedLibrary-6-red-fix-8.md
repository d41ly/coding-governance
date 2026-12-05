# TOOL-dLinkedLibrary-6 red-fix 8 — lexicon naming predicates fixed in 4f5ad498

**Serves:** red-fix TOOL-dLinkedLibrary-6

- **Leg:** lexicon naming predicates
- **Red line:** lexicon: verb offenders 1453 over pin 1452 — the new one `tools/memory-tree/library_views.py#check_fixture_plant`'s inner `gen`, whose leading token is no declared verb
- **Files:** tools/memory-tree/library_views.py
- **Commit:** 4f5ad49860bee5546e39aef52644499de97fbe0a
- **Rerun:** python tools/lexicon/lexicon.py --check: green · bash tools/lexicon/adopt-lexicon.sh --check (the lexicon wiring leg, red on the same count): green · library_views.py --fixture --plant views-unknown: exit 0
- **Caused-by:** TOOL-dLinkedLibrary-6
