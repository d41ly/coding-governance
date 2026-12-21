# TOOL-dGradedGrowth-17 deviation 13 — the text of an extended glob or of a regex group is refused where code would read it otherwise

**Serves:** deviation TOOL-dGradedGrowth-17

- **Departs from:** `TOOL-dGradedGrowth-17@rev-1` [§4 The state the walk carries]
- **Hand-off:** spec-to-code
- **Before:** four facts per frame, `[[` read at the own depth of the frame only, and no refusal for a pattern group
- **After:** a frame also holds the depth of an open pattern group, `@(…)` or a group after `=~`; a newline, `;`, `&`, `<<` or `<<-` in one refuses, as does a `#` behind a bar and a dollar-quoted text in one; the `test` fact holds the depth of its `[[`
- **Cause:** builder discovery
- **Reason:** A `#` is no comment in a pattern and a newline there starts no heredoc body, so the walk lost its place and bash ran a call it hid, in eleven of the probed shapes. Inside a quoted `$(…)` bash also runs what a dollar-quoted text in a group holds. The extended globs are among the fragments AC5 generates from. No tracked source is refused for it (DERIVED: the pass probe).
- **Evidence:** `tools/gate-lint/sh_hygiene.py#derive_literal_map`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dGradedGrowth under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dGradedGrowth-17
- **Made-by:** lease-dGradedGrowth
- **Origin:** written
