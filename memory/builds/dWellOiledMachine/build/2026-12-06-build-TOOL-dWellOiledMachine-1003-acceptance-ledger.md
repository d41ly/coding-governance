# TOOL-dWellOiledMachine-1003 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-1003

No merge bar and no self-test suite ran in this pass, and no command carrying a `--selftest` flag. The rest was
observed on 2026-12-19 over base `a0a974749` with this pass's change applied, on node a. Each staged break was made
in process or in the working tree, observed, and undone from a copy.

**Evidences:** TOOL-dWellOiledMachine-1003
**Caused-by:** TOOL-dWellOiledMachine-1003
- AC1 — the plant `disposition` printed `held`, exit 0: the verb printed the second record's word `ratified` and its
  path, not the first's nor the later record's of another item, and the first-parent log over that path named the
  second commit. With the reader answering the first record for the tag, it printed `MISSED`, the older path named.
- AC2 — in the same run the item no record names printed `unrecorded`, exit 1, and the two disagreeing confs printed
  `refused · records root:`, exit 2, the build's folder byte-identical. A reader that writes a file, and one that
  swallows the refusal, each printed `MISSED`.
- AC3 — the fixture printed `ratify: PASS — 0 failed`, exit 0, with no `owed` line; the four checks that printed
  `owed` at the base print `ok`. With the reader put back on the `loop_lib.py` verb, those four printed `FAIL`, exit 1.
- AC4 — the `grep -cE` count is 0 for each of the two files.
- AC5 — `Not yet live` counts 0, and the verb's name is found on a line of each document.

The plant `no-own-conf-read`, which grades this module's own file, also printed `held`.

**Owed to the close (M6):** the legs of the spec's section 7, and the RED-first observation of both new arms as their
legs run them: the `disposition` plant, and the no-`owed` condition inside the runtime selftest's `test_ratify`.

## Deviation — the budget row of the leg the new plant joins is not in Files touched

The spec's Files touched omits `tools/run-gates/selftest-budgets.txt`. Its row `loop budget fixtures` carries a
`plants=43` token, which `run-selftests.sh` compares with the length of `PLANTS` in `tools/loop/budget.py`. The plant
this unit adds makes that 44, so the check reds until the row moves. The path is outside the dispatch, and the brief
forbids a second dispatch in the pass, so the row is left for the main loop: `plants=44`, and the re-read 229.0 s plus
this plant's 3.4 s read alone by direct CLI, 232.4 s; x1.5 is 349 s (DERIVED), under the row's 498 s, which stands.
The 3.4 s is PINNED 2026-12-19 on node a.
