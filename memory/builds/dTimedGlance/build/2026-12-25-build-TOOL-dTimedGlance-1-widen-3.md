# TOOL-dTimedGlance-1 widen 3 — shell-role widened

**Serves:** widen TOOL-dTimedGlance-1

- **Population:** shell-role
- **Keys:** `tools/run-gates/run-gates.sh`
- **Reason:** the start-up lookup of the process monitor stands in resolve_procmon_scope again, a function with its own local and closing lines, because the merge-loss check refuses the loss of that definition
- **Caused-by:** TOOL-dTimedGlance-1
