# TOOL-aLoweredFloor-4 — the F1 probes: four runs outside a full pool, none reproducing the red

**Serves:** research TOOL-aLoweredFloor-4
**Made-by:** agent
**Caused-by:** TOOL-aLoweredFloor-4

Run by the main loop on node `a` on 2026-12-02. Each probe ran the spec's scratch copy of `tools/process-monitor/leak_shapes.py`, whose red line prints each spared process's reading. None printed a `spares` line, so F1 stays open and no option is picked.

| # | What ran | Result |
|---|---|---|
| 1 | cases `sibling-session`, `owner-alive`, `reused-owner-pid`, under 16 CPU hogs | ok, 3 breaks, 132 s (PINNED) |
| 2 | the whole `--check`, under 16 CPU hogs | red on timeouts only, no `spares` line |
| 3 | the three cases, no load, with a bar's `TMPDIR`, `TEMP`, `TMP` and `GATE_` variables set | ok, 3 breaks, 131 s (PINNED) |
| 4 | the three cases as a one-leg bar through `tools/run-gates/run-gates.sh` | ok, 3 breaks, 125 s (PINNED) |

The red it is measured against: the measurement session's bar `20261202T105051Z-330` printed `the broken copy spares` for the same three cases inside its pool, the fourth bar of four to do so.

What the four rule out: CPU load alone, the runner's environment alone, and the leg's place under the runner's process tree. What they do not test: the whole check inside a full pool, where the leg's 33 shapes and 14 cases run beside 233 other legs.

Probe 4 waited 7201 s (PINNED) in the turnstile queue, expired its bound and ran beside the measurement session's bar from 14:01:43Z for about two minutes. That bar's reading carries one extra leg over that window.

## The red reproduced, and its cause

| # | What ran | Result |
|---|---|---|
| 5 | the whole `--check` as the `leak shapes` row of a 234-leg bar started by `tools/run-gates/run-gates.sh` | ok, 14 breaks, 0 red, 324 s (PINNED) |
| 6 | the three cases as a one-leg bar started by `tools/run-gates/profile_bar.py` | red, all three cases, `the broken copy spares`, 37 s (PINNED) |
| 7 | probe 6 again, with the process step 2 names described | red, all three cases, 52 s (PINNED) |

Probe 5's bar was stopped by the main loop once the leg had printed its line, so that bar has no verdict.

Probe 6, one case of three, the others alike:

```
case reused-owner-pid	RED: the broken copy spares 37192 listed: broken copy UNSURE (step 2 process 29904 above it is UNSURE) source windows, healthy copy LIVE (3 a live ancestry to its owner) of 1 protected
```

Probe 7, the same line in each of the three cases:

```
ABOVE 35996 broken ['UNSURE', "8a no reader's answer for its environment could be taken", 'unread'] healthy ('UNSURE', "8a no reader's answer for its environment could be taken") row {'winpid': '35996', 'win_ppid': '23676', 'image': 'bash.exe', 'start': '134407181251182620', 'msys_pid': 'None'}
```

The reading: the red follows the launcher and not the pool. The profiler is a native program, and the `bash.exe` it starts the runner through has no readable environment and no msys pid, so `tools/process-monitor/owner.py` gives it `UNSURE` by rule 8a under both copies. Under the broken copy the protected processes fall to `LEFTOVER` and closing step 2 holds each one `UNSURE` because that process is above it. That is F1's option (c), and the rule is step 2.

What this does not say: why a bar started from a shell, which also has a launcher stub above it, does not meet the same hold. The spec's revision owes that.
