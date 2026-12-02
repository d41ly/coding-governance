# TOOL-aLoweredFloor-4 — acceptance ledger

**Serves:** journal TOOL-aLoweredFloor-4
**Caused-by:** TOOL-aLoweredFloor-4

No merge bar, no self-test suite, no pass leg and no `--selftest` ran in this pass, and no live
fixture was started. The criteria were observed on node a by the spec's own probes, written as
script files under the session scratchpad and run from the worktree root. The old side of AC1 is
`tools/process-monitor/leak_shapes.py` at `19c8fbf6`, blob `dad16624`, written out with `git show`.
AC5, AC6 and AC7 start live fixtures, which the spec gives to the main loop, so each is owed below.

**Evidences:** TOOL-aLoweredFloor-4
- AC1 — `1 1 0` — the probe printed that line and exited 0. Over the base blob it printed `0 0 0`
  and exited 1.
- AC2 — `members-only limits` — the criterion's command printed `members-only limits`, a TAB and
  `ok: 2 process(es) listed`, and exited 0.
- AC3 — `RED: expected this process and the helper` — `cut 'if r["winpid"] in inside]' ']' arm`
  printed `members-only limits`, a TAB and `RED: expected this process and the helper, and read`
  followed by the whole table's pids, and exited 1. The anchor stood once in the file.
- AC4 — `7 listed` — the probe exited 0 and printed the one line below.
- AC5 — `RED: the broken copy spares` — OWED to the main loop: the cut starts one live case.
- AC6 — `under-stub exit` — OWED to the main loop: both runs start live fixtures, the first at
  `19c8fbf6`, the commit before this unit's, and the second at this unit's commit. Both outputs are
  appended here by the close.
- AC7 — `leak-shapes: ok` — OWED to the main loop: the leg's own command, run alone.
- AC8 — `grep -c` — each grep of `memory/map/generated/symbols.json` printed `1`, for
  `"id": "check_members_only"` and for `"id": "render_spared"`.
- arm — the `members-only` row of `check_members_only` was seen red by AC3's cut and green by AC2
  in this pass, each by a direct call of the function. Its seen-red line is the close's to record.
- also — the helper's handoff to `tether.py` was probed with no fixture: `MEMBERS_ONLY + MODULE`
  handed the kit, this process's pid, the kit's `tether.py` and `--help` printed tether's usage and
  exited 0. `READING` compiles. Neither source ran against a fixture's registry here, so AC5 is
  the first run of `READING` over a live row.

## AC4's line

```
7 listed, the dry run says None, the broken copy reads python.exe UNSURE (step 2 process 2 above it is UNSURE) source windows, the healthy copy reads LIVE (3 a live ancestry to its owner); above it 2 reads bash.exe UNSURE (8a stub) source unread
```

## The three cases under a native parent, before and after

Owed to the main loop: AC6's probe at `19c8fbf6` and at this unit's commit. Both outputs are
appended here by the close.

## The leg run alone

Owed to the main loop: AC7's output is appended here by the close.
