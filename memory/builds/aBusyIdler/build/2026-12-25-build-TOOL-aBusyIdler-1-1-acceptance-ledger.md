**Serves:** log TOOL-aBusyIdler-1
**Caused-by:** TOOL-aBusyIdler-1

# Acceptance ledger — TOOL-aBusyIdler-1, the remaining specs are compared with one commit, and a satisfied unit closes in a records commit

Node `a`, 2026-12-25. Observed by the builder over `e0d9af2b7b` and this pass's changes, before its commit. The main
loop ran the gates of AC6, AC7 and AC8 on the same fixtures over `6561f67c5f`, because a builder runs no gate.

The fixtures are scratch repositories outside this one, made by a script around `write_position_plant`. Each case has a
fresh one, with the five changes of the spec's section 6. The driver is this tree's own.

**Evidences:** TOOL-aBusyIdler-1

- AC1 — `cmp` — it found `memory/guides/UNATTENDED-VERBS.md` equal to `tools/unattended/VERBS.template.md`. The `grep` found
  three lines, 1520, 1533 and 1554, all in the section "While it runs", which opens at line 1474. The guide of
  `e0d9af2b7b` holds none of the three.
- AC2 — `wc -c` — the guide `memory/guides/BUILD-METHOD.md` holds 31558 bytes (PINNED 2026-12-25), under the cap of 31744,
  and the `grep` prints 1 for it and 1 for its template. It prints 0 for the guide of `e0d9af2b7b`.
- AC3 — `grep -n -A 20 "A unit with nothing left to build" help/parallel-passes.md` — the section names the acceptance
  ledger, the record surface and the missing `Pass:` trailer. The page now says that not every unit is built by a pass.
- AC4 — `unattended.sh --check-commit` — it exited 0 over the close with no trailer. After the commit
  `unattended.sh --plan` printed the first unit as `CLOSED` and `DONE`, and `next:` named the second unit.
- AC5 — `Pass: none` — the check exited 0 and `next:` still named the closed unit as `READY - build it`. With `Pass:` and
  the unit's id the check exited 1 and said that the unit has no open dispatched pass.
- AC6 — `check-memory-hygiene.sh --only 23` — it exited 0 over the close of AC4, as did `check-pass-order.sh` and
  `check-brief-recorded.sh`. Each of the two history legs counted 1 closed unit graded and 1 unit unbuilt-in-range. With
  the ledger's one answer taken out, check 23 exited 1 and named the first unit's AC1.
- AC7 — `build_commit` — with `a.txt` in the close, `--check-commit` exited 0 and the function printed the closing commit
  itself. For the close of AC4 it printed nothing, with the launcher loaded in both. Then
  `check-brief-recorded.sh` exited 1 and said that the unit was built with no brief row.
- AC8 — `--check-commit` — with the first unit consuming from the second, which is INPROGRESS, it exited 0 and `next:`
  named the second unit, as without the edge. So neither of the two stops a close over an open producer. The three
  checks of AC6 exited 0 too, with the same counts, so no check stops it.
- AC9 — `--by unit` — over the fixture's `driver.log` after AC4 the program printed one row, `--check-commit`, and no
  `--dispatch` and no `--brief` row. So the driver time of 8.0 and 16.1 minutes is 0 for a unit closed this way. The one
  `--check-commit` call took 2.3 s (PINNED 2026-12-25, node a).
