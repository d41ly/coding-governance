# TOOL-dMendedShelf-2 widen 4 — shell-role widened

**Serves:** widen TOOL-dMendedShelf-2

- **Population:** shell-role
- **Keys:** `tools/hooks/scratch-guard.test.sh`
- **Reason:** S8's run_grant_hook writes its stdout to a scratch file and sets sgg_out and sgg_rc in the caller's shell, one net code line, which spec TOOL-dMendedShelf-2 section 4 names, measured at 5c780306
- **Caused-by:** TOOL-dMendedShelf-2
