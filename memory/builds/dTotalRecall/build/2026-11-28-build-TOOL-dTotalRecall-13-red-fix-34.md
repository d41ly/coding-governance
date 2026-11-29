# TOOL-dTotalRecall-13 red-fix 34 — codebase-map kit selftest fixed in 4ed858a6

**Serves:** red-fix TOOL-dTotalRecall-13

- **Leg:** codebase-map kit selftest
- **Red line:** FAIL test_kit_commits_to_abspath: `Path(__file__).resolve()` in the kit — tools/codebase-map/map_lib.py@50f0bb52:53: _KIT_DIR = str(Path(__file__).resolve().parent)
- **Files:** tools/codebase-map/map_lib.py
- **Commit:** 4ed858a67db09ae690a778638283cda92c25cb98
- **Rerun:** python -c: map_lib imports, _KIT_DIR == str(kit_dir()), and map_lib.py holds 0 uncommented __file__ lines with .resolve() · True, 0 lines (PINNED, 2026-11-28)
- **Caused-by:** TOOL-dTotalRecall-13
