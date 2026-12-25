# The two concept tests, by replay in scratch clones

**Serves:** research TOOL-aSingleRefusal-1 TOOL-aSingleRefusal-2
**Caused-by:** TOOL-aSingleRefusal-1

kind: research-return

Both designs hold. Every figure is PINNED 2026-12-23 on node `a`, with eight other sessions running, so read a
time beside its pair and never alone. The scripts are in the record beside this one.

## What the attempts lost their time to

Counted over this machine's transcripts since 2026-11-15:

- 3815 commit calls, of which 434 ended in "a gate failed".
- 151 of those 434 named paths, and only 468 calls (PINNED 2026-12-22) did. So a commit given paths failed about 32% of the time and any
  other about 8.5%.
- The index render declined 78 times because the commit named paths, and 49 times because an input was not staged.
- The codebase map refused 105 times: 76 for stale files, 29 for fresh files that were not staged.
- The refusal journal holds 50 refusals from `pre-commit` and none from `commit-msg`.

The hook already ran every check. Its last lines named none of the faults, and callers read a refused commit through
`tail`. So a second command that lists the refusals would repeat a run already paid for. The hook is the preflight, and the
fix is what it prints last and what it renders.

## Unit 1, one list and the two renders

| Replay | Hook today | Hook changed |
|---|---|---|
| Three planted faults: prose and a typed count in a dossier, a bad record name | refused, last 8 lines name none | refused, last 4 lines name all three (PINNED 2026-12-23) |
| Stale map and stale index, plain commit | not replayed | lands in one try, both renders inside, status clean |
| The same, given paths | not replayed | the same |
| The same, given paths, with a bad record name | not replayed | refused, one fault listed, the rendered files put back |
| That commit tried again without the bad name | not replayed | lands in one try |

A probe of git itself fixed the design. Given paths, git hands the hook `next-index-<pid>.lock`, commits it, and then renames
`index.lock` into place. A render staged into both is in the commit and leaves nothing behind. A render staged into
one is lost from the other.

The path form also hides faults today. A record with a bad name, committed as `git commit -- <path>` under today's hook, was
accepted: the hygiene leg read an index that did not hold it. The changed hook refuses that commit.

One case still refuses: a commit given paths while rendered files from an earlier refusal lie unsaved beside it. The render
declines, says which files, and the list names the checks it left red. Rendering then would put another change into the commit.

Clean commits, both hooks in turn. Every one passed.

| Clean commit of | Hook today, median s (range) | Hook changed, median s (range) | Pairs |
|---|---|---|---|
| a document outside `memory/` | 45 (36 to 70) | 41 (35 to 56) | 8 |
| the same, given paths | 37 (35 to 38) | 36 (33 to 39) | 2 |
| a record under `memory/` | 75 (66 to 87) | 79 (75 to 100) | 6 |
| the same, given paths | 74 (68 to 81) | 109 (105 to 114) | 2 |

The change adds no leg to a clean commit, so the two differ by the machine's load. The memory hygiene leg alone, timed
three times with the index variable set and three without, ran 36 to 64 s and 42 to 71 s (PINNED 2026-12-23). The last row is the exception. Given
paths, the hygiene leg today reads the wrong index and grades nothing of the commit. It now grades it, and the 35 s (PINNED 2026-12-23) is that check.

### The built hook, timed again

Clean commits in a real clone, both hooks in turn, in seconds (PINNED 2026-12-23). The first round ran on a loaded machine
with a copy of the new hook one git call behind the committed one. It missed the target for a record under `memory/`,
so that case ran again in five pairs with the committed hook.

| Clean commit of | Hook before, s | Hook as built, s | New median inside the old range |
|---|---|---|---|
| a document, round one | 163, 72, 80 | 59, 113, 98 | yes |
| the same, given paths | 46, 146, 83 | 34, 118, 86 | yes |
| a record under `memory/`, round one | 103, 166, 155 | 171, 177, 181 | no |
| the same, round two | 54, 43, 84, 87, 84 | 43, 52, 107, 74, 155 | yes, 74 in 43 to 87 |

The hygiene leg alone, four times each way in turn: without the index variable 28, 24, 27 and 35 s (PINNED 2026-12-23),
with it 26, 26, 28 and 27 s (PINNED 2026-12-23), and 35 git commands every time. So the hook does no more work there, and round one is read as load.

## Unit 2, the red-fix limits

- The check at the commit refused a four-path red-fix commit in 5.3 s, printed the limit, and still graded the trailer.
- The check at the push refused the same commit on a branch push in 4.3 s, and the remote did not move.
- A clean branch push took 5.2 s and 6.0 s with the change, 6.8 s and 9.0 s without.
- The last 40 red-fix commits hold none over a limit, so nothing in use today would have been refused.
- Of the 40 commits (PINNED 2026-12-23) `ROUTED_COMMIT_WAIVED` excuses, 13 are red-fix commits over a limit. Each would have been refused before
  its push.
- The close: `routed_commits.py` over this tree exits 0 with no push base. With `GATE_PUSH_BASE` set to the parent of
  `e5b59e23`, one of the 13, it exits 1 and names it with limit L2. That is the gap between the two bars, and the base closes it.

**One correction to the ask.** Three version legs read `GATE_PUSH_BASE` too, and with it set they fail a kit change whose
version is not minted. The lander mints when it prepares the merge. Under `LANDER_MODE=in-place` the close's bar runs
on that prepared merge, so the base is safe there. Under `primary` the close runs before the mint, and the base would red every
build that changes a kit. The line therefore belongs inside the `in-place` arm.
