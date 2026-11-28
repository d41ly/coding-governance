# TOOL-aTetheredBrood-41 — acceptance ledger

**Serves:** journal TOOL-aTetheredBrood-41
**Caused-by:** TOOL-aTetheredBrood-41

No merge bar, no self-test suite, no selftest arm and no gate leg ran in this pass. Every observation
is a scratch probe of `owner.py` on node a, 2026-11-28, from base `2b375fd6`: a script in the run's
scratchpad that applies the spec's §6 cuts to a copy of `owner.py`, stages the arm's three rows through
the same `BASH_ENV` file the spec gives, and calls `owner.read_msys_identities` directly, never
`selftest.py`. It ran with `python -B` from the repository root, with TMP, TEMP and TMPDIR pointed at
the scratchpad and the live session's CLAUDE_* and PROCMON_* names scrubbed; every shell it started
ran inside `run_shell`'s kill-on-close job.
OWED AT THE CLOSE, by the main loop: AC1 to AC5 as the spec words them, through `broken` and the arm
`test_a_dead_read_resumes_after_its_last_whole_row` with the moved want of
`test_a_shell_read_survives_sighup`; the legs
`process-monitor census selftest`,
`leak shapes (every leftover ends within its bound)`,
`codebase-map coverage + freshness`, `recall floor` and `recall floor arms`;
and both `New arm:` lines' RED-first.

**Evidences:** TOOL-aTetheredBrood-41
- AC1, probed at the reader — the landed code: `none` read 1 start and every walked row present (21 rows, PINNED, node a); `once` read 2 starts, the died-on row `(0, None, None, [], <its msys pid>)`, every row of start 2 sorting after it, every row present; `every` read `exit 256 on each of 6 starts`, 6 starts, each walking three rows after the row the start before died on. A hangup before the trap on every start read `('exit 256 on each of 6 starts', 6)`, on the first alone `(True, 2)`, TERM `('exit 3840', 1)`.
- AC2, probed at the reader — `noresume`: `once` and `every` each read `exit 256` with one start. `restart`: start 2 of `once` walked from the top, and `every`'s starts did not walk on.
- AC3, probed at the reader — `inverted`: `none` read one start, an empty answer and no row walked.
- AC4, probed at the reader — `dropped`: start 2 of `once` walked the died-on row again and it read its environment, a nonzero count; `every`'s starts did not walk on. Over the landed code the same row read `(0, None, None, [], <its msys pid>)`.
- AC5, probed at the reader — `unbounded`: `every` answered after 9 starts (PINNED, node a), a dict and not a string.
- AC6 — the spec's grep printed the constant, a comment line above `MSYS_BODY` and docstring lines of `read_msys_identities`; `grep -c 'the read starts once more'` printed 0.
- design — `extract_msys_rows` over fixtures: a half row of six fields is completed with a count of 0 and no names and its pid is the resume pid; a whole tail, an empty text, a trailing `f` record and a half row cut short keep the whole rows alone. `gen_map.py --write` changed `symbols.json` alone.
- AC1 to AC5 — the main loop at the close, `4f3946e27` — the spec's `broken` call in a kill-on-close job: `none` exit 0, both arms ok; `noresume`, `restart`, `inverted`, `dropped` and `unbounded` each exit 1 with the resume arm FAIL and the got rows the spec names, `noresume` and `inverted` failing the sighup arm too.
- seen-red — `process-monitor census selftest` — red `4f3946e27` — green `4f3946e27` — `test_a_dead_read_resumes_after_its_last_whole_row` over five one-cut copies of `owner.py`, and the sighup arm's moved sixth want over `noresume`: each reds on its cut
