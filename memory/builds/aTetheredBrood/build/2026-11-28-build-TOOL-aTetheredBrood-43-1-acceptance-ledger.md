# TOOL-aTetheredBrood-43 — acceptance ledger

**Serves:** journal TOOL-aTetheredBrood-43
**Caused-by:** TOOL-aTetheredBrood-43

No merge bar, no self-test suite, no selftest arm and no gate leg ran in this pass. Every observation
is a scratch probe on node a, 2026-11-28, from base `cbe06964`: a script in the run's scratchpad that
applies one of the spec's `broken` cuts to a copy of `owner.py`, stages the `pretrap` row through the
same `BASH_ENV` template the arm writes, calls `owner.read_msys_identities` directly, then feeds the
`count` row's input to `owner.parse_msys_identities`, never `selftest.py`. It ran with `python -B` from
the repository root, with TMP, TEMP and TMPDIR pointed at the scratchpad and the live session's
CLAUDE_* and PROCMON_* names scrubbed; every shell it started ran inside `run_shell`'s kill-on-close job.
OWED AT THE CLOSE, by the main loop: AC1 to AC5 as the spec words them, through `broken` and the arm
`test_a_dead_read_resumes_after_its_last_whole_row`, the unit-41 rows `once` and `every` over the
`uncounted` and `emptied` copies included; the legs
`process-monitor census selftest`,
`codebase-map coverage + freshness`, `recall floor` and `recall floor arms`;
and the `New arm:` line's RED-first.

**Evidences:** TOOL-aTetheredBrood-43
- AC1, probed at the reader — the landed code: `pretrap` read `(3, [], True, True)`, `count` read `the shell listed 3 rows and printed 2` (DERIVED: one kept row and an end line of two, against two parsed).
- AC2, probed at the reader — `fromtop`: `pretrap` read `(3, [], False, True)`, `count` as landed.
- AC3, probed at the reader — `figure`: `pretrap` as landed, `count` read `the shell listed 2 rows and printed 2`.
- AC4, probed at the reader — `uncounted`: `pretrap` read `(3, [], True, False)` with the read refusing `the shell listed 46 rows and printed 49` (PINNED, node a, this probe), `count` read `answered`.
- AC5, probed at the reader — `emptied`: `pretrap` read `(3, [], False, True)`, `count` as landed.
- AC6 — `gotchas.py --for-paths tools/process-monitor/owner.py` named the new class; `grep -c` over `memory/gotchas/INDEX.md` printed 1; `grep -rl` over `memory/gotchas` printed the new record's path alone.
- design — `gen_map.py --write` left `symbols.json` unchanged, as the spec's inventory says.
- AC1 to AC5 — the main loop at the close, `294eb3927` — the spec's `broken` call in a kill-on-close job: `none` exit 0 with the arm ok; `fromtop`, `figure`, `uncounted` and `emptied` each exit 1 with the arm FAIL on the row the spec names: `pretrap` walking from the top, `count` printing listed 2, the resume refused with the kept rows uncounted, and the died-on row read again.
- seen-red — `process-monitor census selftest` — red `294eb3927` — green `294eb3927` — `test_a_dead_read_resumes_after_its_last_whole_row`'s `pretrap` and `count` rows over the `fromtop`, `figure`, `uncounted` and `emptied` copies of `owner.py`: each reds on its cut
