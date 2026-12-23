# TOOL-dPinnedCorpus-4 — acceptance ledger

**Serves:** journal TOOL-dPinnedCorpus-4
**Caused-by:** TOOL-dPinnedCorpus-4

One builder pass, commit `62d0a6f7d7` over `ef070509fa`. No merge bar, no self-test suite and no gate
leg ran in it; each line below is a direct CLI call or a `python -c` probe of the changed code. The unit
adds no suite arm, so no seen-red line is owed.

**Evidences:** TOOL-dPinnedCorpus-4
- AC1 — `grep -cE '(dozen|[0-9]+) arms' tools/memory-recall/test_recall_floor.py` printed `2` at the head, 3 before the edit, and the `build_base_dir` docstring probe printed `[] True`.
- AC2 — the syntax-tree probe with `62d0a6f7d7` as its argument printed `True`: only the `build_base_dir` docstring moved.
- AC3 — the blob probe printed `86 86 86` for `84acebdc` and `81 80 81` for `bd6fe04f88`, the latter dated 2026-11-23 under TOOL-dTotalRecall-21.
- AC4 — the probe over `memory/builds/dPinnedCorpus/README.md` printed `[] 1` at the head.
- AC5 — the path probe with `62d0a6f7d7` printed nothing: the commit moves `tools/memory-recall/test_recall_floor.py` and paths under `memory/builds/dPinnedCorpus/` alone.
