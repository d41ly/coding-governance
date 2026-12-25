# TOOL-aBusyIdler-1 deviation 2 — the ten rendered agent types follow the method's M2 edit

**Serves:** deviation TOOL-aBusyIdler-1

- **Departs from:** `TOOL-aBusyIdler-1@rev-2` [4. Design, Files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched names two templates, two renders, the kickoff manifest and one help page
- **After:** the pass also commits the ten files `.claude/agents/gov-*.md`, written by `render_agents.py --write` and by nothing else
- **Cause:** builder discovery
- **Reason:** two agent types carry the M2 slice of the build method and the others carry line ranges of it, so the three added lines stale all ten renders
- **Evidence:** `tools/roles/render_agents.py`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aBusyIdler under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aBusyIdler-1
- **Made-by:** owner
- **Origin:** written
