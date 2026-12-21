# TOOL-dEarlyRed-1 widen 2 — shell-role widened

**Serves:** widen TOOL-dEarlyRed-1

- **Population:** shell-role
- **Keys:** `tools/run-gates/pass-legs.sh`, `tools/run-gates/run-gates.test.sh`
- **Reason:** TOOL-dEarlyRed-1 runs the shell scans from pass-legs.sh after its runner, growing it from 314 to 323 code lines as its spec's S4 names, and its suite arm 14h2 grows run-gates.test.sh from 3370 to 3401; moving shell to Python is a non-goal of this build
- **Caused-by:** TOOL-dEarlyRed-1
