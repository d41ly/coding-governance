**Serves:** log TOOL-aPunctualBrief-3
**Caused-by:** TOOL-aPunctualBrief-3

# Acceptance ledger — the leg takes what history answers

Node `a`, 2027-01-01, over the unit's own pass, before its commit, at the spec's rev-1. The builder made each observation. No suite and no
merge bar ran.

**Evidences:** TOOL-aPunctualBrief-3

- AC1 — `python tools/unattended/brief_row.py --fixture` — 71 cases `ok`, exit 0, 28 of them `settle` cases: every one the criterion names,
  and the stamp at the commit's own second, a stamp that is no time or names no zone, an empty pick, and a pass commit whose row came late.
- AC2 — `bash <scratch>/picks.sh c19b841698 | python tools/unattended/brief_row.py settle | cut -f1 | sort | uniq -c` — 84 `late`, 6
  `misread`, 41 `stands`, the `settle` call in 5 s (PINNED 2027-01-01).
- AC3 — `bash <scratch>/arms.sh` — the suite's preamble through `mkfixture` with the new block alone: 28 assertions green, 0 failed. It
  covers the late row, the misread pick, the four that red, and the exception row over the late unit, whose message says to delete it.
- AC4 — `bash <scratch>/arms.sh` — `check-brief-recorded.sh` over a stub that exits 2, one that answers a line too few, one a line too many and one another unit's: each
  exits 2 with the reason. Over the conforming tree the stub is never started and the leg exits 0.
- AC5 — `grep -vc '^#' memory/project/brief-recorded-waiver.txt` — 41. The other half reads the list at HEAD, so it is observed after this
  commit; before it, the 90 deleted rows were exactly those `settle` answered `late` or `misread` over the list at HEAD.
- AC6 — `cmp tools/unattended/PROTOCOL.template.md memory/guides/UNATTENDED-PROTOCOL.md` — prints nothing, and the copy is 68825 bytes (PINNED 2027-01-01) under
  its row of 68827. `grep -n 'late' help/commit-checks.md` finds the section on a brief row that came late, and the stale row's repair.

Seen red, each break in a scratch copy of the kit:

- `--fixture`: the committer-time compare dropped turns the row stamped after the commit to `late`. Twelve more breaks, one for each other
  clause of the two rules, each fail a case of their own.
- The new arms: 9 assertions red with every answer read as `stands`, and 8 with every answer read as `late`.

The install-prefix repair: `bash tools/check-install-prefix.sh --offenders` named `"hooks"` in `brief_row.py` before, exit 1, and prints no
offender now, exit 0.

Owed: the leg over this tree, which a role agent may not run, and the brief-recorded suite whole, with its 28 new assertions.
