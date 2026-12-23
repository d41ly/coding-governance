# TOOL-dPinnedCorpus-2 — acceptance ledger

**Serves:** journal TOOL-dPinnedCorpus-2
**Caused-by:** TOOL-dPinnedCorpus-2

One builder pass, commit `efaddee754` over `cf0c56e57d`, and the main loop's runs at `f341d6561a`
after it.

**Evidences:** TOOL-dPinnedCorpus-2
- AC1 — `git grep -n '^CORPUS_REV = "57c61cf9a227bb4d1a4ada2b4a806e5490305c8b"'` printed one line, `git cat-file -t` printed `commit`, and the baseline-probe grep printed a line of the comment block, which names `h=10 R=12` and the 0.81 pin.
- AC2 — `grep -n '"--rev", CORPUS_REV'` printed one line inside `build_base_dir`, and `grep -c "Extraction is ~0.4 s"` printed `0`.
- AC3 — the main loop's `FOREIGN_PREFIX_PROBE=1 python tools/memory-recall/test_recall_floor.py` at `f341d6561a` printed `foreign-prefix-probe: stopped after 1 arm` and `PASS (1 assertions)`, exit 0, in 18 s, DERIVED from the wall clock on node d, 2026-12-23.
- AC4 — amended rev-2 — the literal count reads the comment line AC1 requires and the commit carries its deviation records and the build-index render; deviation 1 and deviation 2 record both, folded at rev-2.
- seen-red — `recall floor arms` — red `e0f261ed` — green `f341d6561a` — the base corpus extracted from the moving tree at e0f261ed: `test_recall_floor.py` read 22/26 and exited 1 (baseline, per-id, retirement and plumbing arms red); with the extraction pinned at CORPUS_REV it read 26/26 and exited 0 in 3m10s
