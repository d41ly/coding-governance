# Brief — aSharedAnswer: one fix pass after round 1 of the closing review

**Serves:** research TOOL-aSharedAnswer-1
**Caused-by:** TOOL-aSharedAnswer-1

## The prompt

> One run of the spawn guard (reached through `tools/runtime/dispatch.js`) starts `policy-shim.sh` twice, and both calls look up the same landed revision. Make one run ask once and share the answer.

Those are the words of the session that started this one. The closing review found one LOW item, a gap in the new test
case, and nothing wrong in the reader. The owner ruled on 2026-12-22 that a finding below a blocker is a fix pass with a
record and no spec (TOOL-aCountedHours-17).

## The brief

### Goal

The case `mirror-landed-once` fails if the kept answers are ever keyed by repository instead of by checkout top. Close
item L1 of `memory/builds/aSharedAnswer/reviews/2026-12-24-review-TOOL-aSharedAnswer-1-diff-review-round1.md`.

### Items

1. In the `mirror-landed-once` branch of `tools/policy/check_policy.py`, add a plain linked worktree of the scratch
   repository, made as `mirror-linked-worktree` makes its own. This is the review's cheaper version.
2. In the same node process, after the two key reads and the native-path call, call `readLandedRevision` over that
   worktree. One more line of the case asserts that the shim's `landed` started once for the worktree's own top, and that
   the answer is the scratch repository's landed revision.
3. The docstring sentence and the README line of the case name the worktree.

### Acceptance

- With the map in a scratch copy of the reader keyed by the git common dir, the new line is WRONG at 0 starts and every
  other line of the case is right.
- `python tools/policy/check_policy.py --fixture mirror-landed-once` ends with 0 wrong on the reader as committed.

### Gates

`policy fixtures`, by its one case · `lexicon naming predicates`.

### Non-goals

- Any change to `tools/policy/policy-mirror.js`. The mutated reader is a scratch copy and is never committed.
- A second remote with a different landed revision, the review's fuller version.

### Limitations

- Later steps of the branch that stage files must not stage the worktree, so add it after the last `set_landed` call.
- Run the one fixture case, never a held suite or the bar. The build merges nothing and pushes nothing.

### Reuse

- `run_mirror_landed`, the `starts` counter in its node script, and the `worktree add` line of `mirror-linked-worktree`.
- Recall terms used: readLandedRevision, LANDED map key, git common dir, linked worktree, mirror-landed-once, policy fixtures.

## Drawn from the session

> A cheaper version adds a plain linked worktree and asserts only that its own `landed` start count is 1.
— agent, the synthesis of the closing review, 2026-12-24

## Owner confirmation

Asked: nothing was asked of the owner about this pass.
Answer: none from the owner here; the ruling above settles the route.
