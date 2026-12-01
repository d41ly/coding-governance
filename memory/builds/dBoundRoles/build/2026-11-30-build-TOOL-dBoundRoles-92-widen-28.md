# TOOL-dBoundRoles-92 widen 28 — shell-role widened

**Serves:** widen TOOL-dBoundRoles-92

- **Population:** shell-role
- **Keys:** `tools/check-wiring.test.sh`, `tools/memory-tree/check-memory-hygiene.test.sh`, `tools/roles/spawn-guard.test.sh`, `tools/unattended/unattended.sh`, `tools/unattended/unattended.test.sh`, `tools/workflows/unattended-build.test.sh`
- **Reason:** the shell lines unit TOOL-dBoundRoles-92 added to check-wiring.test.sh, check-memory-hygiene.test.sh, spawn-guard.test.sh, unattended.sh, unattended.test.sh, unattended-build.test.sh, measured at its landing on main, where dBoundRoles' landing skipped the pre-push bar that would have owed this widen
- **Caused-by:** TOOL-dBoundRoles-92
