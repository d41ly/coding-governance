# TOOL-aTetheredBrood-46 — acceptance ledger

**Serves:** journal TOOL-aTetheredBrood-46
**Caused-by:** TOOL-aTetheredBrood-46

The main loop observed every probe at the close, on node a, 2026-11-30, at `220cf5f4e`, with no other
session's bar or lander running. The node was not idle: one of the owner's programs held about three
cores, and other sessions' commit hooks came and went. The cut probes ran the spec's `cut` helper,
which wrote `leak_shapes_cut.py` beside the original and removed it; no copy is left.

**Evidences:** TOOL-aTetheredBrood-46
- AC1 — the builder's probe at `220cf5f4e` printed `False [] []` and exited 0, and it printed the function's name and exited 1 before the change.
- AC2 — `stop-native-child` read `RED: the shape started nothing but a shell within 30 s; it last read 2096 bash.exe <- 12024, …` and exited 1.
- AC3 — `amp-msys` read `RED: the shape leaked nothing, so it tests nothing within 30 s; it last read 13500 sleep.exe <- 25076` and exited 1.
- AC4 — `wait-replacement` read `RED: the shape's members did not end within 30 s; it last read no member` and exited 1.
- AC5 — `amp-msys` read `RED: the verdicts did not settle within 30 s; it last read expected KEPT, and read 37644 sleep.exe LEFTOVER …` and exited 1.
- AC6 — `timeout-msys-tree` read `RED: the call did not exit within 1 s; it last read 4588 sleep.exe <- 20400, …, 28224 timeout.exe <- 29280, …` and exited 1.
- AC7 — the copy read `SETTLE_BOUND_S 40 is not under the fixtures' PROCMON_OWNER_GRACE_S 40` and exited 1.
- AC8 — the seven shapes alone: the five non-timeout shapes read `ok`, each with a `started` line naming an image that is not a shell. `timeout-msys-tree` and `timeout-native-grandchild` were red with their tree left past 30 s, which is TOOL-aTetheredBrood-48. Exit 1.
- AC9 — NOT RUN. Two quiet runs were already red, and loading every core of a node the owner was using broke C8. The owner chose to hold the leg and land (TOOL-aTetheredBrood-47).
- AC10 — `gen_map.py --check` exited 0 at `220cf5f4e`, with a `read_until` row under `tools/process-monitor/leak_shapes.py`.
- AC11 — `other-repository` read `RED: the case planted nothing to protect within 30 s; it last read 26192 python.exe <- 23228` and exited 1.
- AC12 — `outside-roots` read `RED: the healthy dry run did not settle within 30 s; it last read the control as 'dry run', …` and exited 1.
- AC13 — `heartbeat-missing` read `RED: the second watcher did not end within 30 s; it last read False`, the other three truth lines read `ok`, and it exited 1.
- gate — `leak shapes (every leftover ends within its bound)` was red on both quiet runs: 2 red of 51 rows in 536 s, then 3 red in 367 s (PINNED, node a, 2026-11-30). None of the five red rows is a row this unit changed. TOOL-aTetheredBrood-48 has the timeout shapes, -49 `live-background-call` and -50 `planted-counts`. TOOL-aTetheredBrood-44's accept clause is NOT MET, so it stays OPEN. TOOL-aTetheredBrood-47 holds the leg.
- diagnosis — the pre-46 file was green on the two timeout shapes in one run, and the new file was green on them in 5 runs, alone and as a pair. A red row needs its tree to outlive 30 s, where the old code redded it at 4 s. So the new waits are the more tolerant of the two, and the reds are the platform's lost signal (F2 of the spec).
- gate — `process-monitor census selftest`, `recall floor` and `recall floor arms` are owed at VERIFYING, where the gate guard lets the bar run them.
- builder's notes, carried — the `leaked %d … not as expected` print in `run_shape` can no longer say `not as expected`, because both of its arms red first (guard-above-a-fold). The nohup case's `planted` repeats `check_shell`'s stem normalization (two-answers-to-one-question). Neither moves a verdict.
