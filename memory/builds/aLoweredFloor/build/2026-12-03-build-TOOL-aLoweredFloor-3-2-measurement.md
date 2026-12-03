# aLoweredFloor — the closing measurement: two push-shaped bars through the profiler

**Serves:** journal TOOL-aLoweredFloor-3 TOOL-aLoweredFloor-4 TOOL-aLoweredFloor-5 TOOL-aLoweredFloor-6 TOOL-aLoweredFloor-7
**Caused-by:** TOOL-aLoweredFloor-3

Each bar was run by the main loop on node a as `python tools/run-gates/profile_bar.py`, self-tests held, on a clean tree. Every figure below is PINNED from the profiler's own record in the worktree's `gate-profile.jsonl`, or from the leg log it names.

## The first bar, at `82cc5a2e3`, run `82cc5a2e-20261202T235648Z-w8`

It earned the ledger rows a later bar can reuse. No reuse mode was asked for.

| Reading | This bar | aDietedBar's baseline |
|---|---|---|
| wall | 2295.1 s (PINNED) | 1684.6 s (PINNED, aDietedBar's measurement record) |
| longest leg | `govkit acceptance matrix`, 2173.5 s (PINNED) | the same leg, 1587.8 s (PINNED, aDietedBar's leg table) |
| regime | floor-bound | floor-bound |
| legs | 126 executed, 2 skipped, 106 held, 19 failed (PINNED) | — |

The node was not quiet: the processor read 52 % (PINNED, `Win32_Processor.LoadPercentage` at the start) with two other sessions working, and no other bar held the turnstile. The wall is slower than the baseline because the matrix leg ran slower, and this branch does not carry the design session's fix for it.

What fired, read from the run's own output:

- **Unit 6, the scope skip.** `positional (the citation check alone)` and `memory hygiene (the pass checks)` each read `skip`, while their parents `tags (the resolver's checks)` and `memory hygiene` executed. 2 legs skipped (PINNED).
- **Unit 4, `leak shapes`.** The leg read `ok` in a bar the profiler started: `14 case(s), 14 break(s)`, `0 red`, 229 s (PINNED), with the `members-only limits` row `ok`. It was red in every earlier bar the profiler started.
- **Unit 5, `spawn budget`.** The counter measured its `check-unattended` row at 834 forks against a ceiling of 809 (PINNED) and the leg read red. Before the unit it read 0 forks for that row.
- **Units 3 and 7, verdict reuse.** Nothing fired, and nothing could: no reuse mode was asked for, and the ledger held no full row under the new key scheme.

The 19 red legs are listed in the profiler's record. Those carrying a row of this build are in the wrap-up's open items.
