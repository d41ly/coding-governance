# TOOL-aLeashedReaper-3 — acceptance ledger

**Serves:** log TOOL-aLeashedReaper-3
**Caused-by:** TOOL-aLeashedReaper-3

Every observation is of 2026-12-24 on node a, with probes over a copy of the kit as committed at 58f967155e. The driver ran AC1 and AC2,
the builder the rest. The old kit is the one at d73dd9016c. Every watcher and every process in them was one the probe started, in a
scratch repository.

| Watchers | Old: shells per tick | New: shells per tick | Old: cores | New: cores |
|---|---|---|---|---|
| 1 | 1.0 | 1.0 | 0.23 | 0.21 (PINNED 2026-12-24) |
| 5 | 4.7 | 1.0 | 0.96 | 0.19 (PINNED 2026-12-24) |
| 15 | 14.7 | 1.0 | 3.24 | 0.42 (PINNED 2026-12-24) |

The new kit as first built, at 48f5d90ed2, ran 1.5 shells per tick at each of the three counts, since a hangup ended two shells in each
run and the read went on in a second one (PINNED 2026-12-24). A later run of the old kit with 15 watchers met the same: 25.5 shells per
tick and 2.14 cores (PINNED 2026-12-24).

**Evidences:** TOOL-aLeashedReaper-3
- AC1 — `bench.py` — the table above. In its whole run the new kit took 5, 9 and 7 whole scans with 1, 5 and 15 watchers, the old one 5, 24
  and 71 (PINNED 2026-12-24). No watcher was blind in any of these runs.
- AC2 — `live.py` — the same three processes were ended over both kits: the shell of the ended owner, its child and the `sleep`. That took
  62 s over the old kit and 46 s over the new one, under the bound of 120 s (PINNED 2026-12-24). The four shells of living owners stayed.
- AC3 — `cases.py` — printed `all pass`, and `mutate.py` took out 12 guards one at a time, each of which failed its own case. `probe4.py`
  adds the cases of rev-2: a deeply nested file means an own scan that replaces it, a row with no readable start takes nothing from the
  scan, and `starts` holds no pid that was reused or born during the scan.
- AC4 — `run_tick` — `probe4.py` printed `all pass` over 25 cases, and each line it changes failed its own case. Among
  them are the clock cases, a `share` that raises, and the scan reaching the judgement from a borrowed, an own and a refused read.
- AC5 — `run_tick` — a borrowed scan left the record of another gone owner and an own scan removed it. A last tick called no `share`,
  exited 0 and removed its record and heartbeat. What is first seen gone after a wait is stamped with the clock of the table.
- AC6 — `git diff --exit-code` — printed nothing and exited 0 over the leak check and the conf. The template differs in comments alone.
  `read_identities` with no `scan` answered the same over both kits.
- AC7 — `grep -c` — `two ticks old` is in the help page, the header of `tether.py` and the template; `scan.json` is in the header and the kit
  README.

What this does not check:

- The two new arms of `tools/process-monitor/selftest.py` were compiled and never run. The suite starts only on the owner's typed opt-in.
- One run of the prototype at full machine load ended nothing within 150 s (PINNED 2026-12-24): the watcher's own read before the end found
  the leftover `changed` three times. In the same minutes Git Bash reads passed their limit of 20 s (PINNED 2026-12-24), so that read was
  most likely blind. That the old kit does the same there was not measured in those minutes.
- The POSIX path, on which nothing is shared.
