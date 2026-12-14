# TOOL-dEarlyRed-9 widen 9 — shell-role widened

**Serves:** widen TOOL-dEarlyRed-9

- **Population:** shell-role
- **Keys:** `tools/run-gates/run-gates.test.sh`
- **Reason:** TOOL-dEarlyRed-9's no-run-record case of arm 7c grows run-gates.test.sh from 3440 to 3457 code lines (DERIVED by sh_hygiene.py --measure): a one-leg fixture whose run records are removed after the bar at A, the attributed bar at B and its four assertions, net of 7c's fixture factored into build_cache_fixture and add_cache_b, the growth the spec's S8 names
- **Caused-by:** TOOL-dEarlyRed-9
