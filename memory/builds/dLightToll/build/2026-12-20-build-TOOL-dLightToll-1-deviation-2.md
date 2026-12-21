# TOOL-dLightToll-1 deviation 2 — the base archive of AC2 needs a git repository and the conf beside it

**Serves:** deviation TOOL-dLightToll-1

- **Departs from:** `TOOL-dLightToll-1@rev-1` [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** AC2 loads the checker of git archive 5de5f342 tools, unpacked under %TEMP%/dlt1b
- **After:** the same archive, with .memory-tree.conf and .governance of 5de5f342 unpacked beside it and git init run in the folder, so the base code loads; the comparison itself is the one AC2 states
- **Cause:** builder discovery
- **Reason:** id_grammar.py repo_root anchors on its own file and raises ConfError outside a git repository, so the archive alone answers nothing
- **Evidence:** tools/memory-tree/id_grammar.py#repo_root
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dLightToll under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dLightToll-1
- **Made-by:** owner
- **Origin:** written
