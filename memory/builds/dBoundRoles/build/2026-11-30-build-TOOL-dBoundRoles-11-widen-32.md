# TOOL-dBoundRoles-11 widen 32 — shell-role widened

**Serves:** widen TOOL-dBoundRoles-11

- **Population:** shell-role
- **Keys:** `tools/memory-tree/check-memory-hygiene.sh`, `tools/memory-tree/marker-contract.test.sh`, `tools/unattended/check-pass-order.sh`, `tools/unattended/lib-unattended.sh`
- **Reason:** the shell lines unit TOOL-dBoundRoles-11 added to check-memory-hygiene.sh, marker-contract.test.sh, check-pass-order.sh, lib-unattended.sh, measured at its landing on main, where dBoundRoles' landing skipped the pre-push bar that would have owed this widen
- **Caused-by:** TOOL-dBoundRoles-11
