# TOOL-aTetheredBrood-8 red-fix 5 — leak shapes (every leftover ends within its bound) fixed in 8a4e797b

**Serves:** red-fix TOOL-aTetheredBrood-8

- **Leg:** leak shapes (every leftover ends within its bound)
- **Red line:** shape amp-native RED: expected LEFTOVER, and read 39720 python.exe KEPT (7a declared detachment, and its session lives)
- **Files:** memory/map/generated/symbols.json, tools/process-monitor/owner.py, tools/process-monitor/selftest.py
- **Commit:** 8a4e797b6ebf76b8e9de78ea8ea494d30ff93742
- **Rerun:** python tools/process-monitor/leak_shapes.py --shape amp-native stop-bash-native-grandchild nohup-native: ok for each, with the session's keys scrubbed
- **Caused-by:** TOOL-aTetheredBrood-8
