**Serves:** log TOOL-dPardonedBriefs-1
**Caused-by:** TOOL-dPardonedBriefs-1

# Acceptance ledger — TOOL-dPardonedBriefs-1, the two brief-recorded violations each waived through its own widen record

Node `d`, 2026-12-03. The unit's one build pass ran on the worktree over `830cbbd00`. It made the two
`ratchet.py widen` calls of the spec's Design section, one key per call and in the order given, and each
exited 0. No leg, no suite, no bar and no `--selftest` ran in the pass. The role hook refused the
`brief-recorded` leg's command, and AC1 and AC2 run legs, so both are OWED to the main loop.
The red-first state AC1 asks for is the committed tree at `830cbbd00`, which holds neither row.

**Evidences:** TOOL-dPardonedBriefs-1

- AC1 — `GATE_PUSH_BASE=0000000000000000000000000000000000000000 bash tools/unattended/check-brief-recorded.sh` —
  at the pass, nothing ran against this criterion: the role hook refused it as the `brief-recorded`
  leg. OWED at the close: the command at `830cbbd00`, read for a `FAILED` line naming exactly
  `TOOL-aTetheredBrood-46` and `TOOL-dBoundRoles-110`, then at this unit's commit, read for exit 0,
  `range whole` and both ids on the `violation(s) waived by` line.
- AC2 — `python tools/memory-tree/ratchet.py never-gains` — at the pass, a `python -c` probe read
  `memory/project/brief-recorded-waiver.txt`. It printed one row per key, each with count 1, sha
  `830cbbd00`, and `widened:2026-12-03-build-TOOL-dPardonedBriefs-1-widen-1` or `-widen-2`. Each
  named record exists, names its own key in backticks and carries a non-empty `**Reason:**`. The
  registry's diff is these two appended lines and nothing else. OWED at the close: the
  `ratchet (never gains)` leg, read for exit 0 and a `widened` line per key reading `admitted by`.
- AC3 — `grep -h '^- \*\*Keys:\*\*' memory/builds/dPardonedBriefs/build/*-widen-*.md` — the `grep -l`
  of the criterion listed two records, `2026-12-03-build-TOOL-dPardonedBriefs-1-widen-1.md` and
  `2026-12-03-build-TOOL-dPardonedBriefs-1-widen-2.md`. The `grep -h` printed
  ``- **Keys:** `TOOL-aTetheredBrood-46` `` and ``- **Keys:** `TOOL-dBoundRoles-110` ``, one line each.
- AC4 — `git diff --stat 222b73299 HEAD -- tools/ memory/builds/aTetheredBrood/ memory/builds/dBoundRoles/ memory/builds/dClosedLoop/` —
  run against the working tree holding the unit's whole change, before its commit, it printed
  nothing. The commit stages its paths by name, all under `memory/project/` and
  `memory/builds/dPardonedBriefs/`.
