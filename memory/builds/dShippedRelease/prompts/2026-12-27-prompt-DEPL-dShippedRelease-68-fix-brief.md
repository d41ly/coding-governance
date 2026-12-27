# Fix brief: a late close never deletes a directory it cannot show is its own

**Serves:** research DEPL-dShippedRelease-68
**Caused-by:** DEPL-dShippedRelease-68

## The prompt

> /unattended dShippedRelease

The owner's mandate, 2026-12-26. The fold of this unit's deviation records found the fault below at `f1f5924860`, and the main loop read it in the code.

## The brief

### Goal

FIX PASS over `DEPL-dShippedRelease-68`, built at `f1f5924860` and merged on the run's branch: repair item 1, correct the record of item 2, in one commit, and nothing else.

### Items

1. **`check_wake_leftover` in `tools/unattended/unattended.sh` calls a directory its own where it cannot know that.** Its line `[ -d "$g" ] || return 0` answers yes for any directory at `<git common dir>/gov/close-wake/<slug>` whose `.git` file names a git dir that is not there, whatever clone it belonged to. `remove_wake_tree` then runs `git worktree remove --force`, which fails, and falls back to `rm -rf`. A `gitdir:` line written relative, as `worktree.useRelativePaths` writes it, is read against the wrong directory and lands in the same branch, though its worktree is alive. Answer yes only where the git dir the file names, resolved against the directory that holds the file when it is relative, lies under THIS clone's own `worktrees/`; where that git dir stands, its `HEAD` must name the branch too, as it does now. Any other directory is refused, exit 2, as the function's own comment already says, and is left as it is. Keep a killed run's own leftover working: a git dir under this clone's `worktrees/` that is gone is still taken away. Compare the two paths in the form git prints on this platform, and say how in the comment.
2. **Deviation record 904 says one thing the code does not do.** Its After says any read of the tip that fails after the first is exit 1. `cmd_land` in `tools/push-main.sh` reads the tip again once the ticket is taken, and `R=$(resolve_tip) || exit 3` with `read_tip_object "$R" || exit 3` answers 3 there. The code is right and the record is wrong: correct that sentence to say that the exit 1 is that of the reads `check_records_after_close` makes. If a gate refuses an edit of the record, leave it, and write a new deviation record that says it instead. Deviation record 905 needs no edit once item 1 is in: read it against your code and say so.

### Acceptance

- A directory at that place whose `.git` names another clone's missing git dir, and one with a relative `gitdir:` line of a live worktree, are each refused with exit 2 and are still there, their contents untouched. Observe both, the first seen failing on the code as it stands.
- A leftover of a killed late landing, with its git dir standing and with its git dir gone, is still taken away, and the close lands.
- The first of these is a check in `tools/loop/deploy_fixture.py`, put into the world of `engine-late-close` or `engine-late-close-held` at the price of one refused close, or of a call of the function alone.

### Gates

The pass legs, which the main loop runs over your commit. Run no bar, no gate leg and no `*.test.sh` suite, no `--selftest`, and no kit's `adopt-*.sh --check`.

### Non-goals

No other file but the unit's acceptance ledger where an answer changes, no spec edit, no push, no merge. The size rows are the main loop's.

### Limitations

- Every directory your probes delete is one your probe made, under the scratch folder or `%TEMP%/<short-name>`. Never plant one under this repository's own git directory.
- The commit message ends, in this order and with nothing after it: `Pass: DEPL-dShippedRelease-68`, `Gov-Session: 4350e87b-48b5-4861-b9cb-297ad5440f0a`, then `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`.
- Never `git stash`. Never kill a process you did not start. Do not bump a kit version line.
