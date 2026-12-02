# TOOL-aLoweredFloor-4 — the F1 probes: four runs outside a full pool, none reproducing the red

**Serves:** research TOOL-aLoweredFloor-4
**Made-by:** agent
**Caused-by:** TOOL-aLoweredFloor-4

Run by the main loop on node `a` on 2026-12-02. Each probe ran the spec's scratch copy of `tools/process-monitor/leak_shapes.py`, whose red line prints each spared process's reading. None printed a `spares` line, so F1 stays open and no option is picked.

| # | What ran | Result |
|---|---|---|
| 1 | cases `sibling-session`, `owner-alive`, `reused-owner-pid`, under 16 CPU hogs | ok, 3 breaks, 132 s |
| 2 | the whole `--check`, under 16 CPU hogs | red on timeouts only, no `spares` line |
| 3 | the three cases, no load, with a bar's `TMPDIR`, `TEMP`, `TMP` and `GATE_` variables set | ok, 3 breaks, 131 s |
| 4 | the three cases as a one-leg bar through `tools/run-gates/run-gates.sh` | ok, 3 breaks, 125 s |

The red it is measured against: the measurement session's bar `20261202T105051Z-330` printed `the broken copy spares` for the same three cases inside its pool, the fourth bar of four to do so.

What the four rule out: CPU load alone, the runner's environment alone, and the leg's place under the runner's process tree. What they do not test: the whole check inside a full pool, where the leg's 33 shapes and 14 cases run beside 233 other legs.

Probe 4 waited 7201 s in the turnstile queue, expired its bound and ran beside the measurement session's bar from 14:01:43Z for about two minutes. That bar's reading carries one extra leg over that window.

## The next rung

One full bar whose `leak shapes` row runs the scratch copy, so the red line names each spared process's reading from inside the pool. It needs a node no other bar holds.
