# TOOL-dWellOiledMachine-1 red-fix 1 — encoding posture (text IO names its encoding) fixed in 2c7f0a68

**Serves:** red-fix TOOL-dWellOiledMachine-1

- **Leg:** encoding posture (text IO names its encoding)
- **Red line:** tools/runtime/selftest.py: 2 unencoded [subprocess] call(s) and no registry row declares them — pass encoding="utf-8"
- **Files:** tools/runtime/selftest.py, tools/runtime/spike.py
- **Commit:** 2c7f0a683850f37382d90cc1d740a6c2f0ceaf49
- **Rerun:** python3 tools/gate-lint/encoding_posture.py memory/project/encoding-posture-sites.txt . tools skills ':!memory' · encoding-posture: OK — 250 tracked *.py graded, 121 declared site(s) in 15 row(s), no undeclared file-io/subprocess site
- **Caused-by:** TOOL-dWellOiledMachine-1
