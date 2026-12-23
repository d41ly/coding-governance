# TOOL-dPinnedCorpus-1 — acceptance ledger

**Serves:** journal TOOL-dPinnedCorpus-1
**Caused-by:** TOOL-dPinnedCorpus-1

One builder pass, commit `bd3a356915` over base `e0f261ed`. No merge bar, no self-test suite and no gate
leg ran in it; each line below is a direct CLI call or a `python -c` probe of the changed code.

**Evidences:** TOOL-dPinnedCorpus-1
- AC1 — `cmp` found `spine.jsonl`, `records.jsonl`, `chunks.jsonl`, `anchors.json` and `orphan-ids.txt` identical between the batched head run of `extract.py . <dir> --rev <sha>` (17 s) and the BASE blob's per-file run from a detached worktree (about 418 s); the two stdouts differ on the `aliases` line's source path alone, and the worktree was removed; both durations DERIVED from the wall clock on node d, 2026-12-23.
- AC2 — the batched run under `GIT_TRACE` held one line ending `built-in: git cat-file --batch` and one `built-in: git show` line, for the absent `aliases.json`.
- AC3 — over a fresh scratch repository holding `x\r\ny\rz\n` in `a.md`, `extract.read(repo, "a.md", "HEAD", BatchReader(repo))` returned `"x\ny\nz\n"`, equal to `extract.git(repo, "show", "HEAD:a.md")`, and `nope.md` returned `""`.
- AC4 — the `import query` one-liner printed `False`.
- AC5 — with `sys.modules["history_store"] = None`, `extract.main()` returned 1, wrote one stderr line naming `history_store` and the memory-tree kit, and left no `records.jsonl`.
- AC6 — `grep -c "EIGHT constructs wide"` printed 1, `grep -c "SEVEN constructs wide"` printed 0, and item (8) names `BatchReader`.
