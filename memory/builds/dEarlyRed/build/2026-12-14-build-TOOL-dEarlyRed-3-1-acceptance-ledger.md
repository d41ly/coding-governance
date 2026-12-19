# TOOL-dEarlyRed-3 — acceptance ledger

**Serves:** log TOOL-dEarlyRed-3
**Made-by:** lease-dEarlyRed
**Caused-by:** TOOL-dEarlyRed-3

No merge bar, self-test suite or gate leg ran in this pass. Every observation below is a pass-time probe on
2026-12-14 in the pass's worktree, cut from `feb399f483e8ab9d04274aa356839916d50aefe6`, the commit the sweep
record names. The rewritten arm's `New arm:` line of §7 is owed its RED-first observation at the close: the
pass probed it by sourcing the arm's old and new lines over a scratch repository under `%TEMP%/u3fx` holding
three tracked fragments and three wired entries, where the old literal printed `FAIL ... wanted 2` and the
derived arm passed, and over this tree, where both passed; the scratch repository was removed after.

**Evidences:** TOOL-dEarlyRed-3
- AC1 — `git ls-files '*.test.sh' '*selftest.py'` — P run over that population at the sweep commit printed 222 hits in 29 files by Python's `re` and by `git grep -nE` alike, the count the sweep record states; its members table holds the 1 hit placed as a member and its per-suite table the 221 non-members, summing to 222. DERIVED
- AC2 — `python tools/memory-tree/gen_build_index.py --asks --build dEarlyRed --all` — exited 0 and printed the header of an empty table: no member row of the record disposes `ask`, and of the 37 hits in sibling-owned suites none is a member, so no sibling-owned member is edited or left without an ask. DERIVED
- AC3 — `git grep -n 'tomllib\|json.load\|ls-files' --` — over the two suites the record marks fixed it printed line 485 of `tools/process-monitor/adopt-process-monitor.test.sh`, the rewritten arm, and line 1733 of `tools/roles/adopt-roles.test.sh`, arm 31's `tomllib` read; `git diff 0ce348c9 --` over the first shows the literal `2` gone and `_want` read from `git ls-files` and held above zero.
- AC4 — `python tools/memory-tree/gotchas.py --for-paths` — over `tools/process-monitor/adopt-process-monitor.test.sh` and over `tools/roles/adopt-roles.test.sh` each checklist named `a-suite-types-a-count-the-tree-grows` at the `path` tier, after `gotchas.py --write` rendered it into the index.
