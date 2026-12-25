# Brief — aLapsedWaiver: a commit is judged while it can still be fixed

**Serves:** research TOOL-aLapsedWaiver-1 TOOL-aLapsedWaiver-2 TOOL-aLapsedWaiver-3
**Caused-by:** TOOL-dWellOiledMachine-1014

## The prompt

> Redesign the routed-commits check in the `coding-governance` repo so that its process rules stay enforced but nobody needs
> to waive a commit again.

— the owner's request of 2026-12-25, handed on by the session that started this one.

## The brief

### Goal

Every rule of `routed_commits.py` is enforced at a point where the commit can still be changed, and at no later point. A
commit that got through anyway is recorded and never blocks anyone. The waiver list goes.

The replay behind each choice is in
`memory/builds/aLapsedWaiver/build/2026-12-25-build-TOOL-aLapsedWaiver-1-research-history-replay.md`.

### Items

1. **TOOL-aLapsedWaiver-1, order 1, Tier-2. What the limits count.**
   - L1 loses its file count. The bound of 69 changed lines stays, and a binary file stays over it.
   - A path is left out of L1 and L2 when it is a declared `[[generated]]` output and its check passes in a checkout of the
     graded commit. The check is the row's own `check`, else the `[check]` argv of its kit. Any other case counts the path.
   - That check runs only for a commit that is over L1 or L2 without it and that changes such a path.
   - An id that no spec defines, such as an ask id, does not hide a valid `Red-fix:` trailer. The commit is then graded as a
     red fix. With no valid trailer it is refused as today.
   - A refusal over a limit names both ways out: a smaller commit, or a unit whose micro-spec
     `gov_record.py new spec <ID> --tier 1` writes. The older `gen_build_index.py --new-spec` is a forwarder now.
2. **TOOL-aLapsedWaiver-2, order 2, Tier-2. Where a commit is refused.**
   - At the commit: `.githooks/commit-msg` grades every non-merge commit that changes a path under `ROUTED_PATHS` against
     every rule, so one that names no specced unit is refused there. Today only the push bar sees it.
   - At a merge: the hook grades the commits the merge brings in that are not on the remote default branch.
   - At a push: `.githooks/pre-push` grades every commit the push publishes for the first time, on every ref and before any
     bar. It builds on the block of TOOL-aSingleRefusal-2 and does not add a second one.
   - One predicate answers in all three places and in the leg. The lander's `Gov-Mint:` commit stays admitted.
   - `tools/push-main.sh --prepare` tells a merge that a hook refused from a conflict, and prints what the hook said.
3. **TOOL-aLapsedWaiver-3, order 3, Tier-2. What a landed commit costs.**
   - The leg blocks on the commits that have not landed: `GATE_PUSH_BASE..HEAD`, else the commits past the landed tip. The
     history is graded beside it and never moves the exit.
   - The landed tip is the remote default branch, and the local default branch where the clone holds no ref for that one.
   - A landed violation goes to `memory/project/routed-debt.txt`, one row each: the sha, the landing that brought it in, the
     finding. A filed commit is only counted; one not yet filed is printed.
   - The file is a `[[generated]]` output, so the lander's `regen.py --write` files the rows. Its check reds on a row that is not a landed violation and never on a row that is missing.
   - `ROUTED_COMMIT_WAIVED` is retired with a reversible `[[upgrade]]` step.
   - Remote CI grades this leg over `github.event.before..github.sha`, so it reds once, on the run of the landing that let the
     commit through, and not on the next.

### Acceptance

- Each arm is seen failing against the code before the change.
- Over the 600 red-fix commits of the history the new limits refuse four: `a1c58755fb`, `9ddbe4f73e`, `a36f7e939f`, `2257751bb1`.
- A hand edit of a role file, and one of `.governance/policy.json`, are refused at the commit and at the push.
- A product commit that names no unit is refused at the commit.
- With a bad commit on the remote default branch and no waiver, the leg exits 0 over a clean range and names the commit once.
- With a bad commit in the range the leg exits 1.

### Gates

The quick checks, `tools/run-gates/pass-legs.sh`, after each unit.

### Non-goals

- A waiver under another name. A row of the debt file excuses nothing.
- Any change to L3, to L4 or to the 69-line bound.
- Any other edit of `tools/push-main.sh`.
- A key that names extra landed branches for a fork.
- The deviation join, which the leg hosts, and the time it takes.
- A self-test suite run whole. That waits for the owner's typed `slow suites:`.

### Limitations

- `.githooks/pre-push` ships verbatim to other repositories, so a kit that does not resolve there is a printed line.
- No hook sees `--no-verify`, and none is told of an amend. Such a commit is caught at the merge or the push.
- A bad commit already buried under merges lands only on the owner's override of `practice.bar`. It is then a debt row.
- The generator of the graded commit renders the fresh copy. A fix that changes the generator and the file to match passes.

### Reuse

`check_red_fix_limits`, `check_red_fix_legs`, `load_spec_paths` and `read_head_change` in `routed_commits.py`. The
`_rl_` block of `.githooks/pre-push`. `regen.py`'s reading of `[[generated]]` rows. `check_render_shape` and
`check_mirror_render` in `tools/policy/guard.py`, which already admit a faithful render at the commit. The step
programs under `tools/govkit/steps/`. Prior records: TOOL-aRoutedQuill-3, TOOL-aRoutedQuill-10, TOOL-aNimbleMend-10,
TOOL-dEarlyVerdict-1, TOOL-dEarlyVerdict-8, TOOL-dEarlyVerdict-10, TOOL-aSingleRefusal-2, TOOL-aSingleRefusal-5.

## Drawn from the session

> A commit already on the remote default branch never blocks a later push: report it once and file it as a visible debt
> record that names the landing that let it through.
— the request, 2026-12-25

> A hand edit of a guarded file must still be refused.
— the request, 2026-12-25

## Owner confirmation

Asked: how many files may one red-fix commit touch? Answer: "No file limit (Recommended)".
Asked: where should a bad commit that is already on the remote default branch be recorded? Answer: "One debt file (Recommended)".
Asked: should a merge into another branch also check the commits it brings in? Answer: "Check at merge (Recommended)".
Asked: do you want an independent review of the specs before any code is written? Answer: "Yes, review the specs (Recommended)".

After the second round of the spec audit, 2026-12-25:

Asked: in a repository with no remote, what should count as already landed? Answer: "Local default branch (Recommended)". The
option read: "Whatever is on local main counts as landed. Simple, and no repository can be blocked for good. But a bad commit
made directly on main is only recorded there, never refused; work on other branches is still refused."
Asked: should this build also fix the lander's misleading CONFLICTS message? Answer: "Yes, fix it here (Recommended)".
Asked: accept the four smaller choices? They were: re-render with the settings in the commit itself; print a line and let the
merge through where the default branch cannot be determined; remote CI runs only the commit rules; no setting for forks.
Answer: "Accept all four (Recommended)".
Asked: close the ask TOOL-dLinkedLibrary-120, with all eight commits staying as they are? Answer: "Close it (Recommended)".

Asked: do you approve the three specs so I can start building? They stood at rev-4, rev-3 and rev-3 in commit 39537b5ebb.
Answer: "Approve, build it", 2026-12-25.
