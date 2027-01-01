# Spec brief — TOOL-aHonedEdge-7: the grader leaves no folder behind in a copy's git folder

**Serves:** research TOOL-aHonedEdge-7
**Caused-by:** TOOL-aHonedEdge-4

## What it is

A defect of `tools/improve/prove.py`, met while it graded the trial of TOOL-aHonedEdge-4 on 2026-12-27. A Tier-1
micro-spec: one fault, one repair, one arm.

`run_command` deletes each file that a command left in the copy's `.git`, and leaves the folders that held them. The
next command in that copy then finds an empty folder that the other copy may not have. In look 2-aimed the command
`tools/memory-tree/gen_build_index.py --check-format` had left `.git/history-verdicts/v1/`. The old side of
`tools/memory-tree/record_kinds.py --check` had been read before that and is kept for the bench. The new side was read
after it, and that command lists the entries of the git folder. So commit `af2c9c4015` was refused with "stdout line
92" as a change of output, and the commit had changed nothing there.

## What it has to do

1. After a run, a copy's `.git` holds the folders it held before the run and no other. `objects` stays outside, as it
   is in `scan_copy`: the runs may add objects, and the walk skips them.
2. What a reading reports as left behind does not change: files are named as before, and an empty folder is not named.
3. One arm in `tools/improve/selftest.py`: a planted command that writes a file in a new folder of the git folder, then
   in the same bench a planted command that prints the entries of the git folder. With the repair the second is the
   same on both sides; without it the second is refused.

## The rule for the trial, set before the plain look of that build was graded

Written down at 2026-12-27 17:28, with 18 commits graded, PINNED at that minute, and no commit of look 2-plain among them. The trial's
grading is stopped when the repair has landed. Every commit of either look whose reason is a difference between the
old and the new output, exit or leftover files is graded again by the repaired command. Every other verdict stands:
an extra empty folder can make two runs differ, and it cannot make two different runs agree. The grading then goes on
where it stopped. The subject rule and the losing condition do not change. The trial's record names this unit, the
commits graded twice and both verdicts of each.

## Limits

- The change is in `tools/improve/prove.py` and `tools/improve/selftest.py` alone, with the map's generated file.
- No verdict rule, bound, count or printed line changes.
- The spec of TOOL-aHonedEdge-1 is closed and stays as it is.

## Acceptance to spec

The planted case passes with the repair and is refused without it. A command that leaves a file in a new folder is
still reported by that file's name. A folder that was there before the run, empty or not, is there after it.
