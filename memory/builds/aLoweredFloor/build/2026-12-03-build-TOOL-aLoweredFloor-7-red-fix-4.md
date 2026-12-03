# TOOL-aLoweredFloor-7 red-fix 4 — cleanup posture (a tree removal that swallows its error) fixed in 7865feb1

**Serves:** red-fix TOOL-aLoweredFloor-7

- **Leg:** cleanup posture (a tree removal that swallows its error)
- **Red line:** [cleanup] tools/run-gates/py_reads.py@4ae8e33b:677:9 — rmtree(..., ignore_errors=True) swallows its error
- **Files:** help/pass-legs.md, memory/map/generated/symbols.json, tools/run-gates/py_reads.py
- **Commit:** 7865feb19d95a3bca92f8a32195b18f2831d0eee
- **Rerun:** python3 tools/gate-lint/encoding_posture.py --cleanup · exit 0, the leg's own argv
- **Caused-by:** TOOL-aLoweredFloor-7
