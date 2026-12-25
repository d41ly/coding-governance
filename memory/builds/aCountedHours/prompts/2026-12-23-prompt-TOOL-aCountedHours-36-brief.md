# Brief — aCountedHours: the four tested fixes to how a large build spends its time

**Serves:** research TOOL-aCountedHours-36 TOOL-aCountedHours-37 TOOL-aCountedHours-38 TOOL-aCountedHours-39
**Caused-by:** TOOL-aCountedHours-2

## The prompt

> Build all four

— the owner, 2026-12-23, answering "Build these four fixes next?" after the concept tests of 2026-12-22.

## The brief

### Goal

Four fixes, each the candidate that won its test in
`memory/builds/aCountedHours/build/2026-12-22-build-TOOL-aCountedHours-36-research-concept-tests.md`. Read that record whole:
it holds what each candidate buys, what it still needs, and which claims two skeptics corrected. The test scripts are in the
`concept-tests-instruments` record beside it. Build the winner, not a wider design.

### Items

They share files, so they build in this order, one after another.

1. **TOOL-aCountedHours-36, order 8, Tier-2, closes TOOL-aCountedHours-2.** `read_open_passes` in
   `tools/unattended/unattended.sh` calls `check_pass_open`, one history walk per key, before it drops the finished units.
   Move that call below the two status skips, just before the row is printed. Two consequences are yours to settle:
   - The notice on standard error would then name every finished unit, 170 of them late in W (PINNED 2026-12-22). Cut it to one
     short line, or drop it, and move the suite's assertions on it. The skips can no longer say that they released an open key.
   - The comment above the function says openness is asked first, and why. It must say what is now true.
   Look at the other callers of `check_pass_open` and `pass_commit` for the same order, and change none without a measured reason.

2. **TOOL-aCountedHours-37, order 9, Tier-2, closes TOOL-aCountedHours-3.** `tools/run-gates/pass-legs.sh` gains a way to
   check a named commit in a copy of its own: a detached worktree at that commit, the same legs, the caller's record and the
   red rows of the copy's gate ledger brought back to the caller's, and the copy removed whatever the outcome. Without the new
   argument nothing changes. Then the text that makes a build wait changes with it:
   - `nextAction` in `tools/workflows/unattended-unit.js` starts the check in the background, over the pass commit, and the next
     unit is dispatched beside it. A unit that consumes from the unit under check, or shares a declared file with it, waits for
     its verdict. A red is fixed before such a unit starts. Every check has returned before the closing bar.
   - One rule for a pass built in the run's tree and for one built in a worktree of its own: with a copy, neither has to
     wait, so a pass worktree is merged back without waiting for its legs.
   - The same rule in protocol section 12, `doc.build-method#m6-passes-commits-parallelism`, the verbs guide and the build
     Skill, each at its template with its live copy, and in `help/pass-legs.md`. The scout's return,
     `memory/builds/aCountedHours/build/2026-12-22-build-TOOL-aCountedHours-3-reuse-scout.md`, lists the places and the gaps.
   - Holding a dependent unit back is an instruction and not a refusal: a check killed half way must never wedge a run. Say so
     where the rule stands.

3. **TOOL-aCountedHours-38, order 10, Tier-2, closes TOOL-aCountedHours-4 and TOOL-aCountedHours-35.** A pass may commit a path
   its unit did not declare, unless another open unit's declaration covers that path. The rule is one predicate, asked in three
   places that cannot disagree:
   - **At the commit.** `check_commit_message` admits such a path with one line naming it, where today it refuses and prints a
     widening `--dispatch`. So the builder runs no command, and the three ways that command failed in W, the time limit, the
     order gate and the spec-token checker, no longer matter. It still refuses the path another open unit holds, a path under
     `SHARED_RECORDS`, a generator whose generated index another open pass declares, a fix pass's kept files, and an amend.
   - **At `tools/unattended/pass-tree.sh --merge`**, for a pass built in a worktree of its own, where no run binds the commit.
   - **At the close.** Check 23 of `tools/unattended/check-unattended.sh` counts an undeclared write whenever the windows of two passes
     overlapped, with a budget of 0. It should count it only where the overlapping sibling declared or wrote that path, and
     report it otherwise, as it reports a write of a pass that overlapped nobody.
   Then the builder's texts: the `steps-*` sections of `unattended-unit.js` and the builder role's "Write only the paths your
   unit declared". A builder in its own worktree has to know which paths other open units hold. Find the smallest way to tell
   it: the run-state file at `passBase` carries every row, and an argument handed by the main loop is the other candidate.
   Last, ask 35: `resolve_generated_indexes` in `tools/unattended/lib-unattended.sh` keeps the dots of `tools/run-gates/../gate-legs.json`,
   so the leg manifest is never admitted as the generated file it is.

4. **TOOL-aCountedHours-39, order 11, Tier-2, closes TOOL-aCountedHours-23.** A run starts two units at once where they share no
   declared file and neither consumes the other. What it stands on exists: one harness call per unit with `passBase` and `writes`,
   then `pass-tree.sh --merge`. What is missing:
   - `--plan` names the units a run may start now, at most two in flight, counting the passes already open. A candidate is READY; every
     unit of an earlier order is terminal, deferred or dispatched, or is in the group itself; it consumes from no
     unit that is not finished; and its spec's Files touched, generated outputs left out, meet no path of the other's or of an open
     pass. The order gate stays as it is: the replay found that removing it adds little.
   - `tools/workflows/unattended-build.template.js` says dispatch is strictly sequential, and hands out its roster that way. Say what is
     now true and why: two passes no longer race one index, since each commits on a branch of its own.
   - The verbs guide lets only "a group the build order marks parallel" run at once, and every unit is specced with an order of
     its own, so no group is ever marked. The group `--plan` names replaces that condition, there, in M6 and in the hand-out.
   - M6's second clause asks for more than the two declared facts. The replay ran 147 pairs on those two facts alone and one was
     wrong (PINNED 2026-12-22). Keep the clause as what a spec writer owes an edge for, and let the two declared facts decide the start.

### Acceptance

- Each unit's ask in `BACKLOG.md` states its own observable end. Each is met, by a probe over a scratch fixture.
- 36: the audit's standard output is identical before and after at the points the concept test replayed, once ages are removed.
- 37: with the calling tree changing during the run, the copy's leg verdicts equal a quiet run's; a red planted in the copy is
  returned by `readOpenReds` for the calling tree; no worktree is left after a green, a red and an interrupted run.
- 38: each refusal the item lists is still refused, and the same path is admitted with the holder closed.
- 39: `--plan` over fixtures: two free units are named; a shared file, an edge either way, an open pass holding a file and a
  third unit in flight each keep the second one out.
- Every new arm sits in its suite and is written so a staged break reds it. The main loop observes the breaks.

### Gates

The legs over the files each unit touches. The full bar runs once, at the end.

### Non-goals

- No supervisor or position-engine change: `tools/runtime/` and `tools/loop/` launch what they launch today. Say in unit 39 what a
  supervised build does with a named group.
- No attended build side by side. It has no run-state file, and `pass-tree.sh` needs one.
- No new policy key, and no lane count above two.
- No shared history read and no remembered answer for the open passes. The test found neither is needed.
- No change to what a `--dispatch` costs beyond unit 36. The spec-token checker stays as it is.
- Ask 34, the shared prompt file number.

### Limitations

- Another live build, dFurnishedOrders, edits some of the same files on its own branch. Whoever lands second reconciles, so
  keep each change small and local, and move no code that does not have to move.
- Suites run only on the owner's typed opt-in, so no builder runs one.
- A fixture repository goes under %TEMP%, never in the worktree, and no path in it may grow long.
- The shipped kits may spell no install path of this repository.
- The hooks and gates run on Windows with Git Bash, where each spawn is dear. A check on every commit adds no spawn per path.

### Reuse

- `read_open_passes`, `check_pass_open`, `check_unit_deferred`, `check_commit_message`, `verb_dispatch`, `verb_plan`, `read_files_touched`,
  `read_consumes_from`, `overlaps`, `covers`, `check_generated_output`.
- `design_lib.read_spec_writes` for the paths a spec declares.
- The worktree cut and removed by the lander's prepare step and by `pass-tree.sh`, before a third one is written.
- `readOpenReds` in `tools/hooks/scratch-guard.js`, which finds a red at any unlanded ancestor of HEAD.
- Classes: `fixed-base-assumes-one-commit-per-pass`, `two-answers-to-one-question`, `orchestrator-hand-off-owed-a-disposition`,
  `degradation-known-but-unreported`.

## Owner confirmation

Asked: Build these four fixes next?
Answer: Build all four

Asked on 2026-12-22: Should the specs get an adversarial review before any code is written?
Answer: No, go straight to code
