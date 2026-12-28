# Revision: units 35, 44 and 50 lose the words unit 16's commit made false

**Serves:** research TOOL-dIndexedDesign-35
**Caused-by:** TOOL-dIndexedDesign-35

## The prompt

> Once the reground is complete, run both dIndexedDesign and dShippedRelease builds unattended in their own handoff session.

The owner's request, 2026-12-26.

## The brief

### Goal

Correct the specs of `TOOL-dIndexedDesign-35`, `TOOL-dIndexedDesign-44` and `TOOL-dIndexedDesign-50` where unit 16's pass commit `13ad8a5c35c36780cc867fca52c2a55fa329303b` made a sentence false, so each unit closes with nothing left to build.

### Items

1. `TOOL-dIndexedDesign-35` AC2 and AC3: the coverage agent's label is `find:coverage`, as `TOOL-dIndexedDesign-44` S2 requires, so "five `find:` agents and one coverage agent" and "no `find:` agent" are false as spelled. Say five spec-lens agents and one coverage agent, and no spec-lens agent.
2. `TOOL-dIndexedDesign-35` §4 Rollout: "This unit's own `--dispatch` meets unit 16's coverage refusal" is stale. The unit takes no dispatch: nothing is left to build, and it closes in a records commit. The owner set `design.coverage` to `warn` on main at `a030d58b0d`.
3. `TOOL-dIndexedDesign-44`: its arm in `tools/workflows/tier2-review.test.sh`, `runCoverageArms`, landed in unit 16's commit too. The Edges bullet to unit 50, "so this unit's own pass builds only its arm and observes its criteria", and Files touched, which lists the template, the render and the suite as this unit's work, are false. The unit builds nothing and its criteria are observed.
4. `TOOL-dIndexedDesign-50` §1 and S2: "Unit 44's own pass ... builds only its §7 arm" is false for the same reason. AC2 reads `git diff <p>^ <p>` over unit 44's pass commit, and AC3 a worktree at unit 35's pass commit, and neither unit has one now. Point each at the records commit that closes that unit, which must leave the template and the render unchanged.
5. One rev bump and one revision-log line per spec, naming this brief. The status words, and every criterion's label and number, stay as they are.
6. Read any other sentence of the three specs that says one of them has a pass that builds, and correct it the same way.

### Acceptance

No sentence of the three specs names a build, a dispatch or a pass commit of units 35, 44 or 50 that does not exist, and each criterion can be observed as worded.

### Gates

None in the pass.

### Non-goals

No code, no other spec, no scope item added or dropped, no criterion weakened.

### Limitations

Edit those three specs only, commit nothing, render no index, and leave the `gen:spec-records` regions and the binding lines byte-identical. State no bare figure.
