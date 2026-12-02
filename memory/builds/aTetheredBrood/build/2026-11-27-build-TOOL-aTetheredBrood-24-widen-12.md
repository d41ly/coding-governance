# TOOL-aTetheredBrood-24 widen 12 — shell-role widened

**Serves:** widen TOOL-aTetheredBrood-24

- **Population:** shell-role
- **Keys:** `tools/push-main.sh`, `tools/push-main.test.sh`, `tools/lib/resolve-python.test.sh`, `tools/run-gates/post-merge.sh`
- **Reason:** the reconcile of origin/main a9dcf939: each file grew on both sides, each side's widening covered its own growth, and the merge-rows driver kept one side's row per key; the merged counts are the two growths summed
- **Caused-by:** TOOL-aTetheredBrood-24
