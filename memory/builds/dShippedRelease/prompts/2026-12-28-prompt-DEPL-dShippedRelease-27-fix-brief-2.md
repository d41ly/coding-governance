# Fix brief: a refused address is never repeated, and a rollback creates no settings file

**Serves:** research DEPL-dShippedRelease-27
**Caused-by:** DEPL-dShippedRelease-27

## The prompt

> /unattended dShippedRelease

The owner's mandate, 2026-12-26. The spec writer that folded this unit's records held two of them, `2026-12-28-build-DEPL-dShippedRelease-27-deviation-1032` and `-1034`, since the code does not do what each says, and reproduced both.

## The brief

### Goal

FIX PASS over `DEPL-dShippedRelease-27`, built at `ea98a910fc` and merged on the run's branch: make the code do what the two records say, in one commit, and nothing else.

### Items

1. **A refused address reaches the output.** `tools/loop/deploy_items.py#check_publication` returns the parser's own error for an address that does not parse, and that error repeats the host part, a user and a password included: `https://user:p4ss@exa℀mple.invalid/` prints both. Say that the address does not parse and nothing of it. Then read every other road by which `publish` can print or raise words that hold the address before it is accepted, a traceback included, and close each. Add the planted address to the case that reads the refusals, with the check that no part of it, the password least of all, is in what was printed.
2. **A rollback can create a settings file.** `tools/govkit/govkit.py#remove_wired_fragments` falls back to the first harness's settings file where none of them stands, and the merge then writes that file, holding an empty hooks map: a target whose `.codex/hooks.json` was deleted by hand got it back. Where no settings file stands, take the entry out of what does stand, the pack table, and leave no settings file that was not there before. The fragment still counts as unwired. Change nothing for a target that holds one file or more. Add a drive for the target with none.

### Acceptance

- The two reproductions above, run before and after the edit: each shows the fault first and none after.
- `python tools/loop/deploy_fixture.py --case landing-carries`, or whichever case reads `publish`'s refusals, holds alone, and the new check misses with item 1's edit taken out.
- `check_fragment_wiring` of the govkit self-test, called alone as the first pass did, holds, and the new drive misses with item 2's edit taken out.
- The unit's acceptance ledger stands in the tree already. Edit it only where an answer of yours changes one of its lines.

### Gates

The pass legs, which the main loop runs over your commit. Run no bar, no gate leg and no `*.test.sh` suite, no `--selftest`, and no kit's `adopt-*.sh --check`.

### Non-goals

No other behaviour, no spec edit, no push, no merge. No deviation record: the two that stand say what the code will do.

### Limitations

- The commit message ends, in this order and with nothing after it: `Pass: DEPL-dShippedRelease-27`, `Gov-Session: 4350e87b-48b5-4861-b9cb-297ad5440f0a`, then `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`.
- Never `git stash`. Never kill a process you did not start. Do not bump a kit version line.
- Another unit may build beside you under `tools/integrations/`. Write nothing there.
