# TOOL-aHeldSuite-1 red-fix 1 — encoding posture (text IO names its encoding) fixed in e07c2f86

**Serves:** red-fix TOOL-aHeldSuite-1

- **Leg:** encoding posture (text IO names its encoding)
- **Red line:** [subprocess] tools/codebase-map/selftest.py@67a4897d:474:13 — subprocess.run(...) names no encoding
- **Files:** tools/codebase-map/selftest.py
- **Commit:** e07c2f863601f59e83363fa5b2868b774b43864c
- **Rerun:** python3 tools/gate-lint/encoding_posture.py memory/project/encoding-posture-sites.txt . tools skills :!memory · OK, no undeclared file-io/subprocess site
- **Caused-by:** TOOL-aHeldSuite-1
