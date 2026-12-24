# Reuse scout — dOwnedPocket

**Serves:** research TOOL-dOwnedPocket-1
**Caused-by:** TOOL-dOwnedPocket-1

The scout's return, copied from its hand-back unchanged in substance; the main loop reflowed its JSON fields into this record's sections.

outcome: seam

## Matches

- `tools/memory-tree/record_kinds.py:1204` (`check_pockets`) — the arm itself, which reds every non-`GIT_OWN` common-dir entry no working-tree row matches — extend this: gather the `<git-common-dir>/` home segments the way lines 1213-1214 already do, but from every ref's rows, then sort a no-row entry into foreign (some other ref declares it) or this branch's own (its code writes it); keep the `pocket <entry>` red only for the second case. Its docstring is where the does-not-check text goes.
- (a) `tools/memory-tree/record_kinds.py:372` (`read_record_kinds`) — another ref's registry rows — it reads only the working tree with tomllib; split out its parse-and-validate body (lines 379-385) so it runs on bytes, and feed it `record_kinds.py:288` `run_git(root, 'show', f'{ref}:{kit_rel}/{REGISTRY}')`, the `git show <rev>:<path>` pattern of `tools/memory-tree/design_lib.py:342` (`read_retired_ids`, with `cat-file -e <rev>^{commit}` at :339). Listing refs: `tools/branch-reconcile/branch_reconcile.py:407` `read_worktrees` and `:432` `read_refs` show the spelling, in another kit, so the pattern is copied, never imported. Prior art for a registry at a base ref: `tools/drift-audit/drift_report.py:743` `read_population_at_base`.
- (b) `tools/memory-tree/coverage_join.py:136` (`resolve_compare_base`) with `:81` (`resolve_remote`) — the default branch this branch is graded against — the memory-tree kit's own inline copy of `tools/lib/compare_base.py:16`; import it as `coverage_join.resolve_compare_base(root)`, as `tools/memory-tree/annotations.py:611` and `tools/memory-tree/legacy_ledger.py:34` do, adding no new inline block.
- (c) none fits as an entry-to-writer attributor — the nearest seams are `tools/memory-tree/record_kinds.py:1178` `check_writer_programs` (row to code, not entry to code) and the one `git grep -l` name-to-files pattern at `tools/memory-tree/annotations.py:358-366` `read_scan` and `tools/branch-reconcile/branch_reconcile.py:779`; the common dir is `record_kinds.py:319` `common_git_dir` (canonical `tools/lib/common_dir.py`).
- (d) `tools/memory-tree/record_kinds.py:2160` (`PLANTS`), `:2323` (the `pocket-registered` row), `:2455-2456` (the `pocket-stray`/`pocket-registered` mkdir), `:2582` and `:2636` (their expectations) — the arm's fixture plants — add the two-branch plant beside them in `build_fixture` (:2242) and the expectation tables.

**Index:** b96f47dc

seam: tools/memory-tree/record_kinds.py

evidence:

### Rows (`<member id> · <evidence of search> · <verdict> · <one-line reason>`)

1. (a) another ref's registry rows · grep of `show`/`cat-file`/`for-each-ref`/`worktree list` across tools; read `record_kinds.py:288-436`, `design_lib.py:335-350`, `branch_reconcile.py:395-470` and `615-635`, `drift_report.py:743` · seam · nothing reads `record-kinds.toml` at a ref today, so `read_record_kinds` plus the `run_git show` pattern is extended.
2. (b) the default branch a branch is graded against · grep for `# >>> compare_base_py` and `# >>> resolve_remote` found four carriers, `coverage_join.py:135` among them · seam · the kit already carries `resolve_compare_base` and `annotations.py:611` imports it.
3. (c) attributing a common-dir name to the code that writes it · grep for `git grep` and for writer attribution; read `check_writer_programs` and `annotations.py:358-370` · none-fits · no code maps a common-dir entry name to its writer; the attribution rule is new design for the spec pass.
4. (d) the arm's fixture plants · grep of `pocket-stray|pocket-registered` · seam · `record_kinds.py:2160`, `2323`, `2455`, `2582`, `2636`.

Protocol gap the scout reported: `house_index.py` was started but had written no output when it returned, so its sections were not read whole before the search; the `**Index:**` sha8 is HEAD (`git rev-parse --short=8 HEAD`), the value `house_index.py:426` stamps.
