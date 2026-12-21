# TOOL-dGradedGrowth-17 deviation 17 — the two lists of what the scan does not see are wider than the one of the spec

**Serves:** deviation TOOL-dGradedGrowth-17

- **Departs from:** `TOOL-dGradedGrowth-17@rev-1` [§4 What this does not check]
- **Hand-off:** spec-to-code
- **Before:** a handler from a variable or an argument, or one that spells its `$(` with an escape or over a continued line; arithmetic handed over as a quoted word; the lines dropped after a `<<` tag inside a quoted string
- **After:** the README and the docstring also name a handler from the output of a command or split between two quotes, arithmetic from a variable, a source bash rejects as a syntax error, the lines dropped after a quoted tag whose own line ends inside a quote or a `$(…)`, and the alias that holds a quote, kept from the older list
- **Cause:** builder discovery
- **Reason:** The comparison with bash found the first four, and none can be read without evaluating the source or changing `read_code_lines`, which the spec leaves out.
- **Evidence:** `tools/gate-lint/sh_hygiene.py#run_spawn_scan`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dGradedGrowth under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dGradedGrowth-17
- **Made-by:** lease-dGradedGrowth
- **Origin:** written
