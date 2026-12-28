# TOOL-aHonedEdge-1 deviation 2 — a fifth inline block resolves the prefix token

**Serves:** deviation TOOL-aHonedEdge-1

- **Departs from:** `TOOL-aHonedEdge-1@rev-1` [§10]
- **Hand-off:** spec-to-code
- **Before:** four canonical blocks are carried inline: run_bounded_py, run_tree_kill_py, remove_tree_py and hold_predicate
- **After:** a fifth, resolve_prefix_token, is carried beside them and turns {prefix} in a leg into the tool root
- **Cause:** builder discovery
- **Reason:** §4 has {prefix} in a leg stand for the tool root, and the repository has one canonical answer for that, a root install included
- **Evidence:** tools/improve/prove.py#resolve_prefix_token
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aHonedEdge under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aHonedEdge-1
- **Made-by:** lease-aHonedEdge
- **Origin:** written
