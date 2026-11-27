# TOOL-aTetheredBrood-21 — acceptance ledger

**Serves:** journal TOOL-aTetheredBrood-21
**Caused-by:** TOOL-aTetheredBrood-21

No merge bar, no self-test suite, no selftest arm and no gate leg ran in this pass. Every observation
is a scratch probe on node a, 2026-11-27, from base `88d2bde1d`: the spec's AC1, AC3, AC4 and AC8
commands as written, a `python -` probe of the AC2 pure half over the selftest's two owner fixtures,
and one scratch probe, run inside its own kill-on-close job with the `CLAUDE`, `PROCMON_`, `GIT_` and
`GOV_` keys scrubbed, that drives the AC5 and AC6 stages through `owner.py` directly. Nothing was
ended but the sleepers the probes started.
OWED AT THE CLOSE, by the main loop: the arms of AC2, AC5 and AC6 through the spec's `arm` call, the
AC7 load runs, the kit's suites, and every `New arm:` line's RED-first.

**Evidences:** TOOL-aTetheredBrood-21
- AC1 — the spec's probe — printed `ended False False self True True`; the summary counted the judged rows, 0 blind sources.
- AC2 — owed to the main loop — `ok   test_an_ended_row_has_no_verdict` through the `arm` call. A probe of its pure half ran: every pid of both fixtures moved nothing under `derive_ownership` and rendered no line, `green: {}`; over a kit copy without the drop it named 85 of 85 pids (DERIVED, the fixtures' row count).
- AC3 — the spec's command — six `reread` lines each `ok`: `ended` no verdict after 3 reads, `lacked-listed` UNSURE after 3, `unjudged` UNJUDGED after 1.
- AC4 — the spec's probe — printed `RowRed: expected LEFTOVER, and read 7 sleep UNJUDGED (no read judged it, and the job still lists it)`.
- AC5 — the scratch probe — the running Git Bash sleeper read count 120 (PINNED, this probe), its session, LIVE `3`; suspended it read count 0, `unread`, UNSURE `8a`. The arm is owed.
- AC6 — the scratch probe, the arm's three `BASH_ENV` stages — `('exit 256', 2)`, `(True, 2)`, `('exit 3840', 1)`. The arm is owed.
- AC7 — owed to the main loop — the load wrapper's three runs must each print `exit 0` with `nohup` green, under its permission; this pass ran no load.
- AC8 — the spec's greps — `ended during the read` printed one docstring line in each module; `defunct` printed the comment line above `MSYS_BODY` and the body's line.
- AC2, AC5, AC6 — the main loop at the close, `c12d3be76` — the census selftest run whole in a kill-on-close job, 113 passed and 0 failed, the three arms each `ok`.
- seen-red — `process-monitor census selftest` — red `c12d3be76` — green `c12d3be76` — the drop at the end of `derive_ownership` cut from a copy of `owner.py` imported ahead of the kit: `test_an_ended_row_has_no_verdict` FAILs naming every fixture pid; the ended row taken out of `table` instead raises `KeyError: 100`, owner 100's row
- seen-red — `process-monitor census selftest` — red `c12d3be76` — green `c12d3be76` — `owner.py` at `8777b65e` imported ahead of the kit: `test_an_unanswering_shell_reads_unsure` FAILs, the suspended sleeper reading count 1, `both`, FOREIGN `1`
- seen-red — `process-monitor census selftest` — red `c12d3be76` — green `c12d3be76` — `owner.py` at `8777b65e` imported ahead of the kit: `test_a_shell_read_survives_sighup` FAILs, its first-start rows reading `exit 256` after 1 start
- seen-red — `leak shapes (every leftover ends within its bound)` — red `c12d3be76` — green `c12d3be76` — a copy of `read_settled` without the drop reads `ended` RED, UNSURE after 3; one without the `UNJUDGED` branch reads `unjudged` RED, no verdict after 1
- AC7 — the main loop at the close, `569b10e18`, after the reconcile of origin/main — the spec's load wrapper, `nohup`, `bar-stopped` and `bar-wall` under 16 CPU burners and 8 Git Bash fork loops: three runs, each exit 0, in 110, 123 and 104 s (PINNED, this run). An earlier run at `8b925b6ed` read 1 of 3 red, `nohup` reading no member after its exec hand-off; TOOL-aTetheredBrood-23 closed that.
