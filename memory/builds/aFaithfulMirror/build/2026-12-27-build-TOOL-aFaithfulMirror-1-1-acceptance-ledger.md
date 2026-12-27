# TOOL-aFaithfulMirror-1 — acceptance ledger

**Serves:** journal TOOL-aFaithfulMirror-1
**Made-by:** owner
**Caused-by:** TOOL-aSharedRows-1

No merge bar, no self-test suite and no gate leg ran in this pass. The plants were run one by one through
`gov_tag.py --fixture`. The staged breaks, AC6 and the clone half of AC7 ran in clones of this branch under the scratch
directory on node a, with the change copied in. No command of this pass wrote to an index of the node by hand.

**Evidences:** TOOL-aFaithfulMirror-1
- AC1 — `the four pairings of the two kits give 6920d26e4731; held` — `neighbour-version` prints one version. Red on the old code, and red with S2 alone taken out: two versions, step 1 alone FAILED, exit 1.
- AC2 — `a-wt reads z-wt right, z-wt reads a-wt right; their own differ at tag_index:extract_citations, tag_index:extract_doc` — both children parsed blobs. Red on the old code, and red with S1 alone taken out: `WRONG` both ways, exit 1.
- AC3 — `each worktree read as it reads itself` — step 3 prints `0 of 12 ledger rows of z-wt gone, 0 of 8 left at the versions a-wt left, 1 collection line; z-wt's next build parsed 0`, and the plant exits 0. Red on the old code, and red with S1 alone taken out: `8 of 12` gone and 2 blobs parsed, exit 1.
- AC4 — `invalid syntax (tree_lib.py, line 1677)` — step 4's refusal names the module. Red with the error's `filename` left alone: it names `<module>`, step 4 alone FAILED, exit 1.
- AC5 — `LookupError` — each of the eight plants of the criterion exits 0. Red with the `LookupError` let out of `derive_extractor_versions`: `extractor-edit` ends in its traceback, exit 1.
- AC6 — `equal answers stored once, and each served its own` — `shared-rows` exits 0 in the clone holding `import_walk.py` of 7a43f147 and in the one holding `tools/playbook/` of it.
- AC7 — `wrong  0 of 30` — over the node, `cross.py` graded 24 worktrees and printed it for this one, the only one with this unit's bytes; the 23 on older code read as wrong, which is why schema 5 has a file of its own (PINNED, 2026-12-27). In the clone it printed it for all three worktrees from each of the three, `c4-z` holding one comment line more in `tree_lib.py`. OWED to the main loop: the first half again, once other worktrees have taken the code.
- AC8 — `read_live_versions` — in alternation, 58.2 s and 40.4 s under the base's two kits, 36.7 s and 29.2 s under this unit's, the faster 29.2 s against a bound of 58.2 s (PINNED, 2026-12-27). Red with S3 taken out: 109.6 s, beside 24.8 s for this unit straight after (PINNED, 2026-12-27). One listed worktree was left out of every run, as deviation 1 says.
- AC9 — `index-s5.db` — the printed path ends in it; the first grep prints 1, the second nothing, and the third 1 for each page.

## The fix pass after the closing review's round 1

`neighbour-version` exits 0 with its five steps held, twice in a row in this tree and once before and once after the
staged breaks in a scratch clone. Each break was staged alone in that clone, and each run exited 1:

- `mod` in place of `"<module>"` in `derive_module_closure`: step 1 alone FAILED, with twice as many parses as distinct texts.
- the sort of `derive_closure_version` reversed: step 5 alone FAILED, with other versions and another digest.
- `derive_extractor_versions` reading the running kit's memory-tree: steps 2 to 5 FAILED, step 5 with other versions.
- `INDEX_SCHEMA` moved while the values stay: step 5 alone FAILED, with equal values under another number.

The pinned values were also worked out apart from the kits, by `hashlib` over the same bytes, and are equal. Deviations 2
and 3 say how the plant departs from the spec's table.
