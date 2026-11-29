# TOOL-dBoundRoles-13 widen 45 — encoding-js-sites widened

**Serves:** widen TOOL-dBoundRoles-13

- **Population:** encoding-js-sites
- **Keys:** `tools/roles/spawn-guard.js	js-io`
- **Reason:** the readFileSync at spawn-guard.js:356 hashes the file's raw bytes into a git blob id, so it must stay a Buffer and name no text encoding; landed on main unwidened when dBoundRoles' landing skipped the pre-push bar
- **Caused-by:** TOOL-dBoundRoles-13
