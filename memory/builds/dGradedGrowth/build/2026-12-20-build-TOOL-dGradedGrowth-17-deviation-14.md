# TOOL-dGradedGrowth-17 deviation 14 — a subscript and an offset hand their reading down to what they hold

**Serves:** deviation TOOL-dGradedGrowth-17

- **Departs from:** `TOOL-dGradedGrowth-17@rev-1` [§4 The subscript]
- **Hand-off:** spec-to-code
- **Before:** a single-quoted text that holds a `$(` is refused in an unquoted `${…}` unless QUOTED_PARAM matches before the quote, and in a subscript
- **After:** the refusal also covers such a text at any depth inside a subscript or an offset, and a `$(` behind a backslash there; a `<(…)` or a `>(…)` in a `${…}` and a `}` in an open subscript of one refuse too
- **Cause:** builder discovery
- **Reason:** Bash ran the call in a quoted default inside a subscript or an offset, in an escaped key of an array, which it expands twice, in a key a command prints, behind a comment in a `<(…)` in a default, and behind a `}` in the subscript of a `${…}`. The walk as specified hid each. No tracked source is refused for it (DERIVED: the pass probe).
- **Evidence:** `tools/gate-lint/sh_hygiene.py#derive_literal_map`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dGradedGrowth under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dGradedGrowth-17
- **Made-by:** lease-dGradedGrowth
- **Origin:** written
