# TOOL-dWitnessedBar-16 red-fix 174 — codebase-map kit selftest fixed in 81a00d40

**Serves:** red-fix TOOL-dWitnessedBar-16

- **Leg:** codebase-map kit selftest
- **Red line:** FAIL test_remedy_paths_are_real AssertionError: map_lib.MapError: --seed-baseline: no HEAD: fatal: not a git repository, so the seeded rows have no sha to carry
- **Files:** tools/codebase-map/selftest.py
- **Commit:** 81a00d405f375843bd15b9a4514666c80eb6abe3
- **Rerun:** python i5_probe.py: legacy_ledger.read_head_sha over a repository made by the fixture's three git calls reads a 40-hex sha, over a bare .git dir (None, 'no HEAD: fatal: not a git repository') · as stated
- **Caused-by:** TOOL-dWitnessedBar-16
