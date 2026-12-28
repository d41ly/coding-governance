# Fold — aFaithfulMirror: deviation record 5 into the spec, over the merge of origin/main

**Serves:** research TOOL-aFaithfulMirror-1
**Caused-by:** TOOL-aFaithfulMirror-1

## The prompt

> Reconcile origin and local main

— the owner, 2026-12-28; the merge joins this unit's fix with TOOL-aGoodNeighbour-1's, and the bar refuses while record 5 stays unfolded

## The brief

### Goal

FOLD: bring the spec to what the merge 7cbcdca2ab holds, in one rev bump to rev-3, with one section 9 line that names
`2026-12-28-build-TOOL-aFaithfulMirror-1-deviation-5` by file stem.

### Items

1. **S1** — memory-tree is found by `resolve_memory_tree(resolve_registry_kit(registry_dir))`. Its second sentence, the silent
   fallback, no longer holds.
2. **Section 4, Fallback** — a registry with no `tag_index.py` beside it, a fixture's, is still read with the running kit's
   memory-tree. A playbook kit copied alone and a live worktree whose memory-tree is gone from disk are refused by name, and the
   collection that met one removes nothing. The paragraph on the third row's known limit goes or says this.
3. Every other sentence of the spec that states the old fallback, wherever it stands, says the same.

### Acceptance

- Section 4 says what the record's `After` says, and no criterion's label or number moves.
- The status verb does not move. The four spec-writer gates exit 0 over the spec.

### Gates

The spec writer's own four.

### Non-goals

- No product file, no other record, and no scope beyond this one record.

### Limitations

- No command that opens the node's index is run by the spec writer. Nothing is committed, merged or pushed: the main loop commits.
