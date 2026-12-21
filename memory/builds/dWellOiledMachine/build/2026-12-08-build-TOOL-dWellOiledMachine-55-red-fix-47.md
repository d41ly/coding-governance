# TOOL-dWellOiledMachine-55 red-fix 47 — install-prefix (shipped surface) fixed in d293403c

**Serves:** red-fix TOOL-dWellOiledMachine-55

- **Leg:** install-prefix (shipped surface)
- **Red line:** tools/runtime/selftest.py names a fixture remote's hook directory after the hooks kit
- **Files:** tools/runtime/lease_store.py, tools/runtime/selftest.py
- **Commit:** d293403cd584bd2ad8a421ddb605ad365fd1f249
- **Rerun:** python -c selftest.test_lease_store() from tools/runtime: 9 of 9 held in 43 s (PINNED 2026-12-08); py_compile of both files: ok
- **Caused-by:** TOOL-dWellOiledMachine-55
