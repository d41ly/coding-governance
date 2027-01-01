# TOOL-aStraightErrand-1 — the replay protocol, written before any run

**Serves:** research TOOL-aStraightErrand-1
**Caused-by:** TOOL-aStraightErrand-1

kind: research-return

## The question

Which change to the work order a builder is handed makes it spend less on finding its task again and on governance chores,
with the same work done?

## The replay

A finished unit is built again. Each run gets a scratch clone of this repository at the commit before the unit was built, with
a scratch remote, the hooks on and a card that routes the unit. The run is a `gov-builder` sub-agent of this session. Its own
handoff is this record plus a replay sheet, and the sheet names the clone and the work order file inside it. That inner file is
the only thing that differs between the arms. No run writes outside its clone and its scratch folder, and none pushes.

What a replaying builder does: read the inner work order from its `## Task` line to its end, then do exactly what it says, in
the clone. Every path in it is relative to the clone. Where its `### closing the pass` block differs from the builder's own
role text on checks, records or the commit, the block wins. The return is the inner order's return.

| Task | Unit | Base | Why it was picked |
|---|---|---|---|
| T7 | `TOOL-aSingleRefusal-7` | `b5f4a5b6e1` | shell, 15 product lines, and its spec holds the new function whole |
| T2 | `TOOL-dTaggedLuggage-1` | `a0e3134caf` | Python, about 100 product lines, with an acceptance ledger to write |

## The arms, and what makes each lose

| Arm | What the inner work order holds | It loses if |
|---|---|---|
| base | the work order the unit's own builder was handed | it is the bar, not a candidate |
| item | base, with the `code` and `legacy` slots as `--item item.build.unit-pass` fills them | its calls or its wall are not below base on both tasks |
| content | base, with the spec's text and the named definitions' text in place of their paths | its reads before the first edit are not below base on both tasks |
| recipe | base, with the exact closing commands of this unit and the order to run no other | its calls after the first edit are not below base on both tasks |
| finish | base, with one command that writes the records, runs the checks and commits | as recipe, or a fault the hooks would have caught lands |
| both | content and finish | it is not below the better of the two on both tasks |

Any arm loses if its result is graded worse than base on either task. A difference counts only where the repeats agree on its
sign. After one run of every arm on T7 a clear loser is dropped and is not repeated.

## What is measured

From the sub-agent's own transcript: wall from its first to its last record, tool calls, calls and characters read before the
first product edit, calls after the last product edit, output tokens, and the share of wall by the classes of the diagnosis.
The wall that the harness, the inner order's read and this record cost is the same for every arm.

## How a result is graded

Without looking at the arm: the commit exists and carries its trailers; the diff touches only what the spec names plus the
generated files; each acceptance criterion that a probe can observe is observed by the grader's own probe; and the records it
owes parse. One point each, and the points are compared, never the prose.

## Changed after a pilot, before any counted run

Four pilot runs were stopped and are not counted. Each worked in the primary tree of its clone, where the branch guard of the commit
hook refuses a feature branch, so every arm lost its time to the same fault of the setup. Each run now has a linked worktree of one
clone per task, which is what a real builder has. The runs draw their worktree from a queue in a shuffled order under a number, and
the key that names the arm is not opened until a run is graded. The closing command of `finish` and `both` was run once by hand on the
landed change of T7 first, to show that it works.

## The second round, written after the first was graded and before any run of it

The first round removed the paperwork and not the time. The agents of `finish` polled the closing command while the commit hooks ran,
and looked the commit over once it had landed. So one arm is added.

| Arm | What the inner work order holds | It loses if |
|---|---|---|
| closing | `finish`, plus the acceptance ledger in the same command, and two rules: never poll it, and return on `committed` | over all its runs and all the base runs, its mean calls or its mean wall is not below base on both tasks, or a run is graded worse |

Three runs of it on each task, and one more of base on each, so each side of the comparison has three. The key was printed by a tool
in the middle of the first round, so from there on the grader was not blind. Every point of the grade is a probe's own answer.

## The third round, of the shipped form, written before any run of it

The shipped command joins a run in flight where the tested prototype told the agent to end its turn, and it does more: it renders the
map and grades more faults. So the shipped program, `ratchet.py` beside it and the shipped bullets of the role text are replayed as the
arm `shipped`, two runs on each task, against the six base runs already counted.

It loses if its mean calls or its mean wall over a task is not below that task's base, or a run is graded worse.
