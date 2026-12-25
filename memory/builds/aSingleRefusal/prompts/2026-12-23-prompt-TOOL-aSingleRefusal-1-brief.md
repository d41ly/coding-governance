# Brief — aSingleRefusal: one list of commit refusals, and the red-fix limits before the push

**Serves:** research TOOL-aSingleRefusal-1 TOOL-aSingleRefusal-2
**Caused-by:** TOOL-aCountedHours-5

## The prompt

> Start all fixes that can run in parallel, dont wait

— the owner, 2026-12-23, to the session that ran the review aCountedHours. That session handed this one asks
TOOL-aCountedHours-5 and TOOL-aCountedHours-11.

## The brief

### Goal

A commit is refused once, with every fault its checks found named in one list at the end. A stale codebase map or
build index is rendered into the commit, also when the commit names paths. A red-fix commit over one of the four limits
is stopped before it is published, and the close's bar grades the range the push will grade.

Both designs were tried in scratch clones first. The record
`memory/builds/aSingleRefusal/build/2026-12-23-build-TOOL-aSingleRefusal-1-research-concept-tests.md` holds what was
measured, and the scripts that produced it. Build those designs, not wider ones.

### Items

1. **TOOL-aSingleRefusal-1, order 1, Tier-2, closes TOOL-aCountedHours-5.** All of it is in `.githooks/pre-commit`. The hook is
   the preflight: there is no second command to remember and no second run to pay for.
   - `add_refused_gate` takes the refusing leg's output and keeps one entry per refusal line in it. The hook's last lines
     are a numbered list of every entry, because callers read a refused commit through `tail`. A leg that prints no such
     line is listed by its name. A declined render's reason is in the list beside the check it left red.
   - The derived legs run before the memory hygiene leg. When the map leg reds on stale artifacts the hook renders the map,
     stages it and runs the derived legs once more. The hygiene leg then grades a commit that already holds the map.
   - A commit given paths is graded and rendered like any other. The staged read, the hygiene leg and the derived legs read
     the index git handed the hook. A render for such a commit is staged into that index and into `index.lock`, because git
     commits the first and keeps the second.
   - A render is declined, with the reason printed, unless the work tree holds nothing but what this commit holds. The switch is
     the policy key `memory.staged-render`, the one that governs the index render today.
   - A refused commit given paths puts the rendered files back as they were, from the index as it stood before the
     render, and removes a file the render created. So does a renderer that fails halfway, whatever the commit's form. Without this the next try finds them changed and declines. No line an author wrote may be lost.
2. **TOOL-aSingleRefusal-2, order 2, Tier-2, closes TOOL-aCountedHours-11.** Four small changes that ask one predicate,
   `check_red_fix_limits` in `tools/memory-tree/routed_commits.py`:
   - `--red-fix-message`, which the `commit-msg` hook already runs, also grades the four limits over the commit being made:
     the tree of the index it was handed, on HEAD. It does so whether or not the message names a unit, as the push does.
     Every finding prints in one refusal.
   - `.githooks/commit-msg` changes only where its comments say the limits are not checked.
   - `.githooks/pre-push` grades each `Red-fix:` commit the push would publish for the first time, on every ref, before any
     bar, and refuses the push over a limit. This is the half that sees an amend, a rebase and a cherry-pick, which no
     commit hook is told of. A push with no such commit starts no python.
   - The close's bar in `tools/unattended/unattended.sh` receives `GATE_PUSH_BASE`, the tip the remote advertised, the value
     `GATE_ATTRIBUTE` already carries. One line, inside the `in-place` arm only, after `check_inplace_preconditions`. There
     the bar grades the prepared merge, whose kit versions are minted. The version legs read the same variable and fail an
     unminted move under it, so a `primary` close, which runs before the mint, must not receive it.

### Acceptance

- A commit with three planted faults is refused once, and its last lines name all three.
- A commit with a stale map and a stale index lands in one try, plain and given paths, with both renders inside it and
  nothing left over in `git status`.
- A clean commit is no slower than before. Time both.
- A red-fix commit over a limit is refused at the commit, and at a branch push when the commit was made another way.
- The close's bar reds on a red-fix commit over a limit that was already published and is excused by a waiver.

### Gates

The quick checks, `tools/run-gates/pass-legs.sh`, after each unit. The full bar once, at the end.

### Non-goals

- A separate preflight command.
- Any change to what a check refuses, to the four limits, or to who may waive them.
- `tools/push-main.sh`, which another session holds, and more than one line of `tools/unattended/unattended.sh`.
- Rendering from the index instead of the work tree, for a commit made beside other unsaved changes.
- A self-test suite run whole. That waits for the owner's typed opt-in. New arms are written and each is run by itself.

### Limitations

- `.githooks/pre-push` ships verbatim to other repositories, so a kit that does not resolve there is one printed line and no refusal.
- A `commit-msg` refusal still comes after `pre-commit` has passed, because git writes the message after that hook. The
  refusal journal of this machine holds none against 50 from `pre-commit`.
- A close under `LANDER_MODE=primary` still grades the red-fix range only at its push. This repository closes `in-place`.
- The build does not merge and does not push.

### Reuse

The check 9 self-render and `with_hook_index` in `.githooks/pre-commit`. `check_red_fix_limits` and
`--red-fix-limits` in `tools/memory-tree/routed_commits.py`. The per-push seam of the secret scan in `.githooks/pre-push`.
`_genv` in the `gates-green` arm of the driver. Prior records: TOOL-aTrimmedWait-3, TOOL-dGroundRules-72,
TOOL-aNimbleMend-10, TOOL-dEarlyVerdict-1, TOOL-dEarlyVerdict-10.

## Drawn from the session

> That is the owner's go for this scope: run `/session-kickoff`, derive the scope, then start without waiting for a second go.
— agent, the task of 2026-12-23

> If the ask's idea does not hold, choose the simplest one that does and record why.
— agent, the task of 2026-12-23

## Owner confirmation

Asked: go for this scope, and whether a spec audit is declared.
Answer: "Start all fixes that can run in parallel, dont wait". No spec audit: the owner chose to go straight to code for
this family of fixes. Both were relayed by the session that started this one, 2026-12-23.
