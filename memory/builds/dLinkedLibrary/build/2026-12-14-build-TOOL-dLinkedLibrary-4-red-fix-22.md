# TOOL-dLinkedLibrary-4 red-fix 22 — codebase-map kit selftest fixed in a28c8c61

**Serves:** red-fix TOOL-dLinkedLibrary-4

- **Leg:** codebase-map kit selftest
- **Red line:** FAIL gate-coverage: green on this tree: this repo's own installed gate does not compare every engine artifact
- **Files:** memory/map/generated/symbols.json, tools/codebase-map/gen_map.py, tools/codebase-map/map_lib.py, tools/codebase-map/selftest.py, tools/codebase-map/test_codebase_map.py
- **Commit:** a28c8c61147b681981cabf9b7f66b45665b68741
- **Rerun:** test_codebase_map.py exits 0; check_gate_coverage.py ok over 5 artifacts; the three gate-coverage arms called directly pass; the suite awaits VERIFYING
- **Caused-by:** TOOL-dLinkedLibrary-4
