# PLAY-dOrderedCharter-19 red-fix 1 — codebase-map kit selftest fixed in c24ad17b

**Serves:** red-fix PLAY-dOrderedCharter-19

- **Leg:** codebase-map kit selftest
- **Red line:** FAIL test_gate_template_finds_the_kit: No module named 'coverage_join'; FAIL test_remedy_paths_are_real: codebase-map requires the memory-tree kit's coverage_join.py
- **Files:** tools/codebase-map/selftest.py
- **Commit:** c24ad17b69a4df46e9fd9aeca765f71689540372
- **Rerun:** python -c over scratch layouts: map kit alone raises MapError, with the memory-tree copy map_lib imports; the two-stub kit raises No module named 'coverage_join', with the empty stub the three imports load · red without each fix, ok with it
- **Caused-by:** PLAY-dOrderedCharter-19
