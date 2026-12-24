---
name: a-combined-diff-read-as-what-a-merge-changed
description: a check that asks git show which paths a merge changed never sees a path the merge took whole from one parent, so a merge that discards landed work reads as touching nothing
kind: class
universal: false
cause: logic
language: any
platform: any
from: 2026-12-23-review-TOOL-aQueuedLanding-1-diff-review-round1#H1
---

# A combined diff is not what a merge changed

## Symptom

A check lists a merge's paths with `git show --name-only <merge>` and decides from the list who the merge
belongs to, or whether it touched a protected folder. A merge that throws another branch's landed work away
prints an empty list, and the check passes it.

## Cause

On a merge, `git show` prints a combined diff: only the paths that differ from EVERY parent. A path equal to
one parent is left out, and a discarded change is exactly that, the first parent's copy kept whole. These
merges all print nothing for the files they put back:

- `git merge -s ours <other>`;
- a merge where `git checkout HEAD -- <path>` put a path back before the commit;
- a clean merge amended to put a file back.

`git diff-tree --cc` and `-c` read the same way. Plain `git diff-tree <merge>` prints nothing for any merge.

Two real merges, the paths each read lists:

| Merge | `git show --name-only` | a diff with the first parent | measured |
|---|---|---|---|
| ff3f7cd7 | 0 paths | 41 paths | (PINNED, 2026-12-23) |
| 0ca044ccbe | 2 paths | 154 paths | (PINNED, 2026-12-23) |

## Where it bit

`resolve_commit_build` in `tools/push-main.sh` reads a merge's build folders this way. While a merge with no
folder and no claim answered `unknown`, the empty list refused. `TOOL-aQueuedLanding-3` then gave such a merge
to its first parent's build, and the empty list became a pass: a merge that reverted another build's records
would have been published. A merge whose subject or folder claimed the build kept passing that way until
`TOOL-aProvenMerge-1`, which compares its tree with git's own re-merge too.

## The fix

Ask the question the check means:

| Question | Read |
|---|---|
| did a hand decide any of this merge's content | compare the merge's tree with the one `git merge-tree --write-tree <p1> <p2>` prints with exit 0 |
| what did the merge bring to this branch | `git diff --no-renames --name-only <merge>^1 <merge>` |

An empty combined diff proves neither. Read only the first line of the re-merge's stdout, and treat a
conflict, any other exit or an octopus as unknown. `tools/loop/guard.py` re-merges for the same reason.

The second read lists everything the default branch gained too, which is the trap of
`a-merge-of-the-default-branch-read-as-additions`.

## Related

- It coexists-with `a-merge-of-the-default-branch-read-as-additions`: that class reads too many files of a
  merge as the branch's own work, and this one reads too few.

## Gate

No machine gate covers the class: whether a list of paths decides anything is settled lines away from the git
call. The one instance is held by arms of `tools/push-main.test.sh`: F7p, F7q and F7r for a merge that names
no build, and F7s to F7z for one that names this build. Each was seen red, on the lander from before its fix
or, for F7s and F7w, on a staged break.
