# TOOL-dLinkedLibrary-18 red-fix 1 — encoding posture (text IO names its encoding) fixed in ae7e9561

**Serves:** red-fix TOOL-dLinkedLibrary-18

- **Leg:** encoding posture (text IO names its encoding)
- **Red line:** GATE FAIL  encoding posture (text IO names its encoding)  (exit 1) — tools/lib/region.py: 1 unencoded [subprocess] call(s)
- **Files:** tools/lib/region.py, tools/lib/resolve-python.test.sh
- **Commit:** ae7e9561bffbefc2d16e465ce1e39300f074a0d4
- **Rerun:** python tools/gate-lint/encoding_posture.py memory/project/encoding-posture-sites.txt . tools skills ':!memory' · rc 0, OK — 247 tracked *.py graded, no undeclared file-io/subprocess site
- **Caused-by:** TOOL-dLinkedLibrary-18
