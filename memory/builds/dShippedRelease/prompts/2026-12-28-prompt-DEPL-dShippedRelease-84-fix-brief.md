# Fix brief: the verdict compare's scratch homes take their folder names from the tree

**Serves:** research DEPL-dShippedRelease-84
**Caused-by:** DEPL-dShippedRelease-84

## The prompt

> /unattended dShippedRelease

The owner's mandate, 2026-12-26. The pass legs over `a4c81b74d2` name the finding of item 1.

## The brief

### Goal

FIX PASS over `DEPL-dShippedRelease-84`, built at `56472876f2` and merged on the run's branch: repair the item below in one commit, and nothing else.

### Items

1. **`install-prefix (shipped surface)` is red, four lines of one function.** In `tools/loop/deploy_fixture.py#check_verdict_reads`, the scratch homes of the verdict compare spell a kit's folder name beside a path join, at four places. The ban has no waiver, since an install may put a kit under another name. The function resolves the real folder already, one line above: take the scratch folder's name from that resolved folder, and this kit's own from `KIT`. Keep each reading as it is, the one with no such kit among them, whose home must stay empty of any kit.

### Acceptance

- The scan behind the leg of item 1, called on that one file, prints no line, or its verdict is said to be owed.
- `python tools/loop/deploy_fixture.py --case engine-walk`, run alone, holds, and its three `DEPL-dShippedRelease-84` checks on the set compare read as they did.
- The unit's acceptance ledger stands in the tree already. Edit it only where an answer of yours changes one of its lines.

### Gates

The pass legs, which the main loop runs over your commit. Run no bar, no gate leg and no `*.test.sh` suite, no `--selftest`, and no kit's `adopt-*.sh --check`.

### Non-goals

No other file, no spec edit, no push, no merge. No deviation record: nothing the spec states moves.

### Limitations

- The commit message ends, in this order and with nothing after it: `Pass: DEPL-dShippedRelease-84`, `Gov-Session: 4350e87b-48b5-4861-b9cb-297ad5440f0a`, then `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`.
- Never `git stash`. Never kill a process you did not start. Do not bump a kit version line.
