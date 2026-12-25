# Brief — aKindredCheckout: the policy mirror reads fresh across the worktrees of one repository

**Serves:** research TOOL-aKindredCheckout-1
**Caused-by:** TOOL-aKindredCheckout-1

## The prompt

> Fix a wrong path lookup in `tools/policy/policy-mirror.js` that makes agent starts time out for sessions working in a git worktree.

Those are the words of the session that started this one, relaying work out of the review aCountedHours. No words of
the owner's own were passed on beyond two limits it states: the owner decides all landings, and no guard or guard
limit is weakened.

## The brief

### Goal
`readPolicy` finds the kit's place inside the repository when the reader runs from another worktree of that same
repository, so a fresh mirror reads fresh there and the two fallback reads stop.

### Items
1. In `tools/policy/policy-mirror.js`, `readPolicy` takes `kitRel` from the checkout that holds `__dirname` when that
   checkout and `repo` share one git common dir. The fault runs both ways: a reader in a worktree over the primary
   checkout yields `.claude/worktrees/<name>/tools/policy`, which does not begin with `..` and is just as wrong.
2. The header's evaluation order and the kit's README state the rule as built.
3. Arms in the policy kit's own fixtures, `tools/policy/check_policy.py`, hold both sides in the two-worktree layout.
4. Any other reader that derives a kit path the same way is named; it is fixed here only if it is the same fault.

### Acceptance
1. Over a scratch repository with a linked worktree, the reader in the primary checkout with `repo` the worktree
   answers from the mirror: the reason carries no `mirror stale` prefix. The arm is RED on the code at BASE.
2. In that same layout a mirror whose recorded blob differs at the landed revision still reads `mirror stale`.
3. A reader outside the repository answers exactly as it does at BASE.
4. On this node the reader's time and the spawn guard's time are reported before and after, for the primary reader over
   a worktree.

### Gates
The pass legs after the unit, then the full bar once. The held self-test suites are named as owed.

### Non-goals
Raising a hook budget. Changing what any guard refuses. Changing the stale or absent rules. Caching a policy read
between processes. Speeding up `policy-shim.sh landed`.

### Limitations
The diff stays small and under `tools/policy/`, plus the companions the bar asks for. No merge and no push. Sibling
sessions share the machine, which was at full CPU load when the times below were taken.

### Reuse
`runGit` in the same file is the git call to extend, and the `mirror-input-parity` family of cases in
`tools/policy/check_policy.py` already builds scratch repositories and runs the reader over them.

## Drawn from the session

> reader=worktree repo=worktree 20.0s, reason `not set in .governance/policy.toml at 2310694a, the landed revision; the catalogue default`
> reader=primary repo=primary 21.6s, the same reason
> reader=primary repo=worktree 44.7s, reason `mirror stale at 2310694a; not set in .governance/policy.toml at 2310694a, origin/main, the landed revision; the catalogue default`
— agent, the reproduction at BASE ff414327d9, 2026-12-23, `readPolicy("prompts.author", { repo })` once per pair

## Owner confirmation

Asked: nothing was asked of the owner in this session.
Answer: none from the owner. The starting session's task orders the work, "Follow `AGENTS.md`: `/session-kickoff`, its own
build folder and slug, a spec, a builder, one closing review", and is taken as the go for this scope and for no landing.
