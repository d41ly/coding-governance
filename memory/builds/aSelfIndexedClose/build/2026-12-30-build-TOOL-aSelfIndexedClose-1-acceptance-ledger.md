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
