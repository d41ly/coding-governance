# TOOL-aLeashedReaper-3 — acceptance ledger

**Serves:** log TOOL-aLeashedReaper-3
**Caused-by:** TOOL-aLeashedReaper-3

Every observation is the driver's, of 2026-12-24 on node a, with probes over a copy of the committed kit. The old kit is the one at
d73dd9016c. Every watcher and every process in them was one the probe started, in a scratch repository.

| Watchers | Old: shells per tick | New: shells per tick | Old: cores | New: cores |
|---|---|---|---|---|
| 1 | 1.0 | 1.5 | 0.23 | 0.23 (PINNED 2026-12-24) |
| 5 | 4.7 | 1.5 | 0.96 | 0.30 (PINNED 2026-12-24) |
| 15 | 14.7 | 1.5 | 3.24 | 0.35 (PINNED 2026-12-24) |

A shell that a hangup ended is counted there, and in each new run two were (PINNED 2026-12-24). The read then goes on in a second shell.

**Evidences:** TOOL-aLeashedReaper-3
- AC1 — `bench.py` — over whole runs of 100 s (PINNED 2026-12-24) the new kit took 5, 8 and 9 whole scans with 1, 5 and 15 watchers, the old one 5, 24
  and 71 (PINNED 2026-12-24). No watcher was blind in any of the six runs.
- AC2 — `live.py` — the same three processes were ended over both kits: the shell of the ended owner, its child and the `sleep`. That took
  62 s over the old kit and 49 s over the new one, under the bound of 120 s (PINNED 2026-12-24). The four shells of living owners stayed.
- AC3 — `cases.py` — printed `all pass`, and `mutate.py` took out 12 guards one at a time, each of which failed its own case.
- AC4 — `run_tick` — the probe printed `all pass`; the monotonic stamp, the clock read before the wait, the clock read after an own scan
  and each clock alone failed their cases.
- AC5 — `run_tick` — a borrowed scan left the record of another gone owner and an own scan removed it. A last tick called no `share`,
  exited 0 and removed its record and heartbeat. Cutting `and own`, and letting the last tick borrow, failed their cases.
- AC6 — `git diff --exit-code` — printed nothing and exited 0 over the leak check, the conf and its template. `read_identities` with no
  `scan` answered the same over both kits.
- AC7 — `grep -c` — `scan.json` is in the header of `tether.py` and in the kit README, and the help page says that the watchers share one
  scan.

What this does not check:

- The two new arms of `tools/process-monitor/selftest.py` were compiled and never run. The suite starts only on the owner's typed opt-in.
- One run at full machine load ended nothing within 150 s (PINNED 2026-12-24): the watcher's own read before the end found the leftover
  `changed` three times. In the same minutes Git Bash reads passed their limit of 20 s (PINNED 2026-12-24), so that read was most likely
  blind. That the old kit does the same there was not measured in those minutes.
- The POSIX path, on which nothing is shared.
