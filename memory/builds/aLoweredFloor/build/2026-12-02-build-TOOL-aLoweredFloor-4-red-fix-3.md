# TOOL-aLoweredFloor-4 red-fix 3 — encoding posture (text IO names its encoding) fixed in dc8d536a

**Serves:** red-fix TOOL-aLoweredFloor-4

- **Leg:** encoding posture (text IO names its encoding)
- **Red line:** [subprocess] tools/process-monitor/leak_shapes.py@2e26b64e:1770:11 — subprocess.run(...) names no encoding
- **Files:** tools/process-monitor/leak_shapes.py
- **Commit:** dc8d536a1c68a118c2342a3da30b7c557c1dc724
- **Rerun:** python3 tools/gate-lint/encoding_posture.py memory/project/encoding-posture-sites.txt . tools skills :!memory · exit 0
- **Caused-by:** TOOL-aLoweredFloor-4
