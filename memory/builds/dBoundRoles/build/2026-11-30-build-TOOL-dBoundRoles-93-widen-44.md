# TOOL-dBoundRoles-93 widen 44 — path-literal-sites widened

**Serves:** widen TOOL-dBoundRoles-93

- **Population:** path-literal-sites
- **Keys:** `tools/hooks/scratch-guard.test.sh	backslash-path`
- **Reason:** the two BR93-AC8 PowerShell cases quoting a backslashed C: path, literal Windows text the scratch guard is tested on, landed on main unwidened when dBoundRoles' landing skipped the pre-push bar
- **Caused-by:** TOOL-dBoundRoles-93
