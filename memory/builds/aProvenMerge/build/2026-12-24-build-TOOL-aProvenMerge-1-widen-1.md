# TOOL-aProvenMerge-1 widen 1 — shell-role widened

**Serves:** widen TOOL-aProvenMerge-1

- **Population:** shell-role
- **Keys:** `tools/push-main.sh`, `tools/push-main.test.sh`
- **Reason:** the lander's rows are check_merge_content, which calls git and resolve_commit_build beside it, and the suite's are its arms F7s to F7z, which use that block's shell fixture, so moving either out means moving what it calls
- **Caused-by:** TOOL-aProvenMerge-1
