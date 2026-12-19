# TOOL-dWellOiledMachine-1004 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-1004

No merge bar and no self-test suite ran in this pass, and no command carrying a `--selftest` flag. The rest was
observed on 2026-12-19 over base `8fdfff051` with this pass's change applied, on node a. Each staged break was made
in the working tree, observed, and undone from a copy.

**Evidences:** TOOL-dWellOiledMachine-1004
**Caused-by:** TOOL-dWellOiledMachine-1004
- AC1 — the plant `cap-all` printed 41 deviation rows, no `rows match` line and `exit 0`; `cap` still printed 40 rows (PINNED 2026-12-19)
  and the total line naming 41. With `run_find` keeping `FIND_CAP` under `--all`, `cap-all` printed 40 rows (PINNED 2026-12-19) and the
  total line.
- AC2 — `find "a question" --all` printed the one `refused find: --all` line naming 200, exit 2.
- AC3 — the `estimate` case printed `ledgers: PASS — 0 failed`; with `"--all"` dropped from the reader's call it
  printed `ledgers: FAIL · estimate`, the ten rows sized at the ceiling. `ACT_HEX_DIGITS` counts 0 in the file.
- AC4 — `test_run_acts_uncapped`, called alone and not through its suite, read total 41, `capped` False and 41 rows (PINNED 2026-12-19),
  then under a total line printed beside `--all` total 41, `capped` True and no row. With `--all` dropped from
  `read_run_acts` the first answer read 41, True and 0 rows. (PINNED 2026-12-19)
- AC5 — `--all` is on 1 line of `help/record-origin.md` and 2 of `help/runtime.md` (PINNED 2026-12-19), and the
  kit README's `find` usage line holds `[--all]`.

**Owed to the close (M6):** the legs of the spec's section 7, and the RED-first observation of the four new arms as
their suites run them. AC2's arm was not seen red here: its break, the refusal cut, was not staged.

## Deviation — the uncapped read outgrows the git call that dates its records

`read_run_acts` passed each act record's path to `git log` on the command line, which the 40-row cap kept short.
Uncapped, the list passes Windows' limit: at 600 records (PINNED 2026-12-19) the call raised `FileNotFoundError`, WinError 206, and the run
log would not render (PINNED 2026-12-19, node a). The spec's S5 names only the flag. The paths now go to the same
`git log` by `--stdin`, with `HEAD` spelled, and the same 600 records read whole. (PINNED 2026-12-19)

## Deviation — the hygiene suite's assertion floor

The spec does not name `FLOOR_ASSERTIONS` in `tools/memory-tree/check-memory-hygiene.test.sh`, a file it lists. The new
arms add five assertions, so the floor moves from 914 to 919 (DERIVED), counted by reading and owed to the close.
