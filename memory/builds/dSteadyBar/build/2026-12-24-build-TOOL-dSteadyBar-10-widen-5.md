# TOOL-dSteadyBar-10 widen 5 — shell-role widened

**Serves:** widen TOOL-dSteadyBar-10

- **Population:** shell-role
- **Keys:** `tools/run-gates/run-gates.sh`, `tools/run-gates/run-gates.evidence.test.sh`
- **Reason:** the census bounds its ps read with the shell itself and the selection child takes its environment; the evidence suite gains the hung ps on a host whose timeout does not run
- **Caused-by:** TOOL-dSteadyBar-10
