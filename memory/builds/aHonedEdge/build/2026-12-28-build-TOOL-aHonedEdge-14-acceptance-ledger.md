# TOOL-aHonedEdge-14 — acceptance ledger

**Serves:** log TOOL-aHonedEdge-14
**Caused-by:** TOOL-aHonedEdge-14

One builder pass, committed as `60e72ad3bb` and merged at `98d06d3bad` on 2026-12-28, node a. "Builder" marks what the
pass observed by direct calls; "main loop" marks what was observed over the pass's tree before the merge. No held suite
was run: they wait for the owner's typed opt-in.

**Evidences:** TOOL-aHonedEdge-14
- AC1 — `scan_constant` over the table of moved values — builder: each row returns lines, and the code of `8c39628888` answers None. Main loop, over 47 edits in words of its own: none is missed, and the old code misses 29, PINNED on 2026-12-28.
- AC2 — `scan_constant` over the cases that give None and the standing ones, `len(unique) != len(rows)` made compact among them — builder and main loop: the wanted answers.
- AC3 — `scan_constant` over the six `.patch` files — builder: 21 of 42 refused and 9 of the 24 kept, PINNED on 2026-12-28, and none that the old code refuses passes. It read the pairs that the spec's own probe had extracted. Main loop, over another population, the 1169 changes of a tool script in the last 500 commits: 933 refused against 840, PINNED on 2026-12-28, and none that the old code refuses passes.
- AC4 — `run_plant` over the six plants of §4 — builder and main loop: the wanted verdict and reason. With the old module as `prove` the four named ones read `proven-smaller`.
- AC5 — `run_plant` over `a definition nothing names that runs` under `broken='scan_unnamed'` — builder and main loop: proven. The direct cases of `scan_unnamed` give their names.
- AC6 — `git grep` for the old rule's names over `prove.py`, the README and the help page — builder: nothing printed, and `git diff --numstat` gives 93 lines in and 121 out, PINNED on 2026-12-28.
- AC7 — `run_plant` over `a leg that only imports` — builder and main loop: the arm of M4 holds, and with the clause taken out three legs stand in `passed_over`.
- AC8 — `run_drop` in the states of §4 — builder and main loop, inside `check_drops`: refused, nothing written, no `--worktree`, and the printed command loses no edit.
- AC9 — `run_drop` over a landed batch that git cannot show — builder and main loop: refused with git's words; the old function records the batch as dropped.
- AC10 — `run_plant` over every other plant of `PLANTS` — builder and main loop: verdict and words as they were, and `smaller` takes 13 runs on a fresh bench.
- AC11 — the head of `tools/improve/prove.py`, `tools/improve/README.md` and `help/improve.md` — builder and main loop: each calls the check a filter in front of the graded runs. Builder: the `git grep` prints nothing. Main loop: all three were read against the code.
- seen-red — `improve selftest` — red `98d06d3bad` — green `98d06d3bad` — by the main loop, `improve.py` of `8c39628888` under the built self-test: 9 of the 20 assertions of `check_drops` fail, and four plants of `prove.py` read proven; with the built modules none fails

## How the review ended

Three rounds of the closing review confirmed 17, 3 and 11 items, PINNED on 2026-12-28. This unit answers the third round, and
no fourth round was opened. The review ended by the decision in this unit's brief, not by a clean round. What stands in
place of a fourth round is the check of the main loop above: the edits of all three rounds, and others, old code against new.
