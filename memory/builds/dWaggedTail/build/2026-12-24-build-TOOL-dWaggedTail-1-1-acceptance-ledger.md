# TOOL-dWaggedTail-1 — acceptance ledger

**Serves:** log TOOL-dWaggedTail-1
**Made-by:** owner
**Caused-by:** TOOL-dWaggedTail-1
**Origin:** written

No merge bar, gate leg or self-test suite ran in this pass. Every observation below is the builder's, on
2026-12-24, node d, from base `a34be2b26182`. The spend fixture ran in a clone of this worktree under
`%TEMP%` holding the edited `tools/runtime/spend.py` by copy. `tools/unattended/unattended.test.sh` is OWED,
and so is the RED-first observation of section 7's `New arm:` line at the close.

**Evidences:** TOOL-dWaggedTail-1
- AC1 — `python tools/runtime/spend.py --fixture` — in the clone it printed `spend: PASS — 7 case(s) · 0 failed`
  and exited 0 in 1m33s, the case "AC3 under a cap of 5000 …" among its `ok` lines. The base was not run whole
  here; AC2 holds the base pattern's reading over the same row.
- AC2 — `bash row-check.sh` — over the run-state file `keep-row.py` left, whose row ends
  `· cause spend-cap · pick close-incomplete`, the `base` lines counted 0, 0 and 1 for both readers and the
  `tree` lines 1, 0 and 0. The scratch repository and the clone were removed afterwards.
- AC3 — ``git grep -nE 'cause spend-cap[$`]' -- . ':!memory/builds'`` — it printed nothing and exited 1. Before the
  edits it printed the seven lines the criterion names.
- AC4 — `git grep -cF 'cause spend-cap · pick <'` and `git grep -cF 'cause spend-cap · withheld policy'` — each
  named all four files, one line apiece, and `git grep -cF 'open <ids> · pick <e>'` named the verbs template and
  its copy.
- AC5 — `cmp tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md` — it exited 0 after
  `tools/unattended/adopt-unattended.sh` rendered the copy. `git diff --cached --stat 1142b3cb26 --
  tools/unattended/unattended.sh` printed nothing over the index this commit was made from.
