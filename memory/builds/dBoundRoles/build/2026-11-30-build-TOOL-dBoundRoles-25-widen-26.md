# TOOL-dBoundRoles-25 widen 26 — shell-role widened

**Serves:** widen TOOL-dBoundRoles-25

- **Population:** shell-role
- **Keys:** `tools/check-playbook-parity.test.sh`, `tools/lib/resolve-python.test.sh`, `tools/workflows/check-protocol-parity.test.sh`, `tools/workflows/check-verifier-fanout.test.sh`
- **Reason:** the shell lines unit TOOL-dBoundRoles-25 added to check-playbook-parity.test.sh, resolve-python.test.sh, check-protocol-parity.test.sh, check-verifier-fanout.test.sh, measured at its landing on main, where dBoundRoles' landing skipped the pre-push bar that would have owed this widen
- **Caused-by:** TOOL-dBoundRoles-25
