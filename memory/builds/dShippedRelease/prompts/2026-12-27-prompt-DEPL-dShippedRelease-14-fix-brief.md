# Fix brief: the trigger's read of a landing record feeds no loop from a variable

**Serves:** research DEPL-dShippedRelease-14
**Caused-by:** DEPL-dShippedRelease-14

## The prompt

> /unattended dShippedRelease

The owner's mandate, 2026-12-26. The pass legs over `8db7d0abba` name the finding of item 1, and the fold of this unit's records the one of item 2.

## The brief

### Goal

FIX PASS over `DEPL-dShippedRelease-14`, built at `7f9333b005` and merged on the run's branch: repair the two items below in one commit, and nothing else.

### Items

1. **`shell hygiene (a loop fed by a command substitution)` is red, one site.** In `tools/unattended/unattended.sh`, the read of the landing record that lets `--trigger` pass on a finished run ends on `done <<<"$_bd_out"`, and `_bd_out` is filled from a command substitution. Read the one key it wants with no loop fed that way. Shell parameter expansion over the captured text is enough where it stays plain to read, or let the loop kit's program answer the question, which one more word of its own can. Keep every refusal of S8 as it is: the subject `closing`, another build's landing, a sha no record names, a record that does not read and a short sha each stay check 26, and a record whose `builds` names several builds passes for each of them. Add no row to a registry, and no process the read does not spend today.
2. **`tools/loop/README.md` says the walk takes the review's verb from `STAGE_REVIEWS`.** That table holds the breakpoint's name and place. The verb is the constant `REVIEW_VERB` in `tools/loop/deploy_items.py`. Correct that one sentence.

### Acceptance

- The scan behind the leg of item 1, called on that one file, counts two sites at `<<<` and not three, or its verdict is said to be owed.
- `deploy_fixture.py --case review-trigger-landed`, run alone, holds. A record whose `builds` holds this slug second, and one that holds only a longer name this slug begins, are read by a probe of the function: the first passes and the second is refused.
- The unit's acceptance ledger stands in the tree already. Edit it only where an answer of yours changes one of its lines.

### Gates

The pass legs, which the main loop runs over your commit. Run no bar, no gate leg and no `*.test.sh` suite, no `--selftest`, and no kit's `adopt-*.sh --check`.

### Non-goals

No other file, no spec edit, no push, no merge. The size rows are the main loop's.

### Limitations

- The commit message ends, in this order and with nothing after it: `Pass: DEPL-dShippedRelease-14`, `Gov-Session: 4350e87b-48b5-4861-b9cb-297ad5440f0a`, then `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`.
- Never `git stash`. Never kill a process you did not start. Do not bump a kit version line.
