# TOOL-aSkippedRung-1 — acceptance ledger

**Serves:** log TOOL-aSkippedRung-1
**Made-by:** owner
**Caused-by:** TOOL-aSkippedRung-1

No self-test suite and no full bar ran. `govkit selftest`, `policy fixtures`, `recall floor arms` and `upgrade-walk` are owed.
Every observation is of 2026-12-26 on node a, in scratch repositories outside this tree.

- The main loop called `check_upgrade_steps` directly over ff05716b37 and in a scratch clone of it with the refusal taken out
  and the key put in `FROZEN_FIELDS`: three of the four new cases went red, and the one for a sound value stayed ok.
- The main loop ran `fixture walk --plant needs-kit` there too: exit 0, and exit 1 with `test_step_owed` returning True always.
- The builder ran `check_needs_kit_rows` green over this tree and red over a clone without the two `needs-kit` lines.
- End to end: a fresh default install made from ff05716b37, its gate file written as its order asks, then
  `govkit update --write`: exit 0, `41 pending · 1 applied · 40 skipped · stopped at none`, the receipt re-stamped and no
  attended order. The same install at ac1974b5 stopped at `runtime/unattended-hooks-to-packs`.
- A scratch clone of SDR at 8247878, which has since installed `unattended` and holds the `failed` record: both steps were
  owed and passed by their witness, and the walk ended `stopped at none`.

**Evidences:** TOOL-aSkippedRung-1
- AC1 — `key needs-kit` — exit 2 for `"nosuch"` and for 3, naming the file and the row, and exit 0 for `"other"`.
- AC2 — `upgrade_steps.py frozen` — `56 landed row(s) at a030d58b · 0 problem(s)` over this branch, and exit 0 in the scratch
  gov whose landed row gained the key.
- AC3 — `fixture walk --plant needs-kit` — the first walk `stopped at none` with no line for `fx/s2`, the second stopped at
  it, and each receipt shape gave the pending set the criterion names.
- AC4 — `fixture walk --plant needs-kit` — `rollback: 3 reached · stopped at none` over a `failed` record, and `fx/s2` in the
  reverse set where it is recorded `applied`.
- AC5 — `test_step_owed` — the builder's probe over every declared row: the two rows dropped for the default kits, none for
  the other three receipts.
- AC6 — `check_needs_kit_rows` — two `ok` lines, and two `FAIL` lines naming both rows without the key. Its
  cost is in deviation 2 of this unit.
- AC7 — `test_step_owed` — the filter sits below the `read_steps` call of `tools/govkit/upgrade_walk.py` and above
  `resolve_arm_rows`. The leg's own walk is owed.
- AC8 — `needs-kit` — both help pages and the module docstring describe the key.
- seen-red — `govkit selftest` — red `ff05716b37` — green `ff05716b37` — `test_step_owed` returning True always, then the refusal of an unknown kit taken out and the key put in the frozen fields
