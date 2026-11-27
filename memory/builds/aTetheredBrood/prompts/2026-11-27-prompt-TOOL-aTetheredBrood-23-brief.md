# Brief — TOOL-aTetheredBrood-23: the nohup shape judges the member its exec handed on to

**Serves:** research TOOL-aTetheredBrood-23
**Caused-by:** TOOL-aTetheredBrood-23

## The prompt

The whole prompt is the record `2026-11-25-prompt-TOOL-aTetheredBrood-1-brief.md`; its passage this unit serves:

> - D2 The catalogue is a permanent gate leg.

## The brief

### Goal
`leak_shapes.py`'s `Fixture.check_verdicts` judges the processes a member handed on to when every member it was given ended during the read, so the `nohup` shape stays green under the bar's own load. AC7 of TOOL-aTetheredBrood-21 now fails this way.

### Evidence
AC7 of TOOL-aTetheredBrood-21 ran its load wrapper on node a at `8b925b6ed`, under 16 CPU burners and 8 Git Bash fork loops. Load run 1 printed `shape nohup  verdict  over 0 member(s)`, then `RED: expected KEPT, and read no member`. Runs 2 and 3 printed exit 0 (PINNED, 1 of 3, this run). The research record `build/2026-11-27-build-TOOL-aTetheredBrood-21-1-research.md`, observation 2, shows the mechanism: a `nohup.exe` member ends during the read as its exec hands on to a `sleep.exe` born during that read. Unit 21 now drops a member that ended mid-read instead of reading it UNSURE. So the member list `check_verdicts` was handed holds no survivor, and the process that does survive was never in it.

### Items
1. In `Fixture.check_verdicts`, after `read_settled`: when no member of the list it was given has a verdict, and the oracle now lists members that list does not hold, judge the oracle's current members instead. Take the list again at most `REREADS` times. When the oracle lists nothing new, the row stays red with `no member`, as now.
2. A pure arm, `check_rereads` or a sibling of it in `leak_shapes.py`, stages a stub read and a stub oracle:
   - row 1: the member given ends, and its successor reads `want`, so the check passes;
   - row 2: the member given ends, and the oracle lists nothing new, so the row is red `no member`;
   - row 3: the member given ends, and its successor reads another verdict, so the row is red naming that successor.
   Each row is seen red over a copy of `check_verdicts` without the re-take.

### Acceptance
- Item 2's three rows each read their want over the landed file. Row 1 reds over the copy without the re-take.
- Rows 2 and 3 show that the re-take cannot pass a shape that leaked nothing, or one whose successor reads wrong.
- The main loop re-runs AC7's load wrapper at the close: three runs, each exit 0.

### Gates
The spec-format check; the `leak shapes (every leftover ends within its bound)` leg at the close; the census selftest at the close.

### Non-goals
- Any change to `owner.py`, `read_settled`, or how any reader judges a row.
- Any shape row of `SHAPES`, or any bound or ceiling.
- Any other unit's spec.

### Limitations
C1 to C9 of the build's prompt. A figure with a unit carries PINNED or DERIVED on its line.

### Reuse
`Fixture.check_verdicts`, `read_settled` and `check_rereads`'s stub read; the oracle's `read_members`.
