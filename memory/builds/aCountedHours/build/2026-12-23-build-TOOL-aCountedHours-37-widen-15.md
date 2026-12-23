# TOOL-aCountedHours-37 widen 15 — shell-role widened

**Serves:** widen TOOL-aCountedHours-37

- **Population:** shell-role
- **Keys:** `tools/run-gates/pass-legs.sh`, `tools/run-gates/run-gates.test.sh`, `tools/workflows/unattended-build.test.sh`
- **Reason:** the closing review's fixes compare a copy's owner line in the shell function that sweeps the copies, and the arms for them sit in the two suites that already hold the pass-leg runner's and the unit harness's
- **Caused-by:** TOOL-aCountedHours-37
