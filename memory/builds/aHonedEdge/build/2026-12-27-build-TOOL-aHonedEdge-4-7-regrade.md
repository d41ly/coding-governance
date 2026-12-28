# TOOL-aHonedEdge-4 — what the rendered result does not say

**Serves:** log TOOL-aHonedEdge-4
**Caused-by:** TOOL-aHonedEdge-7

`6-result.md` is rendered from the raw files. This record holds the three facts that no raw file carries. The figures
are PINNED on 2026-12-27, node a.

## One commit was graded twice, and the grader was repaired between

The grading met a defect of `tools/improve/prove.py`: a run left a folder in a copy's git folder, and a later command
that lists that folder then read as changed. TOOL-aHonedEdge-7 is the repair. The rule for the verdicts was committed
as `0693d4905c`, with no commit of look 2-plain graded: each commit refused for a difference in output, exit or
leftover files is graded again, and every other verdict stands.

One commit fell under it, `af2c9c4015` of look 2-aimed:

| Grading | Kept | Reason |
|---|---|---|
| first, grader at `60be8319e1` | no | stdout line 92 of `tools/memory-tree/record_kinds.py --check` differs: the entry `history-verdicts` |
| second, grader at `1947d16e13` | no | no speed, count or size is better |

So the count of kept commits is the same either way. Looks 1-aimed and 1-plain and the other six commits of 2-aimed
were graded before the repair. Looks 2-plain, 3-aimed and 3-plain were graded after it.

## What the token figure hides

- Per kept change the aimed look is cheaper over the three builds and on two of them. On the third, dEarlyVerdict, the
  plain look is: 9795237 tokens for 4 kept commits against 9646283 for 3, PINNED.
- Look 2-plain alone spent 30250433 tokens, PINNED, more than the three aimed looks together.
- Three commits of look 1-plain were not judged: the one command of their file ran past the 300 s, PINNED, that an old
  run may take. With all three kept the plain look would stand at 17 kept commits, PINNED, and the aimed look would
  still be cheaper.

## Two things the sessions found about gov

- A role agent reached a gate through a shell function. TOOL-aHonedEdge-6 asks for the repair.
- The aim offers a file whose command runs and may still answer alike whatever changes. TOOL-aHonedEdge-9 asks for the
  repair: three of the ten dropped commits of the aimed looks, PINNED, stand on such a command.
