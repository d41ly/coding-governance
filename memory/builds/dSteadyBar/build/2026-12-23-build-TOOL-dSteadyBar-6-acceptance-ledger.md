# TOOL-dSteadyBar-6 — acceptance ledger

**Serves:** log TOOL-dSteadyBar-6
**Caused-by:** TOOL-dSteadyBar-6

This pass ran no merge bar and no suite, and asked the naming lexicon about its one new name. It started from base
`e6d343a88f`. Each run below is an excerpt of `tools/push-main.test.sh` on node d: the suite's own setup and
helpers, then one arm, cut from the suite's text and run under `bash` in a short temp root of its own. A staged
break of the lander is a copy committed into the arm's clone.

**Evidences:** TOOL-dSteadyBar-6
- AC1 — `applied=all` — the arm 34 excerpt printed its `ok` line, which needs it. Over the committed receipt the
  base's equality answered false and the new check true, the two extra rows being retired steps; the new check
  answered false with a live step's row gone, with a row nobody retired, and with a retired row not applied.
- AC2 — `measure37` — read 7 refusals (PINNED 2026-12-23) and `PREPARE_REFUSALS` held as many rows. With the new row
  left out the arm failed.
- AC3 — `fold before regeneration` — printed its `ok` line. With the first fold's exit ignored it failed: the
  refusal's text was missing and `fx37.toml` was left in the tree.
- AC4 — `receipt=unwalked` — both `ok` lines of arm 39 printed. With both snapshot refusals dropped both failed, the
  attended half on `land-receipt=walked` and the prepare half on the absent refusal text, as the deviation says.
- AC5 — `commits=` — the arm 40 excerpt printed its `ok` line. Without `planted-retry` it failed, reading `commits=0`.
- AC6 — `walk-receipt=1` — the arm 36 excerpt printed its `ok` line. Without `planted-walk` it failed, that line
  the one it lacked.
- AC7 — `landed-merge=1` — the `verdict.tree` arm 42 excerpt printed its `ok` line. The base's arm failed, the lander
  saying the verdict does not read.
- AC8 — `setup_repo` — over a directory that exists it named it on stderr, exited 2 and left it empty.
  `build_regen_fixture` did so for its remote and for its work directory, returned 1 and made neither.
- AC9 — `write_stale_index 58` — the arm 58 excerpt printed both `ok` lines.
- AC10 — `grep -c 'needs-target = false' tools/push-main.test.sh` — printed 1, and the floor line reads 137 (PINNED
  2026-12-23, from the held log of run 51049694464 plus the new row).
- seen-red — `push-main self-test` — red `facf0c1c33` — green `facf0c1c33` — a lander whose first fold ignores its exit; arm 37's fold row run alone, the suite itself not run

The regeneration arm 42 in its new directory, arm 41 and arm 37's `gov-first` row, which the helper also changed,
printed their `ok` lines.

Not observed: the base's arm 58 run on node d, stopped at its bound of 580 s (PINNED 2026-12-23). The held log
records its unbound `$1`.

Owed to the close: arm 37's `fold before regeneration` row observed RED on the lander copy and GREEN restored, as a
seen-red line. The whole run of the `push-main self-test`, and with it the floor's comparison, waits for the owner's
typed opt-in. S11, the daily held job's green, is read after the landing.
