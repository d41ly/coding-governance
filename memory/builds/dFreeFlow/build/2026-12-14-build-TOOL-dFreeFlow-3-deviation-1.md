# TOOL-dFreeFlow-3 deviation 1 — the roles render rewrites the role index, a path the files-touched list omits

**Serves:** deviation TOOL-dFreeFlow-3

- **Departs from:** `TOOL-dFreeFlow-3@rev-2` [Files touched]
- **Hand-off:** spec-to-code
- **Before:** §4 Files touched lists the spec-writer role source and its render `.claude/agents/gov-spec-writer.md`, and no other path the roles render writes.
- **After:** the pass also commits `.claude/roles.json`, whose `gov-spec-writer` row carries a new `role-sha` (f481a5bda682 to 727020cd4553); the role index is written by the same `render_agents.py --write` S6 names, and no other byte of it moves.
- **Cause:** builder discovery
- **Reason:** the role index holds each role's `role-sha`, a hash of its rendered role section, so the S6 edit moves it, and leaving it unrendered would leave the roles render out of sync with its source.
- **Evidence:** `bash tools/roles/adopt-roles.sh --scaffold` printed `render_agents: wrote .claude/roles.json` beside the agent render; `tools/roles/render_agents.py` names `INDEX_REL = ".claude/roles.json"`.
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFreeFlow under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFreeFlow-3
- **Made-by:** lease-dFreeFlow
