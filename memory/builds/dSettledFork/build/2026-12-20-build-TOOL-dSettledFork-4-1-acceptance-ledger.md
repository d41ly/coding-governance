# TOOL-dSettledFork-4 — acceptance ledger

**Serves:** log TOOL-dSettledFork-4
**Caused-by:** TOOL-dSettledFork-4

No merge bar, self-test suite or gate leg ran in the pass but the naming lexicon, which answered OK for
`write_red_fix_rows` and the four new fixture functions, and 0 offenders over the staged driver. Every
observation below is the builder's pass-time probe on 2026-12-20, node d, from base `ae22871b592d`,
whose `check_red_fixes_seen` and `print_red_fixes_seen` are byte-identical to those at `21816741`. `PR` is
the section 4 probe, one scratch script that builds one repository a case under `%TEMP%`, sources the
driver, calls `load_driver_conf` there and then the check, the writer or the report. It ran once over the
base driver before the first edit, which is the red reading quoted, and again after the change. The two
`New arm:` lines of section 7, the `SF4` arms of `tools/unattended/unattended.test.sh`, are owed a
RED-first observation at the close, and `unattended.test.sh` is a slow suite owed whole.

**Evidences:** TOOL-dSettledFork-4
- AC1 — `check_red_fixes_seen` — `PR` held case: the base returned 1 with `--handoff tFix --code owner-decision` in `DOD_OUT`; after, it returned 0, printed `slow suite · OWED · held` and the held line, left `DOD_OUT` empty, and the writer added one row ending ` · pick land with the leg OWED`; a second check and write added none.
- AC2 — `GG_FIX_ROWS` — `PR` RED, bar and mixed cases: each returned 1 on the base and after; after, `GG_FIX_ROWS` was empty and no `decision` row was written, the mixed case printing both the held line and the line for a leg the bar runs.
- AC3 — `DOD_OUT` — `PR` damaged-record case, `Commit` reading `not-a-sha`: returned 1 with `the verb exited 2 ... unknown, not no`; no-base case: returned 1 with `the record pins no base ... unknown, not no`, on the base and after.
- AC4 — `write_red_fix_rows` — `PR` sequence: two check-and-write calls, an `ok` ledger row at `HEAD` and two more, an emptied ledger and one more left `grep ' decision · '` showing the OWED row, the paid row and the OWED row, in that order and no more; a leg `SEEN` from the start left none. Over the result, `print_pick_lines` printed three `pick —` lines and `measure_owed_parked` read 0 owed, 3 settled.
- AC5 — `print_red_fixes_seen` — `PR` report case: printed the held line, no `--handoff`, and `git diff --quiet` over the run-state file exited 0.
- AC6 — `bash -n tools/unattended/unattended.sh` — exited 0. The criterion's grep printed `check_red_fixes_seen` before the three MET returns of `gates-green`, `write_red_fix_rows` at the hand-off site and at the landing site above `set_fact "$rel" phase LANDING`, `GG_FIX_ROWS=""` on entry of `verb_close`, and no hit for `slow suites: line at the close`.
- AC7 — `bash tools/unattended/adopt-unattended.sh` — rendered `memory/guides/UNATTENDED-PROTOCOL.md` and `memory/guides/UNATTENDED-VERBS.md` from the two edited templates and changed the Skill not at all; the criterion's grep printed a line this pass wrote in each of the four files, and `grep -n 'owner-decision' help/red-fix-lane.md` printed none.
