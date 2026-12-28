# TOOL-aHonedEdge-7 — acceptance ledger

**Serves:** log TOOL-aHonedEdge-7
**Caused-by:** TOOL-aHonedEdge-7

One builder pass, committed as `1c96f7c712` and merged at `1947d16e13` on 2026-12-27, node a. "Builder" marks what the
pass observed with a probe over the fixture's bench; "main loop" marks what was observed at `1c96f7c712` before the
merge. No held suite was run: they wait for the owner's typed opt-in.

**Evidences:** TOOL-aHonedEdge-7
- AC1 — `prove.scan_difference` of the two listings — builder: None with the repair; with the old functions put back it names `planted` on stdout line 1.
- AC2 — the folders `rglob` finds in the new copy's `.git` — builder: none changed, `.git/refs/tags` and `.git/refs/heads` both there; with the old functions `planted`, `planted/deep` and `refs/tags` changed.
- AC3 — the writer's `left` — builder: `['.git/planted/deep/row']`, exit 0.
- AC4 — a command that makes `.git/bare` alone — builder: `left` is `[]` and the folder is gone; with `prove.remove_tree` answering False it raises `prove.Refused` naming `.git/bare`.
- AC5 — `selftest.check_runs` — main loop: eight assertions and nothing printed with the repair; with `prove.py` as it was at `c1b9344916`, the arm's assertions on the folders and on the listing, and no other.
- seen-red — `improve selftest` — red `1c96f7c712` — green `1c96f7c712` — the arm in `check_runs`, by the main loop: `scan_copy` and `run_command` of `c1b9344916` put back
