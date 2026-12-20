# TOOL-dWellOiledMachine-1002 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-1002

No merge bar and no self-test suite ran in this pass, and no command carrying a `--selftest` flag. The rest was
observed on 2026-12-19 over base `1de3b74db` with this pass's change applied. Each staged break was made in a
scratch copy of the kits, so no path of the worktree was broken.

**Evidences:** TOOL-dWellOiledMachine-1002
**Caused-by:** TOOL-dWellOiledMachine-1002
- AC1 — in a scratch repository under `%TEMP%` holding this pass's `loop.toml` as a commit, the command exited 0 and
  printed the actor `hook:UserPromptSubmit`, the step `none`, the outcomes `recorded`, `skipped` and `refused`, and a
  witness of class `hook-record`. In the same repository holding the base's `loop.toml` it exited 1 and printed
  `no [[item]] row declares item.entry.intake`.
- AC2 — the probe gave no refusal over the edited rows, and none with `item.entry.intake` in the `fixed` set. With that
  set and the row taken out it gave two, the undeclared need of `item.entry.orient` and the fixed row that names no
  declared item. Over the base's definition the last run lacked the first of the two, and the run before it
  refused the fixed row.
- AC3 — the plant exited 0 and printed `held`. With `refused` routed back to `item.entry.intake` it exited 1 and
  printed `MISSED`, naming the `counted` finding `item.entry.intake -> item.entry.intake`.
- AC4 — the first `grep` printed one line, the `needs` of the `item.entry.orient` row, and the second printed 0.
- AC5 — the `grep -n` printed the item's own table row, the `item.entry.orient` row and the paragraph S4 asks for, and
  the `grep -c` printed 0.

**Owed to the close (M6):** the legs of the spec's section 7. The unit adds no arm, so no RED-first observation is
owed. No deviation was found: each symbol and path the spec cites was read in the code and holds.
