# TOOL-dGradedGrowth-17 deviation 15 — a ` #` in arithmetic refuses the source, and its row expects a site

**Serves:** deviation TOOL-dGradedGrowth-17

- **Departs from:** `TOOL-dGradedGrowth-17@rev-1` [§4 The rows]
- **Hand-off:** spec-to-code
- **Before:** the row `after a # in $((…))` expects a near miss
- **After:** a `#` behind a blank in `((…))` or `$((…))` refuses the source, and the row expects a site
- **Cause:** builder discovery
- **Reason:** Bash ran a call that a comment in such a substitution hid from the walk: it took the first two closing parentheses for the end, and bash did not. Bash 5.3 rejects the source of the row itself as a bad substitution, so the near miss served no working source. No tracked source is refused for it (DERIVED: the pass probe).
- **Evidence:** `tools/gate-lint/sh_hygiene.py#derive_literal_map`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dGradedGrowth under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dGradedGrowth-17
- **Made-by:** lease-dGradedGrowth
- **Origin:** written
