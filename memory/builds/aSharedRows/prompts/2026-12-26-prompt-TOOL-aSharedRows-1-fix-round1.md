# Fix pass — aSharedRows: the closing review's round 1

**Serves:** research TOOL-aSharedRows-1
**Caused-by:** TOOL-aSharedRows-1

## The brief

### Goal
Repair the four items of the closing review's round 1 in one pass. The review is
`memory/builds/aSharedRows/reviews/2026-12-26-review-TOOL-aSharedRows-1-diff-review-round1.md`, and each item's own Fix and
Left-shift text there is the instruction.

### Items
1. Item 1 (findings 6 and 1): `read_namespaces` in `tools/playbook/tag_index.py` raises `TagError` when `namespace` is
   not a list or a row is not a table, tested before the `or []` fallback. `dead-on-build` gains the mis-shaped registries.
2. Item 2 (finding 4): `shared-rows` gains a step whose two versions give one tag, kind and line a different text and end
   line, read through `read_text_of` and through `VIEW_JOIN` with `TEXT_JOIN`, the full row list compared.
3. Item 3 (finding 5): steps 5 and 7 of `dead-on-build` observe the conf keys: a dead conf's rows leave, and a build whose
   conf changed after its context was read keeps its own.
4. Item 4 (findings 2, 3 and 7): in `help/tags.md` the sentences on automatic collection move after the outside-kit
   passage, whose last clause names the build that collects too.

### Acceptance
- Both plants exit 0, and every plant AC6 names still exits 0.
- Each new or extended step is seen red in a scratch copy: with the parser's check removed, with `l.version=w.version`
  out of `BLOB_JOIN`, then out of `TEXT_JOIN`, with `| {ctx["conf"]}` removed, and with the `confs - keys` loop removed.
- An empty registry, one with no `namespace` key, reads as it did.

### Gates
`lexicon naming predicates`, by the builder. The pass legs run after its commit.

### Non-goals
No change to the layout, the joins, the collection's rules or any figure of the spec, and nothing the review did not name.

### Limitations
The live `index-s3.db` is never opened for writing. No slow suite, no merge and no push.

### Reuse
The plants' own helpers `read_served`, `run_build` and `write_edition` in `tools/playbook/gov_tag.py`.
