# Brief — TOOL-dTwinnedHeads-2: the closing review's three items over R18

**Serves:** research TOOL-dTwinnedHeads-2
**Caused-by:** TOOL-dTwinnedHeads-1

## The prompt

> Add a check that the sub-heads of a build brief and the roles kit's `brief` read family agree, so a brief section can no longer be left out of every role handoff without anyone noticing. […] Done: a sub-head on one side only, and not declared, turns the check red and names it; the shipped tree is green; the failing case is seen red. […] Merge and push only on the owner's explicit ask.

## The brief

### Goal
A kickoff checker that hangs is reported inside its bound, every remedy R18 prints clears the red it is printed for, and every branch of R18 is held by a case of arm 28.

### Items
1. M1 of `memory/builds/dTwinnedHeads/reviews/2026-12-24-review-TOOL-dTwinnedHeads-1-diff-review-round1.md`: one bounded runner of the kickoff checker in `tools/roles/handoff.py`, its output sent to a file and never to a pipe, used by R18 and by the two older calls the item names. The spec decides whether the runner also ends the process tree, weighing the inline copy and its parity row against a checker left running.
2. M2 of the same report: a `### Prompt` sub-head has its own message, which names the one remedy that works, and a declaration of `Prompt` has its own text. A declaration does not clear the sub-head. `help/roles.md` and `tools/roles/README.md` state the exception.
3. M3 of the same report: arm 28 gains the cases that hold the branches with none, so that taking any one branch out fails a case. The new cases of items 1 and 2 are among them, and the count is set once.

### Acceptance
1. With a checker that sleeps far past the bound, in both shapes the item names, R18 prints its `did not answer` line within a few seconds of the bound. The case asserts the elapsed time, and reds over the piped form.
2. With `### Prompt` under `## The brief`, and again with `Prompt` declared as well, the text printed names no remedy that leaves the leg red.
3. The spec lists each branch of R18 beside the case that fails when it is taken out, the starting failure and the lines outside `## The brief` included.
4. Every criterion names the committed case that holds it, beside the probe a pass can run by calling `check_brief_heads_arm` alone.
5. Files touched lists every path the build pass writes, its records and the generated files included.

### Gates
roles catalogue · roles render wiring · roles render selftest · spec tokens · writing practice · memory hygiene · lexicon naming predicates · docs · the full bar at the push boundary.

### Non-goals
The report's class-level suggestions: a source scan for a piped call with a bound, and new checklist questions. Any change to which sub-heads R18 refuses. Any other call in the kit that runs a child under a bound. The brief skeleton and the roles' `reads`.

### Limitations
The spec's order is 2. The spec of TOOL-dTwinnedHeads-1 is CLOSED and is not edited here; where its AC3 claimed a case for every branch, this unit's spec says it supersedes that claim. A shipped kit edit is Tier-2. No held self-test suite runs without the owner's typed `slow suites:`. A role agent runs no gate and no self-test, so the main loop observes each case red and green. No merge and no push without the owner's explicit ask. No kit version is minted here. The arm stays quick: a hanging case waits for the bound it sets and not for the child it started, and leaves no temporary directory that a live child still holds. Each edit stays small and additive, since the remote branch of build dFurnishedOrders rewrites much of this kit.

### Reuse
`run_breaker_draw` in `tools/roles/handoff.py` already runs a child under a bound with its output in a `tempfile.TemporaryFile`, and says why. `tools/lib/run_tree_kill.py` holds the canonical tree kill, which a consumer carries inline under the parity table of `tools/lib/resolve-python.test.sh`. `memory/gotchas/bounded-through-a-pipe-is-unbounded.md` records the class. `check_brief_heads_arm` in `tools/roles/render_agents.py` is the arm these cases join.

## Drawn from the session

> review-shape kind=diff-review round=1 intensity=full at=synth raw=10 confirmed=9 refuted=1 merged=0 unverified=0 blocker=0 high=0 medium=6 low=3
— agent, 2026-12-24, the closing review's own line

> Fourteen cuts of the rule, each with arm 28 called alone: thirteen failed the cases that expect the branch, and the cut of the `### Prompt` clause failed none.
— agent, 2026-12-24, the main loop's run in a scratch clone

## Owner confirmation

Asked: Ready — say go and I'll start, or adjust any field.
Answer: Add a check that the sub-heads of a build brief and the roles kit's `brief` read family agree […] Merge and push only on the owner's explicit ask. (the task the owner's starting session handed this session, 2026-12-24; the build method's M4 opens this unit, and the owner was not asked a second time)
