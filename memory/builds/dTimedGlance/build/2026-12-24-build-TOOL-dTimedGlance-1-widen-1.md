# TOOL-dTimedGlance-1 widen 1 — shell-role widened

**Serves:** widen TOOL-dTimedGlance-1

- **Population:** shell-role
- **Keys:** `tools/run-gates/run-gates.sh`, `tools/run-gates/run-gates.evidence.test.sh`
- **Reason:** every ps read of the runner goes through one bounded read whose callers each say when the table did not answer, and the evidence suite drives eight callers under a hung, a failing and the real ps
- **Caused-by:** TOOL-dTimedGlance-1
