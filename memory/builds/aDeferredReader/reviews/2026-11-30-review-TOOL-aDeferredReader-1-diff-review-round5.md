**Serves:** diff-review TOOL-aDeferredReader-1 TOOL-aDeferredReader-2 TOOL-aDeferredReader-3
**Caused-by:** TOOL-aDeferredReader-1

# aDeferredReader — Tier-2 diff review, round 5

*2026-11-30. This review reads the cumulative diff landing on main for build aDeferredReader, units TOOL-aDeferredReader-1, -2 and -3. It is the closing review after the round-4 fix pass, TOOL-aDeferredReader-1 rev-8, which gives each clause of `read_spec_token` its own `reader-coverage-deferred` sub-case. Five finder lenses ran, then skeptic batches told to refute each finding, then this synthesis. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer. Intent: 3 spec documents were supplied as `specs`, beside the range's commit messages. The checklist had 34 items, each assigned to exactly one lens: security 7, correctness 7, seams 7, verification 7, intent 6. By design: none supplied, with no caller byDesign and no checklist block. Lens notes: none supplied, so every lens ran on the kit's generic brief.*

**Range reviewed: `78dbe002f4ca1547f88d099614e5660d4da335e5...00daac31468c9aeb181e0bcaa91df196a7428162`**

**Round: 5.**

## Verdict: CLEAN WITH FIXES

By item there are 2: 1 medium and 1 low. By raw confirmed finding there are 2: 1 medium (id 1) and 1 low (id 2). There are no blockers and no highs. Each finding is its own defect. Nothing wrong ships: the production reader threads `kit` correctly, and the rev-8 plants separate the two clauses of `read_spec_token`. One item is a fixture coverage gap. The other is a missing left-shift record.

Review shape: intensity full, raw 2, confirmed 2, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| correctness | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| seams | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| intent | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |

Run integrity: lenses 5/5 returned, 0 DIED. Skeptic batches 2/2 returned, 0 DIED. 0 contradictory verdicts were demoted to unverified. 0 orphaned duplicate refutations were demoted. 0 duplicate refutations were counted as merged confirmations. 0 spurious verdicts were discarded, and there were 0 duplicates. Fixes on confirmed findings: 2 judged sound, 0 judged UNSOUND, 0 judged INSTANCE-ONLY, 0 none proposed, 0 NOT JUDGED. Severity on confirmed findings: 0 UNGRADED by the skeptic, 0 RE-GRADED. Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict. Refuted findings shown: 0. Same-address pairs shown: 0. Dispositions: 34 class slugs and 231 leg names were handed, and unclassed is refuse. Every counter is zero, so this run is complete.

Twins: none. No refuted finding was shown.

The round state is CONVERGED. Prior rounds confirmed 0, 1, 0 and 1 blockers, and this round confirms 0.

## Medium

### 1. `kit-root-threaded` does not guard the new `design_lib` load in `read_key_carriers` (id 1)

**Where:** `tools/policy/check_policy.py@0494bb8a:768`, the line `design_lib = load_or_refuse(policy.load_design_lib, kit)`. The loader is `tools/policy/policy.py@92e58bd5:1264`. The swap is at `tools/policy/check_policy.py@0494bb8a:4712`, and the global it replaces is bound at `:1649`. The claim is at `tools/policy/README.md@6f5cc123:932-934`.

**What is wrong:** `read_key_carriers` is new in this diff. It loads `design_lib` through `policy.load_design_lib`, which resolves the kit with policy.py's own module-global `resolve_kit_dir`. The `kit-root-threaded` case swaps only check_policy's global (`resolve_kit_dir = resolve_copy_only`). `tree_lib` goes through `check_policy.load_tree_lib` (:1656), so it meets the swap. `design_lib` never does. The case does reach the new load while the swap is in force: its expected red is the `has no reader` finding, which comes only after `carriers[owner] = read_key_carriers(...)` at :1099.

**Consequence:** suppose a later edit breaks the kit thread on this load, for example by calling `policy.load_design_lib(KIT)` or by dropping `kit`. `design_lib` would then resolve from the real kit, which holds the same code, and `kit-root-threaded` would stay green. The module-state arm would not catch it either, because it only blames a module left outside the real kit. So the README's sentence that "a module resolved from any other root reads as a Refusal" has no check that fails for this load. Production threads `kit` correctly today. The effect is limited to this fixture's coverage.

**Grades:** id 1 takes medium, its binding grade.

**Fix (judged SOUND by the skeptic):** have `read_key_carriers` load `design_lib` through a check_policy-local loader that calls the module-global `resolve_kit_dir`, for example a `load_design_lib(kit)` beside `load_tree_lib` at :1652. The alternative is for `kit-root-threaded` to also patch `policy.resolve_kit_dir` for its one call and restore it in the same `finally`. The probe for the build: in a scratch copy, change :768 to `load_or_refuse(policy.load_design_lib, KIT)` and run `check_policy.py --fixture` for `reader-coverage-carried`. Before the fix, `kit-root-threaded` stays green. After the fix, it must red as `refused`, naming the non-copy root.

**Left-shift gate suggestion:** add an arm to the `policy fixtures` leg that fails when check_policy.py calls any `policy.load_*` loader directly instead of through a check_policy-local loader that reads the swappable global. The class lives as `rule-stated-with-no-check-that-fails` until that arm exists.

## Low

### 2. The round-4 fix pass adds no left-shift record for its class (id 2)

**Where:** `memory/gotchas/rule-stated-with-no-check-that-fails.md@29d3abcb:88`, the fix bullet. The "Where it bit" paragraphs are at `:73-79`.

**What is wrong:** the round-4 review routed its class to `rule-stated-with-no-check-that-fails` "until a gate fits", and spec-1 makes the gate a non-goal (line 189). No commit in `889bce49a..00daac314` touches `memory/gotchas`. The gotcha has no "Where it bit" entry for round 4. Its fix bullet at :88 still asks only that a sub-case be "seen red with the rule dropped from the code". That is exactly what rev-7's single rev-6 revert satisfied, while the two clauses of `read_spec_token` stayed unpinned.

**Consequence:** the charter's [left-shift] rule requires a gate or a checklist entry for every confirmed finding, and here there is neither. The next rule made of several clauses can again be certified by one full revert. A reviewer sweeping this class gets no per-clause guidance. Today's code and fixture are unaffected, because the rev-8 plants do separate the clauses.

**Grades:** id 2 takes low, its binding grade.

**Fix (judged SOUND by the skeptic):** add two things to `rule-stated-with-no-check-that-fails.md`. Under "Where it bit", add a paragraph for aDeferredReader round 4, item 1 (TOOL-aDeferredReader-1 rev-7 to rev-8). Under "## The fix", add a bullet: a rule made of several clauses gets one sub-case per clause, each seen red with that clause alone dropped, and one full revert does not count. Then re-render `memory/gotchas/INDEX.md`.

**Left-shift gate suggestion:** add a `memory hygiene` arm that fails when a build closes while a closing review's confirmed `class:<slug>` disposition has no later commit touching that slug's gotcha file.

review-shape kind=diff-review round=5 intensity=full at=synth raw=2 confirmed=2 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=1 low=1 agents=8 out-tokens=46960 trigger=- shape=- efforts=- role-sha=-
review-round round=5 limit=- prior=0,1,0,1 count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | seams | tools/policy/check_policy.py@0494bb8a:768 | medium | medium | confirmed | I confirmed this against the code. The diff adds the line `design_lib = load_or_refuse(policy.load_design_lib, kit)` at tools/policy/check_policy.py@0494bb8a:768; the base has no read_key_carriers and no load_design_lib call in check_policy. policy.load_design_lib (tools/policy/policy.py@92e58bd5:1264) calls policy.py's own module-global resolve_kit_dir. kit-root-threaded (tools/policy/check_policy.py@0494bb8a:4711-4716) swaps only check_policy's global with `global resolve_kit_dir; resolve_kit_dir = resolve_copy_only`, the global bound at :1649. tree_lib goes through check_policy.load_tree_lib (:1656), so it meets the swap; design_lib never does. kit-root-threaded expects 1 graded key and a red (RC_CARRIED :4569), and that red is the `has no reader` finding, reached only after `carriers[owner] = read_key_carriers(...)` at :1099. So the new load runs while the swap is in force but never passes through it. If the kit thread on that load were dropped (for example `policy.load_design_lib(KIT)`), design_lib would resolve from the real kit, which holds the same code, and the case would stay green. The README sentence 'so a module resolved from any other root reads as a Refusal' predates this diff (base README line 895), but this diff added a module load it does not guard. Production threads `kit` correctly today, so nothing wrong ships. The effect is a coverage gap in one fixture, which makes it medium. | sound | rule-stated-with-no-check-that-fails | class:rule-stated-with-no-check-that-fails |
| 2 | intent | memory/gotchas/rule-stated-with-no-check-that-fails.md:88 | low | low | confirmed | The finding holds. `git log 889bce49a..00daac314 -- memory/gotchas` printed nothing: the four post-round-4 commits are 8732d118c, b416d313b, e1eccb6d4 and 00daac314, and none of them touches memory/gotchas. The gotcha's 'It bit again' paragraphs end with aDeferredReader round 1 (M3/L1) and have no round-4 entry. Its '## The fix' bullets ask only that a sub-case be 'seen red with the rule dropped from the code'. No bullet says that a rule with several clauses needs one red per clause. That is exactly the gap R4-1 exposed: rev-7's single revert of the fence rule plus the five-line bound left carrier-fenced-header green on each clause alone. The round-4 review (line 58) routes the class to this checklist entry 'until a gate fits', and AGENTS.md [left-shift] requires a gate or a checklist entry. The round-1 fix pass set the precedent of adding a 'Where it bit' paragraph, and this pass did not follow it. A partial mitigation is that the class entry already exists, and its parked-debt paragraph touches 'each clause seen red'. Still, the fix guidance has no per-clause rule. The consequence is records-only: today's code and fixture are correct, and the rev-8 plants separate the clauses. So it is low. | sound | - | new:fix-pass-adds-no-left-shift-record |
