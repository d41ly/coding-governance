# TOOL-aFaithfulMirror-1 deviation 5 — a kit that finds no memory-tree is refused, where the spec had it read with the running kit's

**Serves:** deviation TOOL-aFaithfulMirror-1

- **Departs from:** `TOOL-aFaithfulMirror-1@rev-2` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** S1 and the Fallback of section 4: where the registry finds no memory-tree, the running kit's is read in silence, for a fixture's registry, for a playbook kit copied alone and for a live worktree whose memory-tree is gone from disk
- **After:** only a registry with no `tag_index.py` beside it, a fixture's, is read with the running kit's; a kit that finds no memory-tree is refused by name, and the collection that met it removes nothing
- **Cause:** external
- **Reason:** TOOL-aGoodNeighbour-1 mended the same defect on origin/main with a refusal in that place. One rule can stand after the merge, and the spec itself says its fallback can be the wrong answer for such a worktree
- **Evidence:** the merge of origin/main at f995d2c6 into local main; `tools/playbook/tag_index.py#resolve_memory_tree`; steps 5 and 6 of the `neighbour-kit` plant and every step of `neighbour-version` hold over the merged code
- **Risk:** stricter
- **Approver:** author, the session that reconciled the two mains under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aFaithfulMirror-1
- **Made-by:** owner
- **Origin:** written
