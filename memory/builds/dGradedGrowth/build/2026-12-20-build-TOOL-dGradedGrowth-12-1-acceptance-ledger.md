# TOOL-dGradedGrowth-12 — acceptance ledger

**Serves:** log TOOL-dGradedGrowth-12
**Made-by:** lease-dGradedGrowth
**Caused-by:** TOOL-dGradedGrowth-12

No merge bar, self-test suite, slice of one or gate leg ran in this pass. Every observation was made on 2026-12-20,
the reds in a scratch clone of this unit's first commit, `8c7ef926a6`. The leg `tags positional selftest` has not run over
the new rows here, and the bar at the close runs it.

**Evidences:** TOOL-dGradedGrowth-12
- AC1 — `python tools/playbook/gov_tag.py --fixture --plant positional-forked-return` — exited 0 and printed one `positional — grandfathered:` line, naming the planted record at line 2; with `read_grandfathered` reading in text mode it exited 1 with the citation `unlisted`.
- AC2 — `python tools/playbook/gov_tag.py --fixture --plant positional-grep-fails` — exited 2 and printed `the section reader refused: git grep failed:` and `tags: refused · git grep failed:`; with the raise in `read_git_grep` removed it exited 0, and with `read_positional` alone swallowing it the first text was gone and the second stayed.
- AC3 — `grep -cE '^positional-(forked-return|grep-fails)[|]' tools/playbook/positional.py` — printed 3, and a probe comparing each row's exit and text with its plant's run read all three ok.
- AC4 — `grep -E '^- seen-red — .tags positional selftest.'` — found seven lines in this unit's seen-red record, two naming `positional-line-break`, two naming `positional-grep-fails` and one each naming the other three plants; the rows that failed under each break are the rows the spec's table names.
- AC5 — `python tools/memory-tree/seen_red.py --build dGradedGrowth` — over the index holding the record it exited 1 and not 2, naming no refused line; its two NO RECORD lines name the roles and shell-hygiene legs, which other units own, and its own reader counted seven lines of this record on the leg `tags positional selftest`.
- AC6 — `git diff T~1 -- tools/playbook` — moved `PLANTS`, `run_positional_plant` and `SELFTEST_ROWS` and nothing else, fifteen lines added and 1 removed in two files; the pass's second commit stages no path under `tools/`, and `%TEMP%/gg12` is gone.
