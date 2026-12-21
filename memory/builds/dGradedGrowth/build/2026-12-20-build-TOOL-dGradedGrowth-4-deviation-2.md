# TOOL-dGradedGrowth-4 deviation 2 — the map also holds a backtick and an arithmetic-command context

**Serves:** deviation TOOL-dGradedGrowth-4

- **Departs from:** `TOOL-dGradedGrowth-4@rev-1` [§4 The map]
- **Hand-off:** spec-to-code
- **Before:** a stack holds the open contexts: code, double quotes, `${…}`, `$(…)` and `$((…))`
- **After:** the stack holds two more: a backtick substitution, which is code with its own quoting, and a `((…))` command, which opens no heredoc at `<<`
- **Cause:** builder discovery
- **Reason:** Bash gives both their own quoting. Without the first, a quote inside backticks inside double quotes flips the reading of what follows; without the second, a shift in an arithmetic command reads as a heredoc opener. No substitution in the 200 shell sources of this tree reads differently either way (DERIVED: the pass probe).
- **Evidence:** `tools/gate-lint/sh_hygiene.py#derive_literal_map`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dGradedGrowth under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dGradedGrowth-4
- **Made-by:** lease-dGradedGrowth
- **Origin:** written
