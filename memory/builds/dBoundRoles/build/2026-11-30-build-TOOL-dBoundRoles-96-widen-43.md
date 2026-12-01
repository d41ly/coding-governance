# TOOL-dBoundRoles-96 widen 43 — path-literal-sites widened

**Serves:** widen TOOL-dBoundRoles-96

- **Population:** path-literal-sites
- **Keys:** `tools/hooks/actions-free.fixture.sh	backslash-path`
- **Reason:** the two PowerShell fixture calls quoting a backslashed C: path that the close's reconcile merge 1d2e6d27f resolved into actions-free.fixture.sh, literal Windows text the fixture feeds the guard, landed on main unwidened when dBoundRoles' landing skipped the pre-push bar
- **Caused-by:** TOOL-dBoundRoles-96
