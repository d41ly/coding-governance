# TOOL-aCountedHours-25 widen 1 — shell-role widened

**Serves:** widen TOOL-aCountedHours-25

- **Population:** shell-role
- **Keys:** `tools/hooks/scratch-guard.test.sh`, `tools/roles/adopt-roles.test.sh`, `tools/roles/spawn-guard.test.sh`
- **Reason:** TOOL-aCountedHours-25 adds the pointer-prompt rows its spec's section 7 declares as New arm lines; they drive the two hooks and the renderer over fixture files, so they stay in these suites
- **Caused-by:** TOOL-aCountedHours-25
