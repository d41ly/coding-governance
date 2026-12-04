# TOOL-aLoweredFloor-12 widen 4 — shell-role widened

**Serves:** widen TOOL-aLoweredFloor-12

- **Population:** shell-role
- **Keys:** `tools/gate-lint/fork-count.sh`
- **Reason:** the reconcile merge of origin/main 6dbd3819: this build's unit 5 and main's KICK-aKeptRoute-1 each added 4 code lines to fork-count.sh from 344, and each widened the row to 348 (widen-2 here, KICK-aKeptRoute-1-widen-17 there); the merged file holds both, so the counter measures 352 (DERIVED by sh_hygiene.py --shell-role --measure over the merged tree), under the owner's approval of 2026-12-03 to widen fork-count.sh's row
- **Caused-by:** TOOL-aLoweredFloor-12
