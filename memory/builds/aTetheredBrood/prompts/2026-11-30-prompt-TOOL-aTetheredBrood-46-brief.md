# Brief — TOOL-aTetheredBrood-46: the leak shapes leg waits to a deadline, so the full bar's load cannot red it

**Serves:** research TOOL-aTetheredBrood-46
**Caused-by:** TOOL-aTetheredBrood-44

## The prompt

The whole prompt is the record `2026-11-25-prompt-TOOL-aTetheredBrood-1-brief.md`; its passage this unit serves:

> - D5 The full bar is green and the work lands on origin/main via the lander, with the sha read back.

The ask it closes is TOOL-aTetheredBrood-44 in `BACKLOG.md`, whose accept clause binds this unit: the leg is green on two quiet runs in a row once each shape's census polls to a deadline instead of a fixed sleep.

## The brief

### Goal
`tools/process-monitor/leak_shapes.py --check` reds inside the full bar while each of its shapes is green alone. The leg stands in for fixed waits with sleeps, so a node loaded by the bar's own pool reads a shape before it has leaked, or before its verdict has settled. Replace each such wait with a poll to a deadline, so that the leg's verdict no longer depends on the node's load. Landing it flaky would red every later full bar on main, for every session.

### Evidence
The landing bar of run `20261130T115539Z-166224`, at `7da315031` (PINNED, node a, 2026-11-30, one run), red 7 shapes; the bar's own log is in the session scratchpad, and the verdict file is `.git/gate-verdict/259697d371bc6458ee957055c25c37321af68502.scoped`:

- `pipe-reader-exits`, `stop-bash-native-grandchild`, `monitor-pipeline`, `stop-script-bg`: "the shape leaked nothing, so it tests nothing".
- `timeout-msys-tree`, `timeout-native-grandchild`: "the call did not exit within 60 s".
- `agent-call-stopped`: "expected LEFTOVER, and read 38940 sleep.exe LIVE (3 a live ancestry to its owner)".

TOOL-aTetheredBrood-44 records the earlier counts: 8 red under load, 3 on one quiet run, 0 on the next (PINNED, TOOL-aTetheredBrood-44).

### Items
1. The settle after a row's end, `time.sleep(SETTLE_S)` then one `read_members` in `run_shape`: for a shape that leaks, poll until the leak shows or a deadline passes. Say what a shape that must leak nothing reads instead, since no poll proves an absence.
2. The fixed waits before a row's end in `run_row_end` (the `stop`, `kill-shell`, `kill-owner` and `kill-launcher` arms): wait until the shape's expected members exist, or a deadline passes, so a stop cannot land before the shape has started what it leaks.
3. `check_verdicts`, where the row's verdict is read once: re-read until the expected verdict or a deadline, as `agent-call-stopped` read LIVE before its owner's ancestry ended.
4. The two `timeout-*` shapes whose call did not exit within `CALL_BOUND_S`: find why under load, from the shape's own process tree. Raising the bound is not a fix this brief allows; if the evidence says the bound is wrong, the spec says so in an open question and the builder does not change it.
5. Every deadline a poll waits to is a named constant beside the others at the head of the file, and a poll that reaches its deadline reds the row with what it last read.

### Acceptance
- The leg is green on two quiet runs in a row on node a, each run alone (the accept clause of TOOL-aTetheredBrood-44).
- The leg is green on one run while the probe loads the node with its own fixtures, one CPU-bound process per core, which it starts and ends itself. That stands in for the bar's pool.
- Each poll's deadline-red case is seen: a copy with the awaited condition made unreachable reds the row with the poll's message.

### Gates
The spec-format check; the leak shapes leg and the process-monitor census selftest, run directly.

### Non-goals
- Any change to what a shape launches, or to the verdict it wants.
- `CALL_BOUND_S`, `TETHER_BOUND_S`, `RUN_WALL_S` and the leg's ceiling in `tools/gate-legs.json`.
- The runner, `tools/loop/position.py`, `tools/memory-tree/routed_commits.py`, `tools/hooks/scratch-guard.js`.
- TOOL-aTetheredBrood-45, a stopped background bar's tree.

### Limitations
C1 to C9 of the build's prompt: no process ended but the leg's own fixtures, and no leftover. Under C8 no leg run while another session's bar or lander runs on node a. A figure with a unit carries PINNED or DERIVED on its line.

### Reuse
`check_launched`'s poll to `READY_BOUND_S`, and the survivor loop at the end of `run_shape`, which already polls `read_members` to the shape's bound.
