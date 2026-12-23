# TOOL-aCountedHours-36 — acceptance ledger

**Serves:** log TOOL-aCountedHours-36
**Made-by:** lease-aCountedHours
**Caused-by:** TOOL-aCountedHours-36

No merge bar, self-test suite or gate leg ran in the pass but the naming lexicon. Every observation below is the
builder's pass-time probe on 2026-12-23, node a. "Before" is the driver at `dcfa9270` and "after" the built one.
Three deviations are recorded beside this file.

**Evidences:** TOOL-aCountedHours-36
- AC1 — `unattended.sh --audit` — its standard output was equal before and after, the ages removed, at 21 points of the
  replay: dWellOiledMachine at its dispatch rows 1, 42, 75, 99, 135, 158, 185, 218, 258, 275, 301, 312, 322 and 334, and
  dLinkedLibrary at 2, 60, 73, 85, 101, 127 and 141. A unit was open at 12 of them. At row 1 both drivers refuse the slug,
  so that pair compares two refusals. At row 334 the audit took 355 s before and 8 s after, on a busy machine
  (PINNED 2026-12-23). Six points are owed: dWellOiledMachine at 94, 170 and 271, dLinkedLibrary at 68, 113 and 116.
- AC2 — `read_open_passes` — with `pass_commit` replaced by a function that logs its unit, the log held the open unit
  alone, over three CLOSED units and over thirty. The driver at `dcfa9270` logged every unit.
- AC3 — `left out 3 terminal and 1 deferred` — standard error held that one line. Over the open unit's row alone it was
  empty.
- AC4 — `grep -rn "left out as" tools/unattended` — it printed nothing, and neither did the search for the old comment.

**The new arms, owed RED-first at the close.** The pass ran the lines of the new arm, cut from the suite, against three
drivers in place of the suite itself:

- The built driver: four assertions, none failed.
- The call moved back above the two skips: the log assertion failed, and it alone.
- The driver at `dcfa9270`: the log assertion failed, and the one that wants a single counting line.

What this does not check: the suite's own run, and the six assertions on the old notices that moved to the new line.
Only the close runs them.
