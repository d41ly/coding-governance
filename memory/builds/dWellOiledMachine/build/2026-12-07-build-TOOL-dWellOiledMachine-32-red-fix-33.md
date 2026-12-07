# TOOL-dWellOiledMachine-32 red-fix 33 — encoding posture fixed in f8bde5b6

**Serves:** red-fix TOOL-dWellOiledMachine-32

- **Leg:** encoding posture
- **Red line:** tools/runtime/act.py@24ec0af1:470:19 — .read_text(...) names no encoding
- **Files:** tools/runlog/selftest.py, tools/runtime/act.py
- **Commit:** f8bde5b6f64bc2b7419aefe36eb6e9a67d32728a
- **Rerun:** python tools/gate-lint/encoding_posture.py memory/project/encoding-posture-sites.txt . tools skills ':!memory': OK, 265 tracked *.py graded
- **Caused-by:** TOOL-dWellOiledMachine-32
