# TOOL-dRedeemedHarness-4 — acceptance ledger

**Serves:** journal TOOL-dRedeemedHarness-4
**Caused-by:** TOOL-dRedeemedHarness-4

This pass ran no merge bar and no self-test suite. Each probe is a scratch script that lifts the functions
under test out of the changed `runlog-writer.test.sh` and runs them over this tree or a scratch clone.

**Evidences:** TOOL-dRedeemedHarness-4
- AC1 — `scan_exit_sites` and `check_exit_rows` over the driver and the library — 49 rows (PINNED at 3cb8e49bd7): 39 marked, five `0`
  and five `s`. The five `0` rows are the five lines of `EXEMPT_EXITS`, one row each, and the five `s` rows sit
  inside `write_feed_lines`. No row read unmarked. The base lexer lists the same 49 sites and called six unmarked.
- AC2 — `scan_exit_sites` over copies with planted lines — `0` in a verb body, a library one-liner, case arms
  written `r)` and `(q)`, after an array, after arithmetic, and in the function after one that leaves a
  parenthesis open; `s` after a `case … esac` inside `( … )`, inside `$( … )` and in a function whose body is one
  subshell.
- AC3 — the close over `build_closable_run`'s record in a scratch clone — exit 0, and the file the stub bar touches
  was there. Over the record `build_sandbox` writes, the same close named three unmet items and started no bar.
- AC4 — TERM and KILL sent once the stub reported ready — TERM left a START and an END reading `unclean`, KILL a
  START alone, and the stub was alive after the driver both times. The tree was clean between the two. Over a
  record that refuses, the wait ended with the driver, after 3 to 6 seconds (PINNED at 3cb8e49bd7).
- AC5 — `measure_suite_legs` — 0 over `tools/gate-legs.json` and 1 over the copy with the planted leg. Over an empty
  list, a broken file and an absent one it printed nothing, which fails the arm.
- AC6 — the lifted lines that call `load_slug_class`, over the clone — the grammar was read, the eight probe
  values each got one verdict, `1` for `TOOL-dLoggedFlight-2`, and the literal planted in a driver copy read `0` where the clone's
  own driver read `1`.
- AC7 — `grep -n` for each word — the AC2 line of the header and the scan's own comment for `subshell`, and the Gate section
  of the gotcha for `build_closable_run`.
