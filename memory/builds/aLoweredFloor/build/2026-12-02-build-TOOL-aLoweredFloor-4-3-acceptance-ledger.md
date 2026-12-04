# TOOL-aLoweredFloor-4 — the main loop's observations of AC5, AC6 and AC7

**Serves:** journal TOOL-aLoweredFloor-4
**Caused-by:** TOOL-aLoweredFloor-4

Run by the main loop on node a on 2026-12-02, each from a worktree root. AC6's first run was taken in a second worktree at `4f234f56b`, whose `tools/process-monitor/leak_shapes.py` is the blob `dad16624` the unit replaced. The other runs were taken at `45cc1f586`, which holds the unit's commit `8099c9bab`. Another session's bar may have been running on the node; no load was recorded.

**Evidences:** TOOL-aLoweredFloor-4
- AC5 — `RED: the broken copy spares` — the cut that breaks nothing reds the case over the limited table, with both copies' readings, and exits 1. Output below.
- AC6 — `under-stub exit` — before the unit the three cases red and the probe prints `under-stub exit 1`; after it they read `ok`, the last line reads `3 case(s), 3 break(s)` and the probe prints `under-stub exit 0`. Both outputs below.
- AC7 — `leak-shapes: ok` — the leg's own command run alone exits 0, prints the `members-only limits` row `ok`, and ends `14 case(s), 14 break(s)` and `0 red`. Its case, truth and closing lines are below.

## AC6, before

```
owned-scratch: sweeping the scratch of a dead suite (pid 38600): C:\Temp\gate-work.lpvwmad5
case reused-owner-pid	protected 53224, control 41352
case owner-alive	protected 42248 52228 52440 52464 53236, control 51024
case sibling-session	protected 37912 44272 48224 52580 52904, control 42268
case reused-owner-pid	RED: the broken copy spares [53224]
case owner-alive	RED: the broken copy spares [42248, 52228, 52440, 52464, 53236]
case sibling-session	RED: the broken copy spares [37912, 44272, 48224, 52580, 52904]
leak-shapes: RED · 0 shape(s) run, 0 not of this host · 3 case(s), 0 break(s) · 0 truth case(s) · 0 file(s), 0 construct line(s) scanned · 3 red, 0 not exercised · 20 s
under-stub exit 1
```

## AC6, after

```
case reused-owner-pid	protected 52120, control 52460
case owner-alive	protected 43712 44464 49984 52732 52864, control 52924
case sibling-session	protected 47804 50580 51020 52232 53656, control 52516
case reused-owner-pid	break of the choice of a record by creation time: the broken copy named the protected process 52120 with the reason dry run, and ended nothing
case sibling-session	break of the ALIVE answer of derive_owner_state: the broken copy named the protected process 47804 50580 51020 52232 53656 with the reason dry run, and ended nothing
case owner-alive	break of the owner state the row reads: the broken copy named the protected process 43712 44464 49984 52732 52864 with the reason dry run, and ended nothing
case reused-owner-pid	the protected process is alive past 120 s, the control was ended, 1 ended in all
case reused-owner-pid	ok
case sibling-session	the protected process is alive past 120 s, the control was ended, 1 ended in all
case sibling-session	ok
case owner-alive	the protected process is alive past 120 s, the control was ended, 1 ended in all
case owner-alive	ok
leak-shapes: ok · 0 shape(s) run, 0 not of this host · 3 case(s), 3 break(s) · 0 truth case(s) · 0 file(s), 0 construct line(s) scanned · 0 red, 0 not exercised · 137 s
under-stub exit 0
```

## AC5

```
case reused-owner-pid	protected 50464, control 53292
case reused-owner-pid	RED: the broken copy spares 50464 listed, the dry run says None, the broken copy reads python.exe LIVE (3 a live ancestry to its owner) source windows, the healthy copy reads LIVE (3 a live ancestry to its owner)
leak-shapes: RED · 0 shape(s) run, 0 not of this host · 1 case(s), 0 break(s) · 0 truth case(s) · 0 file(s), 0 construct line(s) scanned · 1 red, 0 not exercised · 20 s
```

## AC7

```
members-only limits	ok: 2 process(es) listed
truth conf-unreadable	ok
truth blind-source	ok
truth planted-counts	ok
truth heartbeat-missing	ok
case sibling-session	ok
case live-background-call	ok
case owner-alive	ok
case other-repository	ok
case unregistered-session	ok
case older-live-call	ok
case outside-roots	ok
case reused-target-pid	ok
case graphical-program	ok
case kept-name	ok
case listener	ok
case nohup-live-session	ok
case kept-descendant	ok
case reused-owner-pid	ok
leak-shapes: ok · 33 shape(s) run, 2 not of this host · 14 case(s), 14 break(s) · 4 truth case(s) · 436 file(s), 407 construct line(s) scanned · 0 red, 0 not exercised · 292 s
```

## What these do not show

The leg inside a bar started by `tools/run-gates/profile_bar.py`. AC6's start is the spec's scaffold. The closing bar is that observation.
