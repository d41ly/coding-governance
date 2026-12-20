# TOOL-dGradedGrowth-4 deviation 1 — a single quote quotes in a pattern operator inside double quotes

**Serves:** deviation TOOL-dGradedGrowth-4

- **Departs from:** `TOOL-dGradedGrowth-4@rev-1` [§4 The map]
- **Hand-off:** spec-to-code
- **Before:** inside a `${…}` that is itself in double quotes, a single quote is an ordinary character
- **After:** a single quote there is ordinary after a default operator such as `:-`, and quotes after a pattern operator, which is `#`, `%`, `/`, `^` or `,`
- **Cause:** builder discovery
- **Reason:** The section says the rules are those of bash, and bash 5.3.9 never runs the substitution in `"${y#'$(f)'}"` and reads `"${y//'"'/Q}"` as closed. Under the blanket rule the first counts as a site and the second opens a double quote that never closes. No substitution in the 200 shell sources of this tree reads differently either way (DERIVED: the pass probe).
- **Evidence:** `tools/gate-lint/sh_hygiene.py#PATTERN_PARAM`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dGradedGrowth under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dGradedGrowth-4
- **Made-by:** lease-dGradedGrowth
- **Origin:** written
