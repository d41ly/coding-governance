# TOOL-dSteadyHold-4 widen 2 — shell-role widened

**Serves:** widen TOOL-dSteadyHold-4

- **Population:** shell-role
- **Keys:** `tools/check-spec-tokens.test.sh`
- **Reason:** TOOL-dSteadyHold-4 converts the suite's fixture root to a native path once, one added shell line, since python reads those paths inside files where Git Bash converts nothing
- **Caused-by:** TOOL-dSteadyHold-4
