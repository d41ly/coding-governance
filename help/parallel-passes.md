# Parallel passes

**What it is.** An unattended build runs its units in passes, and two passes may be open at once. Before
a pass starts, the main loop declares the paths it will write with `--dispatch`. This page says what
happens to a path the pass turns out to need and nobody declared for it.

## What a pass may write

A pass may write the paths it declared, and any other path that nothing holds. A path is held by:

| Holder | What is held |
|---|---|
| A shared record | every path under `SHARED_RECORDS` in `.unattended.conf`, such as the decision log, for every pass |
| Another open pass | each path it declared, a file inside a directory it declared, and a directory holding one |
| A generated index another open pass declared | the script that generates the index |

A pass stops holding its paths once it has committed, once its unit's spec reads CLOSED or WONTDO, or
once its unit is deferred. A shared record is always held. Generated outputs, the run-state file, the
unit's own brief and the unit's own deviation records need no declaration at all.

One function in the unattended kit's library, `check_path_held`, gives the answer in all three places
below, so a write that the commit admits is not counted against the run at its close.

## What you see

**At the commit.** The `commit-msg` hook asks `--check-commit`. A path nothing holds goes through, and
one line names it:

```
unattended: --check-commit admitted path(s) TOOL-x-1 did not declare, held by no other open pass: src/b.py
```

A held path blocks the commit, and the message names the path and its holder. Take the path out of the
commit, or commit it after the holder has closed. No second `--dispatch` is needed for a path you may
write. Two refusals are separate and stay: a fix pass may not write the files of the check it is fixing,
and an amend of a pass commit may not add an undeclared path.

**At the merge of a pass built in a worktree of its own.** `pass-tree.sh --merge` asks the same question
before it merges, and prints one `REFUSING` line for a held path, with nothing written. It also refuses
an undeclared path that the run's branch changed since the pass's fork point, because both sides then
wrote the file unseen. Once the holder has closed, rebase the pass's branch on the run's branch and
merge again with the new fork point as `--from`.

**At the close.** Check 23 of the unattended leg reads each pass commit again:

| Line | Meaning |
|---|---|
| `SOLO` | no other pass was open beside it, so the write is reported and not counted |
| `UNHELD` | another pass was open and did not hold the path, so the write is reported and not counted |
| `FAILED` | the path was held as the commit landed, and the run is over `UNDECLARED_WRITE_BUDGET` |

This is where a commit made with `--no-verify`, which skips the hook, is caught.

## When two passes wait for each other

Two passes built side by side can each write a path the other declared, and then neither merges first.
Defer one unit with `--rescope --act defer`, which frees its paths. Merge the other, then dispatch the
first again.

## What it does not check

- Whether the write was a good idea. A spec that missed a path still owes its deviation record.
- A file that one pass reads while another changes it. No verb sees that; the unit order is the guard.
- A commit marked `Pass: none`, which is taken at its word.
- A run whose base commit cannot be found. No holder can be placed in time there, so check 23 counts every
  undeclared write.
