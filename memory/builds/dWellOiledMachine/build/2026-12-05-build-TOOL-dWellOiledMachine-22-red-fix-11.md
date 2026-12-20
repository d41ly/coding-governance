# TOOL-dWellOiledMachine-22 red-fix 11 — encoding posture (text IO names its encoding) fixed in a5484b2b

**Serves:** red-fix TOOL-dWellOiledMachine-22

- **Leg:** encoding posture (text IO names its encoding)
- **Red line:** tools/runtime/purposes.py@232583d9:178:11 — subprocess.run(...) names no encoding
- **Files:** tools/runtime/purposes.py
- **Commit:** a5484b2bb2379bf6ed16fd56c5a6dae3891375ce
- **Rerun:** python tools/gate-lint/encoding_posture.py memory/project/encoding-posture-sites.txt . tools skills ':!memory' → encoding-posture: OK — 256 tracked *.py graded, no undeclared file-io/subprocess site
- **Caused-by:** TOOL-dWellOiledMachine-22
