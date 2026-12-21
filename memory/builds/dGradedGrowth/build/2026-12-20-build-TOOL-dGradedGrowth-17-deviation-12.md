# TOOL-dGradedGrowth-17 deviation 12 — a `)` at the depth of its frame lowers no depth

**Serves:** deviation TOOL-dGradedGrowth-17

- **Departs from:** `TOOL-dGradedGrowth-17@rev-1` [§4 The state the walk carries]
- **Hand-off:** spec-to-code
- **Before:** the depth can be 0 or less in a `case` at the top level
- **After:** a top-level `)` with no open paren ends a `case` pattern and leaves the depth at 1, so the depth never falls below it; a `trap` outside any command is still None
- **Cause:** builder discovery
- **Reason:** Below 1, the parentheses of an array inside a `case` did not count as parentheses, so its bare `[` opened no subscript frame. Bash ran the call of a quoted key in `case a in a) a=([KEY]=1);; esac` and the walk hid it. No tracked source is refused for it (DERIVED: the pass probe).
- **Evidence:** `tools/gate-lint/sh_hygiene.py#derive_literal_map`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dGradedGrowth under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dGradedGrowth-17
- **Made-by:** lease-dGradedGrowth
- **Origin:** written
