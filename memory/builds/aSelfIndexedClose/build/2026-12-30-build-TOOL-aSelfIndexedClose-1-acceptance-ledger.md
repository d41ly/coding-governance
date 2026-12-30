**Serves:** log TOOL-aSelfIndexedClose-1
**Caused-by:** TOOL-aSelfIndexedClose-1

# Acceptance ledger — the close renders its own views

Node `a`, 2026-12-30, Python 3.15. The builder made each observation over the base 609c8f78ad and over its fix `deda256e5e`,
and the main loop made each one again over the fix. No gate, suite or bar ran. `<probe>` is `close_probe.sh`, the script the
spec prints.

**Evidences:** TOOL-aSelfIndexedClose-1

- AC1 — `close_probe.sh <gov> <kit> in-place` — `close: exit 0`, one path staged, the LANDING commit holds `RUN.md`, `README.md` and the
  flake record, and the clean checkout reads `build-index: clean`. The base ends at exit 2 and check 69.
- AC2 — `close_probe.sh <gov> <kit> primary` — the README is staged beside the record and `operator commit: exit 0`. The base gives exit 1.
- AC3 — `close_probe.sh <gov> <kit> dirty` — the miss line names `memory/guides/BUILD-METHOD.md` and the repair, the build README is not
  staged, and the close goes on.
- AC4 — `close_probe.sh <gov> <kit> no-generator` — `close: exit 0`, the miss line, then the LANDING commit.
- AC5 — `close_probe.sh <gov> <kit> same` — `nothing was committed` and `head: same`, with no `RENDERED` line. The base passes this one
  too. Its red comes from the call moved above the nothing-staged return.
- AC6 — `grep -c` over `tools/unattended/README.md` and `help/commit-render.md` — 1 and 2, where the base gives 0 and 0. Both pages were read whole.

## The new arms

The main loop ran the view-render block's new arms alone, taken from the suite by a scratch script. Over the kit at 609c8f78ad they end
`executed 28 assertions, st=1`, and over the fix `executed 28 assertions, st=0`. The builder also saw them red with each call taken out, with the
call moved above the nothing-staged return, and with a miss made to return 1. The whole suite is owed: it waits for the owner's typed opt-in.

## A row the pass left broken

The pass wrote the `memory/project/shell-role.txt` row of `tools/unattended/unattended.test.sh` without the tab after its count, so
`sh_hygiene.py --shell-role` read no row for that file. The main loop restored the tab in the records commit that holds this ledger, and the
command names neither file since.

## Round 1's repairs

The fix pass ran the view-render block's arms and the render-helper arms after it alone, from a scratch copy of the kit, and no suite. Each
line names the arm, what it shows, and the break in the driver that reds it. Over the fix every one is green.

- M3, `in-place` and `primary` — a file saved during the render is in neither the commit nor the stage, and the line ends
  `; left unstaged, changed outside this render: src/theirs.sh`. Red with `own` taken out of the call: both assertions fail in both modes.
- M4, the generator that fails — the close exits 0, the miss line says `the generator exited 1` with the `--write` repair, and the generator's
  output follows, indented. Red with the `IV_RC` branch deleted: three of its four assertions fail.
- M4, the stage git refuses — the miss line says `git could not stage the 1 path(s) the render moved: memory/LIVE.md`. Red with the `IV_STAGED`
  branch deleted.
- M4, the suffix — carried by M3's arm. Red in both modes with the suffix emptied.
- L1 — the same line ends `repair: stage them by hand`. Red with that repair taken out. The departure from the spec's table is deviation 2.
- L2 — AC2's arm reads `COMMIT everything this close staged, the run-state file and the views with it, in one commit`. Red with the old words back.
  The three arms that matched the old words now match these. They stand in other blocks and were not run.
- The red leg — `bash tools/check-install-prefix.sh --offenders` names nothing. Before the fix it named `tools/unattended/unattended.test.sh`.

The arm of the refused stage goes through `run_render_helper`, which could not carry it: it never sliced `render_index_views` out of the driver,
and its `git` shim matched the two pins of the driver's `GIT` wrapper and not the third added since. Seven assertions of the older arms there
were red over dc649dec00 for those two reasons. With both repaired in the helper, its 19 assertions are green.
