# TOOL-aDietedBar-1 red-fix 2 — encoding posture (an entry point writes stdout as UTF-8) fixed in 59589ac9

**Serves:** red-fix TOOL-aDietedBar-1

- **Leg:** encoding posture (an entry point writes stdout as UTF-8)
- **Red line:** tools/run-gates/measure_legs.py: the registry declares [stdout] and the scan no longer finds it — delete the row, or a drained site leaves a widened exemption behind
- **Files:** memory/builds/aDietedBar/README.md, memory/builds/aDietedBar/build/2026-12-02-build-TOOL-aDietedBar-1-red-fix-1.md, memory/project/encoding-stdout-sites.txt
- **Commit:** 59589ac98988af17fb411ef7ab69830f7d2d1b1b
- **Rerun:** python3 tools/gate-lint/encoding_posture.py --stdout memory/project/encoding-stdout-sites.txt . tools skills ':!memory' · exit 0
- **Caused-by:** TOOL-aDietedBar-1
