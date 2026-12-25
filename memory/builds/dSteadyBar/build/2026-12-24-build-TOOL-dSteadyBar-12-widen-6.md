# TOOL-dSteadyBar-12 widen 6 — shell-role widened

**Serves:** widen TOOL-dSteadyBar-12

- **Population:** shell-role
- **Keys:** `tools/run-gates/run-gates.sh`, `tools/run-gates/run-gates.evidence.test.sh`, `tools/run-gates/run-gates.test.sh`
- **Reason:** the census's own shell bounds and kills its ps, the evidence suite stops that shell's caller three ways and reads a ps that fails after its rows, and the canary asserts that no govkit or process-monitor child writes bytecode
- **Caused-by:** TOOL-dSteadyBar-12
