# TOOL-dWitnessedBar-16 red-fix 172 — codebase-map kit selftest fixed in 0bf6a74a

**Serves:** red-fix TOOL-dWitnessedBar-16

- **Leg:** codebase-map kit selftest
- **Red line:** FAIL test_baseline_additions_from_git: AssertionError: ({}, 'compared at upstream/main tip')
- **Files:** tools/codebase-map/selftest.py
- **Commit:** 0bf6a74a2a2e47a6063ce19ec91a7759d4f14c00
- **Rerun:** python -c over a scratch repo whose upstream/main is HEAD: resolve_compare_base's note is 'compared at upstream/main tip', the seeded sha not in it, the new equality true · True
- **Caused-by:** TOOL-dWitnessedBar-16
