# the item boundary's position read on node d, at BASE 8eb20618 and at the tip

**Serves:** research KICK-dReboundCard-4
**Made-by:** lease-dReboundCard
**Caused-by:** KICK-dReboundCard-4

Node d of `tools/playbook/fleet.toml` (user `d41ly`), host `COMPEETO`, Windows 11 with Git Bash, over
this repository's build `dReboundCard`. Every figure is a wall time from bash's `time`, measured
2026-12-14. `CARD_BOUNDARY_BOUND`'s 60 s (PINNED) default in `skills/session-kickoff/manifest-check.sh` is
sized from this record: about 2.4 times the slowest read below, 24.6 s.

## At BASE 8eb20618

Source: the spec brief `2026-12-14-prompt-KICK-dReboundCard-1-spec-brief`, which PINNED these
figures from the orientation's runs.

| Command | Wall |
|---|---|
| `time python tools/loop/position.py dReboundCard --boundary <pointer>`, four runs | 16.0, 20.0, 20.0 and 24.6 s |
| `time python tools/loop/position.py dReboundCard --json` | 17.0 s |
| the same `--json` read under Python's cProfile | 16.3 s, 12.6 s of it `read_handover` |
| `time bash tools/unattended/unattended.sh --plan <slug>` alone | 14.1 s |
| `time bash tools/unattended/unattended.sh --version` | 0.5 s |

`read_handover` runs the driver's `--plan` whenever `GOV_POSITION_STATES` is unset, so the driver
is most of the read. `run_item_boundary` bounded the read by `CARD_POSITION_BOUND`, 10 s (PINNED), and the
verb, `bash skills/session-kickoff/manifest-check.sh --card --boundary --build dReboundCard
--session <sid>`, printed at BASE:

```
boundary — skipped: the position read did not answer within 10s
```

## At the tip

Measured in the run's worktree at HEAD `baed25f1` with KICK-dReboundCard-4's working change, the
read now under `CARD_BOUNDARY_BOUND`, 60 s (PINNED).

| Command | Wall |
|---|---|
| `time python tools/loop/position.py dReboundCard --boundary none`, three runs | 19.4, 20.7 and 18.3 s |
| `time bash skills/session-kickoff/manifest-check.sh --card --boundary --build dReboundCard --session <sid>`, `<sid>` the run's main session | 77.6 s, exit 0 |

The verb's first line:

```
boundary — none → item.build.base@KICK-dReboundCard-4#d227f12e
```

The verb's 77.6 s is the boundary read and what a crossing runs after it under `card.pointers`
`every-item`: the build card's publish to its remote ref, and the mail notice and interrupt reads.
The read itself stays within its bound; the verb runs detached from the scratch guard, so no session
waits on it. A follow, under the loop kit's own 120 s (PINNED, tools/loop/loop_transition.py@074dc48b:1298) bound on its `--card --follow` run, takes the
same read.

## What this does not measure

- Another node: every figure is node d's.
- A build with more units: `dReboundCard` holds four, and the driver's `--plan` spends per-ask
  subshells, as the ask TOOL-dReboundCard-1 traces, so a build with more asks may read slower.
- A warm or cold disk cache told apart: no run cleared or primed the cache, so the spread between
  runs is not attributed.
