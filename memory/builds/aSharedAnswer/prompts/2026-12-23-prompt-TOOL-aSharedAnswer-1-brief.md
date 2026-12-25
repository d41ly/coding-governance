# Brief — aSharedAnswer: one process asks for the landed revision once

**Serves:** research TOOL-aSharedAnswer-1
**Caused-by:** TOOL-aSharedAnswer-1

## The prompt

> One run of the spawn guard (reached through `tools/runtime/dispatch.js`) starts `policy-shim.sh` twice, and both calls look up the same landed revision. Make one run ask once and share the answer.

Those are the words of the session that started this one. It adds: "raise no hook budget, change nothing any guard
refuses, and keep the stale and absent rules as they are. The shared answer must live only within one process; a truly
stale mirror must still read stale, with an arm in `tools/policy/check_policy.py` that shows it." The owner's own words
in this session are "Stack on the branch", said of aKindredCheckout's branch, which has since merged into local `main`
as `c98353bda3`. That merge is BASE.

## The brief

### Goal
A process that reads several policy keys over one repository starts `policy-shim.sh landed` once, so one spawn guard
run pays for one lookup instead of two.

### Items
1. In `tools/policy/policy-mirror.js`, `readLandedRevision(top)` keeps each answer in a module-level map keyed by the
   repository's top and returns it on the next call for that top. A refusal is thrown and never kept.
2. The key is the resolved path, so the two spellings its callers pass, git's forward slashes and the guard's native
   path, are one entry. Two repositories read in one process each get their own answer.
3. The header comment and the README's "Read from the landed blob only." paragraph state the rule as built.
4. One outcome case in `tools/policy/check_policy.py` holds the count, the stale side and the two-repository side.

### Acceptance
1. One node process that reads two keys over one repository starts `policy-shim.sh landed` once. The arm is RED at BASE.
2. In that same process a mirror whose recorded blob differs at the landed revision reads `mirror stale at` for both keys.
3. One process that reads two repositories whose landed revisions differ names each repository's own revision.
4. A traced guard run through `tools/runtime/dispatch.js` shows one `landed` call where BASE shows two, and the guard's
   time before and after is recorded from the same payload.

### Gates
The pass legs after the unit. The full bar runs at the push boundary. The held self-test suites are named as owed.

### Non-goals
Keeping an answer between processes, on disk or in the environment. Sharing the mirror's text, the checkout lookup or any
other git call. Speeding up `policy-shim.sh landed`. Raising a hook budget. Changing what a guard refuses, or the stale
and absent rules.

### Limitations
The diff stays small and under `tools/policy/`, plus the companions the bar asks for. No merge and no push. The machine
is shared with other sessions and loaded, so times move between runs and the call count is the steadier figure.

### Reuse
`resolveBash` in the same file already keeps one answer per process in the module variable `BASH`; the new map follows
it. The case extends `run_mirror_landed` and the clone that `mirror-linked-worktree` builds in `tools/policy/check_policy.py`.

## Drawn from the session

> 57072 spawn-guard.js 5627ms bash.exe .../tools/policy/policy-shim.sh landed
> 57072 spawn-guard.js 4029ms bash.exe .../tools/policy/policy-shim.sh landed
> 150080 dispatch.js 14352ms node.exe .../tools/roles/spawn-guard.js
— agent, a traced run of `node tools/runtime/dispatch.js PreToolUse` at 5d1c0909fc, whose guard, dispatcher and policy kit BASE holds unchanged, exit 0, 2026-12-23

## Owner confirmation

Asked: Which base should this work use?
Answer: Stack on the branch
