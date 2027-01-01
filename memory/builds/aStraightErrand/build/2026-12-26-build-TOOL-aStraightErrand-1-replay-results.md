# TOOL-aStraightErrand-1 — what the replays showed

**Serves:** research TOOL-aStraightErrand-1
**Caused-by:** TOOL-aStraightErrand-1

kind: research-return

Every figure is PINNED, measured on node a on 2026-12-26 over 27 counted runs of `gov-builder`. The protocol beside this record names the
arms and what makes each lose, and was committed before each round. Four pilot runs were stopped for a fault of the setup and count nowhere.

## The answer

The arm `closing` wins. One command closes the pass, and the builder is told to do nothing of it by hand, never to poll it and to return on
its answer. Against the unchanged work order, over three runs a side on each of two tasks:

| | base | closing | change |
|---|---|---|---|
| Tool calls a run | 35.0 | 22.5 | 36% fewer |
| Calls on checks, records and the commit | 12.5 | 3.8 | 69% fewer |
| Wall a run | 916 s | 826 s | 10% less (PINNED) |
| Output tokens a run | 21,100 | 16,600 | 21% fewer |
| Cached tokens read a run | 1.45 M | 1.09 M | 25% fewer |
| Grade | full on 6 of 6 | full on 6 of 6 | none |

The shipped form gains less, about half of that in calls: the last section has its four runs.

On each task the worst `closing` run made fewer calls than the best base run. The wall falls less than the calls, because 240 to 270 s of (PINNED)
every run is the commit hooks, which no arm changes.

## Every run

Each cell lists the runs of that arm. T7 is graded over 9 points and T2 over 13, and every one of the 27 runs got all of them.

| Task, arm | Wall, s | Calls | Calls on the paperwork | Output, thousand tokens |
|---|---|---|---|---|
| T7 base | 838, 914, 1023 | 39, 31, 31 | 19, 11, 12 | 23.3, 19.2, 19.5 |
| T7 closing | 847, 796, 726 | 22, 28, 25 | 6, 5, 6 | 15.7, 17.5, 18.2 |
| T7 both | 641, 896 | 34, 29 | 9, 8 | 19.8, 16.3 |
| T7 recipe | 584, 910 | 24, 23 | 6, 6 | 14.8, 15.4 |
| T7 finish | 1257, 789 | 44, 30 | 9, 6 | 24.6, 17.0 |
| T7 content | 901 | 32 | 16 | 19.1 |
| T7 item | 817 | 28 | 12 | 19.9 |
| T2 base | 958, 822, 942 | 38, 31, 40 | 9, 13, 11 | 19.8, 20.4, 24.1 |
| T2 closing | 907, 881, 802 | 29, 16, 15 | 2, 2, 2 | 19.2, 15.3, 13.6 |
| T2 both | 884, 843 | 24, 51 | 7, 7 | 20.2, 23.6 |
| T2 recipe | 713, 889 | 45, 55 | 9, 13 | 23.1, 24.7 |
| T2 finish | 766, 1089 | 38, 50 | 4, 9 | 24.4, 29.2 |
| T2 content | 783 | 36 | 16 | 25.4 |

## Why the others were not taken

- **item** is undecided, not beaten. Its one run on T7 was just below base in calls and in wall. On T2 it could not run: with the item named
  the renderer still left the `code` slot empty, `code_record.py exited 2`. It was not carried further, because reading code is a small
  share of a builder's wall and the slot holds names and ranges, no code.
- **content** met its own rule, fewer reads before the first edit, and moved nothing after it: its paperwork was as large as base's.
- **recipe** won T7 and lost T2, where the spec asks for an acceptance ledger and the recipe did not say how one is written.
- **finish** lost by its own rule on both tasks. The command did the paperwork, and the agents spent what it saved on polling it and on
  looking the commit over. That is what the second round's two rules answer.
- **both** lost on T2 for the same reason.

## What the runs taught about the harness

- Claude Code moves a sub-agent's command to the background after 180 s, whatever timeout it asks for. The commit hooks run longer than that (PINNED)
  on this node.
- An agent spawned by the session is woken when that command ends, and all six `closing` runs finished that way. An agent inside a
  `Workflow` is not: of 183 such builders since 16 December, none got a turn after ending one. So the shipped command must let the agent run
  the same line again, join the run in flight and wait below the 180 s, and must not tell it to end its turn. (PINNED)

## What this does not show

- Two tasks, one model, one machine under load from other sessions. A task that fights the hooks was not replayed.
- The grade reads the result, not the reasoning. After the first eight runs the grader knew the arms, though each point is a probe's answer.
- The replayed agents held the builder's old role text, with the new rules in the work order winning over it. The shipped form puts them in
  the role text itself.
- Every run ended with one more turn, since the return check looks its commit up in this repository and a replay's is elsewhere. That
  cost is the same for every arm.

## The third round, of the shipped form

Four more runs replayed what ships: `close_pass.py`, `ratchet.py` and the builder's own role text. The figures are PINNED, measured on
node a on 2026-12-26 against the six base runs above. Every run was graded full, and none lost by the rule written before the round.

| Task, arm | Wall, s | Calls | Calls on the paperwork | Output, thousand tokens |
|---|---|---|---|---|
| T7 shipped | 806, 923 | 24, 33 | 5, 8 | 15.6, 19.9 |
| T2 shipped | 891, 881 | 26, 35 | 5, 9 | 19.6, 22.4 |

| | base | shipped | change |
|---|---|---|---|
| Tool calls a run | 35.0 | 29.5 | 16% fewer |
| Calls on checks, records and the commit | 12.5 | 6.8 | 46% fewer |
| Wall a run | 916 s | 875 s | 4% less (PINNED) |
| Output tokens a run | 21,100 | 19,400 | 8% fewer |
| Cached tokens read a run | 1.45 M | 1.68 M | 16% more |
| Grade | full on 6 of 6 | full on 4 of 4 | none |

- The shipped form gains about half of what the prototype gained in calls, and four runs do not prove a gain in wall.
- In the two slower runs, read call by call, no call learned a procedure or copied an old record. The close was the pass file and two
  or three calls of one command, 270 to 350 s of which the hooks take most. (PINNED)
- What those two runs spent instead was on their own probes: a probe past 180 s (PINNED) went to the background and was asked after up to ten
  times. That is the job, slowed by the loaded machine, and nothing here changes it. (PINNED)
