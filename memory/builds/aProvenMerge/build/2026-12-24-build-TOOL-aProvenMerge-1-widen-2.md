# TOOL-aProvenMerge-1 widen 2 — shell-role widened

**Serves:** widen TOOL-aProvenMerge-1

- **Population:** shell-role
- **Keys:** `tools/push-main.sh`, `tools/push-main.test.sh`
- **Reason:** the lander's row is the one line that sets how check_merge_content splits its paths, and the suite's are its arms F7aa to F7af, which use that block's shell fixture, so moving either out means moving what it calls
- **Caused-by:** TOOL-aProvenMerge-1
