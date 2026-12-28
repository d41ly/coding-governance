# Fix pass — aFaithfulMirror: the two rules of the unit get a check that can fail

**Serves:** research TOOL-aFaithfulMirror-1
**Caused-by:** TOOL-aFaithfulMirror-1

## The prompt

> No standing check reads the parse count, so none can fail when the constant goes.

> An edit to a derivation that forgets the bump lands green.

— the closing review, round 1, findings M1 and M2, both medium, 2026-12-27

## The brief

### Goal

Close both findings of `memory/builds/aFaithfulMirror/reviews/2026-12-27-review-TOOL-aFaithfulMirror-1-diff-review-round1.md`
in one commit, by checks in the `neighbour-version` plant. No product behaviour moves.

### Items

1. **M1, the parse count** — step 1 of `neighbour-version` calls `import_walk.scan_static_names.cache_clear()` before its four
   pairings and then requires `cache_info().misses` to equal the number of distinct module texts of the closures it hashed.
   That number is derived from the files, never typed, and is above zero.
2. **M2, the known answer** — a further step of the same plant pins the derivations by fixed inputs. In a scratch directory it
   writes, as fixed bytes, a playbook kit directory (a stub `tag_index.py`, one extractor module and a registry) and beside it
   a memory-tree directory `resolve_kit_dir` finds from it (a stub `tree_lib.py` and one helper the extractor imports). It
   computes the map of `derive_extractor_versions` over that registry, `derive_conf_key` over fixed literals, and
   `derive_versions_digest` over the two. It compares them with typed values held in one constant beside the schema number they
   belong to, and with `INDEX_SCHEMA` itself. The failure line says: move `INDEX_SCHEMA` and pin the new values.
3. The comment above `INDEX_SCHEMA` names that check in place of "No check holds this", and says what the check cannot see.
   Any other text of the two kits that says the rule is unchecked follows it.

### Acceptance

- `python tools/playbook/gov_tag.py --fixture --plant neighbour-version` exits 0 with every step held, twice in a row.
- Step 1 is RED with `mod` passed in place of `"<module>"` in `derive_module_closure`.
- The new step is RED three times: with the sort of `derive_closure_version` reversed, with `derive_extractor_versions` reading
  the running kit's memory-tree in place of the registry's, and with `INDEX_SCHEMA` moved while the values stay.
- Each break is staged in a scratch copy, never in this tree.

### Gates

The pass legs after the commit, run by the main loop. No suite runs without the owner's typed opt-in.

### Non-goals

- Those of the build's brief stand. No change to a derivation, to `INDEX_SCHEMA`'s number or to any other plant.
- No new plant and no new leg: the plant's row in `SELFTEST_ROWS` already runs both.

### Limitations

- The pinned values must not depend on the machine: bytes written as bytes, no path and no line ending of the platform in them.
- The spec's section 4 says that no check can hold the rule. That sentence is wrong. A departure is a deviation record, and the
  spec's revision is folded after the pass.
- The node's live index is not opened for writing by any probe. Nothing is merged or pushed.
