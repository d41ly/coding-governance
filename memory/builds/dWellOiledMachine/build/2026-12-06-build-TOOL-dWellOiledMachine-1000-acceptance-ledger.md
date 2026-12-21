# TOOL-dWellOiledMachine-1000 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-1000

No merge bar and no self-test suite ran in this pass. The rest was observed on 2026-12-19 over base `1de3b74db` with
this pass's change applied. Each staged break was made in the working tree and undone from a copy, and the diff after
each restore held the same files and lines as before.

**Evidences:** TOOL-dWellOiledMachine-1000
**Caused-by:** TOOL-dWellOiledMachine-1000
- AC1 — both instants printed `s-a9b13c9a211b`, exit 0. With `GOV_SESSION_ID` unset, and again empty, the command
  exited 2 naming it. With the kind read as `daily`, the two instants printed `2026-10-26` and `2026-12-31`, and the
  unset variable printed a date with exit 0.
- AC2 — the plant `check` printed `held`: six rows refused by name, the three new ones for both fields, neither, and
  `no.such-key`, then `2 item(s) registered`. With `check_cadence_row` reading `period` alone it exited 1 with two
  `MISSED` lines: the row with both fields was not refused, and the `period-key` row was.
- AC3 — the plant `period-key` printed `held`, exit 0, in 3 min 30 s (PINNED 2026-12-19). The four ticks ran the rows
  2, 1, 2 and 0 times, each tick printed `fx-other · period shared refused`, and tick 4 printed `fx-session · period
  every-session refused` naming `GOV_SESSION_ID`, then a line for each later row. With the tick reading `row["period"]`
  alone each tick ended in `KeyError: 'period'` and three `MISSED` lines. With `derive_period` outside the `try`, tick 4
  ended in its `ValueError` before `fx-week`, and two `MISSED` lines said so.
- AC4 — the `grep -c` counts are 6 for `help/runtime.md` and 2 for `tools/runtime/points.toml`, and 2 for
  `GOV_SESSION_ID` in the help page. At the base every count was 0. The `points.py check` half was not run: see below.

**Owed to the close (M6):** the legs of the spec's section 7; AC4's `python tools/runtime/points.py check`, the leg
`runtime points registry`, which a hook refuses to this role; and the RED and GREEN of the two `1000 AC1` checks in
`tools/runtime/selftest.py#test_cadence`, whose calls were run here by hand, good and broken, as AC1 above records.
The RED and GREEN of the two `cadence.py` arms are the AC2 and AC3 lines above.

## Deviation — `read_key_value` is already a name in this kit

The spec's inventory mints `read_key_value` and its reuse audit names no other. `tools/runtime/conformance.py` holds a
function of that name since before the base. It was not reused: on a refused read it answers the catalogue default with
a NOTE, where S3 needs the row to print `<key> refused` and run nothing. The new function keeps the spec's name, and
its docstring states the difference.
