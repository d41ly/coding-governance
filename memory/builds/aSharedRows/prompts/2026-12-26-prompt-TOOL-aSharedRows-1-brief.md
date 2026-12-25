# Brief — aSharedRows: the tag index stores each extractor's rows once

**Serves:** research TOOL-aSharedRows-1
**Caused-by:** KICK-dKeptSession-87

## The prompt

> Fix it in the repo

> Why cant extractor use ONE copy of the rows? Does the content change somehow?

> Go

— the owner, 2026-12-26, in the session that measured what fills the drive.

## The brief

### Goal

The tag index stores the rows an extractor yields for a blob once, keyed by their content. Each extractor version keeps
only a record of which rows it is served, so versions with the same answers share one copy.

### Items

1. **TOOL-aSharedRows-1** — the row tables keyed by content, the per-version record that points at them, and the
   collection of dead versions inside the build that adds a new one.

### Acceptance

- Two worktrees with different extractor bytes and equal answers: the second build adds no row to the row tables.
- Two worktrees whose extractors differ for some blobs: each is served exactly what a cold build of its own gives, and
  only those blobs gain rows.
- A build that adds a version collects the versions no live worktree derives, and never fails because a worktree cannot
  be read: it then collects nothing and says so.
- `--gc` still answers as its help page says.
- On a private copy of the node's real repository, the added size of a second version is a small fraction of the first's,
  and a whole-view read is not materially slower than today's.
- Every resolver answer (`show`, `where`, `refs`, `check`) and `record_find.py` answer is unchanged.

### Gates

`tags (the resolver's checks)`, `tags bundle selftest`, `tags positional selftest`, `policy fixtures`, `loop checklist
tags`, and what `python tools/check-spec-tokens.py --list` names for the files touched.

### Non-goals

- No narrower import closure and no change to how a version is derived.
- No size cap and no eviction of a version a live worktree derives.
- No VACUUM and no migration of the old file's rows: the new layout is a new `INDEX_SCHEMA`, so a new file.
- No deletion of the old schema's file. Worktrees on older code still use it, and the owner removes it by hand.

### Limitations

- Older worktrees share the node and keep writing the old schema's file until they take this change.
- memory-recall keeps its own `fts_*` tables and memory-tree its `leg_row` table on the same file.
- `path_row` holds names that an extractor's own function gives a path, so two versions can name one path differently
  while their blob rows are equal.
- Collection reads every live worktree's modules, which took 22 s over 32 worktrees on node `a` (PINNED, 2026-12-26). It runs only when a build
  adds a version, and never while the write lock is held.
- The live index is written by other sessions all day. No code of this build opens it for writing until the build lands.

### Reuse

- `tools/playbook/tag_index.py`: `_write_parsed`, `_write_path_rows`, `build_index`, `build_overlay`, `load_view`,
  `VIEW_JOIN`, `POINT_JOIN`, `read_live_versions`, `remove_dead_versions`, `remove_released_rows`.
- `tools/memory-tree/record_find.py`, which joins the row tables itself, and the plants of `tools/playbook/gov_tag.py`
  that write them.
- Records: PLAY-dOrderedCharter-51 (rows kept apart per version, and its fork F2), TOOL-aPrunedIndex-1, -2, -3, -4,
  KICK-dKeptSession-87. Recall terms used: tag index gc blob_row path_row extractor version worktree collect vacuum size
  live versions.

## Drawn from the session

> Store each file's rows once, identified by their content. Each version keeps only a small record of which rows it uses. If an extractor change really does alter the output, only the affected files get new rows. Worktrees still never see each other's differences. Clear out the small records of unused versions when a new version is added.
— agent, the proposal the owner answered

## Owner confirmation

Asked: Build the single shared copy instead of the limit?
Answer: "Go"
