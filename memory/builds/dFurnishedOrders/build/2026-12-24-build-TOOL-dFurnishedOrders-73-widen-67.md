# TOOL-dFurnishedOrders-73 widen 67 — spec-token-waivers widened

**Serves:** widen TOOL-dFurnishedOrders-73

- **Population:** spec-token-waivers
- **Keys:** `answered-calls self-test <- tools/roles/roles_lib.py`, `answered-calls self-test <- tools/roles/agents/gov-reuse-scout.agent.md`, `manifest-check self-test <- tools/codebase-map/map_lib.py`, `manifest-check self-test <- tools/codebase-map/map_diff.py`
- **Reason:** TOOL-dFurnishedOrders-73 S3 puts the files the two suites read into the guards of answered-calls self-test and manifest-check self-test; the live specs these rows hold are other builds', whose cure asks TOOL-dFurnishedOrders-68 and TOOL-dFurnishedOrders-69 name
- **Caused-by:** TOOL-dFurnishedOrders-73
