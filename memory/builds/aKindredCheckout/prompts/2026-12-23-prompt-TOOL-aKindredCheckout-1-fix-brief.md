# Brief — aKindredCheckout: one fix pass after round 1 of the closing review

**Serves:** research TOOL-aKindredCheckout-1
**Caused-by:** TOOL-aKindredCheckout-1

## The prompt

> Fix a wrong path lookup in `tools/policy/policy-mirror.js` that makes agent starts time out for sessions working in a git worktree.

Those are the words of the session that started this one. The closing review found no blocker and no high item, and one
medium defect that this build introduced. The owner ruled on 2026-12-22 that a finding below a blocker is a fix pass
with a record and no spec (TOOL-aCountedHours-17).

## The brief

### Goal

The reader answers over a link to a subdirectory of a repository, as it did at BASE. Close item M1 of
`memory/builds/aKindredCheckout/reviews/2026-12-23-review-TOOL-aKindredCheckout-1-closing-diff-round1.md`.

### Items

1. **The arm first.** One more read in the `mirror-linked-worktree` case of `tools/policy/check_policy.py`. Its `--repo`
   is a link, a junction on Windows and a symlink on POSIX, placed outside the scratch repository and pointing at a
   subdirectory of the scratch primary checkout. It expects exit 0, the value `2` and no `mirror stale at`.
2. **The line.** In `readCheckout` of `tools/policy/policy-mirror.js`, git's relative common dir is resolved against the
   real path of `dir`, as M1's fix spells it. The comment above the function says why.
3. The case's README line and docstring name the added read.

### Acceptance

- The added read is WRONG on `ea90c633`, with every other line of the case right, and right after the fix.
- `python tools/policy/check_policy.py --fixture mirror-linked-worktree` ends with 0 wrong.
- `node tools/policy/policy-mirror.js get runtime.agents-in-flight --repo <the session-kickoff skill's junction>` exits 0.

### Gates

`policy fixtures`, by its one case · `lexicon naming predicates` · `codebase-map coverage + freshness`.

### Non-goals

- Any other change to the reader, its stale and absent rules, or its refusals.
- The refuted finding on the README's wording.

### Limitations

- The link is removed as a link, before the scratch repository is removed, so no cleanup follows it into the target.
- Run the one fixture case, never a held suite or the bar. The build merges nothing and pushes nothing.

### Reuse

- `run_mirror_landed`, its `scratch` list and its `check_reader` helper.
- Recall terms used: readCheckout, git-common-dir, junction, symlink, realpath, mirror-linked-worktree, policy fixtures, readPolicy.

## Drawn from the session

> The base reader at `ff414327` answers 6 for the same input, so this is a regression.
— agent, the synthesis of the closing review, 2026-12-23

## Owner confirmation

Asked: nothing was asked of the owner in this session.
Answer: none from the owner here; the ruling above settles the route.
