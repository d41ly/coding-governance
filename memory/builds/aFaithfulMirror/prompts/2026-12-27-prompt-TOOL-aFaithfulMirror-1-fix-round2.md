# Fix pass 2 — aFaithfulMirror: the known answer reaches every branch of the import walk

**Serves:** research TOOL-aFaithfulMirror-1
**Caused-by:** TOOL-aFaithfulMirror-1

## The prompt

> The KNOWN_KITS fixture is too shallow for step 5 to fail on most changes to the closure walk.

— the closing review, round 2, its one finding, medium, 2026-12-27

## The brief

### Goal

Close the finding of `memory/builds/aFaithfulMirror/reviews/2026-12-27-review-TOOL-aFaithfulMirror-1-diff-review-round2.md` in one
commit. Only the fixture's fixed bytes and the pinned versions and digest move.

### Items

1. `KNOWN_KITS` of `tools/playbook/gov_tag.py` grows until each branch of `import_walk.scan_static_names` and
   `import_walk.derive_module_closure` changes the answer: a module reached only through another helper; one reached only by
   `from known_x import y`; one reached only by a dotted `import known_y.sub`; a relative `from .known_z import w` whose
   `known_z.py` exists and stays out; one module reached only through each walked field (`body` of a function, `handlers`,
   `orelse`, `finalbody`, `cases`); and one imported name held by both kit directories with different bytes. A dynamic
   import of a module that exists and stays out is the last.
2. `KNOWN_ANSWER` is pinned again, with `INDEX_SCHEMA` left at 5: no rule changes.
3. A branch that still moves nothing is named in the comment above `INDEX_SCHEMA`. Where none is left, that file is not edited,
   since an edit of it makes every worktree on this code parse the repository again.

### Acceptance

- `python tools/playbook/gov_tag.py --fixture --plant neighbour-version` exits 0 with five steps held.
- Step 5 is RED under a break of each branch of item 1, staged one at a time in a scratch copy by one script, and the ledger
  names the breaks. The three breaks of fix pass 1 still read RED.
- The new pins equal a separate hashlib computation over the bytes that belong to each closure.

### Gates

The pass legs after the commit, run by the main loop. No suite runs without the owner's typed opt-in.

### Non-goals

- No change to `import_walk.py`, to a derivation, to the schema's number, or to steps 1 to 4. No new function, plant or leg.

### Limitations

- The Python floor of the kits must parse the fixture's `match` statement: read the floor first, and if it is below 3.10 leave
  `cases` out and name it as a branch the check does not see.
- The node's index is opened by no probe. Nothing is merged or pushed.
