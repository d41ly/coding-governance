**Serves:** diff-review TOOL-aSingleRefusal-3 TOOL-aSingleRefusal-4
**Caused-by:** TOOL-aSingleRefusal-3

# Closing diff review, round 2: aSingleRefusal, the index git hands the hook and a crashed limits check at the push

Tier-2 · 2026-12-24 · adversarial fan through `tier2-review.js`: 5 finder lenses (`gov-reviewer`), 5 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`).

The subject is units 3 and 4, written after round 1 to close its findings. Unit 3 grades and renders the build index from the index file git hands the hook. Unit 4 stops reading a crashed limits check at the push as a limit breach, and adds test arms for the rules of the two hooks. Every line ref in the items is pinned to its blob at `1e3e4a68e2320842e4a0a13e966d651ad563fa1b`.

**Reviewed range:** `073584a427a8b0d610ae2425a5a3c399fd23907e...1e3e4a68e2320842e4a0a13e966d651ad563fa1b`. **ROUND 2.**

## Verdict: CLEAN WITH FIXES

No confirmed finding is a blocker, but two HIGH items bear on the waiting push. Both are regressions that a round 1 fix introduced.

- **H1 should stop the push.** The guard that keeps the build-index render out of a foreign index can no longer decline when the hook calls it.
- **H2 should stop the push unless the owner accepts it.** A crash of the red-fix limits check now admits the push, and the hook says a bar will grade the commit when none may run.
- **M1, M2, M3 and L1 need not stop the push.** They are missing test selection or missing arms over behaviour that is correct today.

The 14 confirmed findings describe 6 defects.

## Review shape

Intensity **full** · raw **14** · confirmed **14** · refuted **0** · merged **0** · unverified **0** (0 uncertain) · precision **1.00**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |

- Adjudicated tally by item: 6 items, 0 BLOCKER, 2 HIGH, 3 MEDIUM, 1 LOW.
- Adjudicated tally by raw confirmed finding: 14 findings, 0 blocker, 3 high (ids 1, 4, 13), 9 medium (ids 2, 3, 5, 6, 7, 9, 10, 11, 14), 2 low (ids 8, 12).
- The tallies differ because H2 holds ids 1, 5, 7 and 13, M1 holds ids 2, 6 and 9, and M2 holds ids 3, 8, 11 and 14.
- Every finding keeps its binding grade.

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 5/5 returned, 0 DIED.
- Demotions and discards: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 5 judged sound (ids 2, 3, 6, 9, 10), 4 judged UNSOUND (ids 1, 5, 7, 12), 5 judged INSTANCE-ONLY (ids 4, 8, 11, 13, 14), 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 2 RE-GRADED by the skeptic (id 3, low to medium; id 5, high to medium).
- Unverified findings: 0 answered UNCERTAIN by a skeptic, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Intent: 5 spec documents supplied as `specs`, beside the range's commit messages.
- Checklist: 60 items from `--for-diff 073584a427a8b0d610ae2425a5a3c399fd23907e..1e3e4a68e2320842e4a0a13e966d651ad563fa1b`, split security 12, correctness 12, seams 12, verification 12, intent 12.
- By design: the caller's `byDesign`.
- Refuted findings shown: 0. Same-address pairs shown: 0. No twin flags.
- Dispositions: unclassed is refuse; 60 class slugs and 258 leg names were handed.

No lens or batch died and no verdict was demoted, so this run is complete.

H1 was probed at the function, with the policy read and the render inputs stubbed. No whole `git commit` was replayed. H2 was read in the code, and the suite's own arm asserts its outcome. No push was run.

## Is each round 1 item closed?

"Not contested" means that no confirmed finding of this round disputes the closure. It is not a separate proof.

| Round 1 item | State after units 3 and 4 |
|---|---|
| H1, check 9 and the render read the wrong index | Not contested for the index they read. The repair disabled the foreign-index guard: H1 below. One half of its safety rule has no arm: M3 below. |
| M1, a crash is reported as a limit breach | Closed at the push for the false message. The repair turned the refusal into an admission: H2 below. It also tied the refusal to a printed line whose change selects no joining test: M1 below. Spec 4 section 3 leaves `commit-msg` as it was, on purpose. |
| M2, published fixes excluded with no arm | Not contested. |
| M3, the map's test name tied to nothing | Not contested for the map test. The same guard gap stands for other files that the suites run: M1 and M2 below. |
| M4, the dirty-tree decline tested in one form | Not contested. |
| M5, a leg with no refusal line drops off the list | Not contested. |
| L1, signature output in the listing | Not contested. |
| L2, passing tests joined into a fault | Not contested. |
| L3, decline reasons with no arm | Partly closed. Four reasons still have none: L1 below. |
| L4, nothing counts the runs of each leg | Not contested. |
| L5, policy texts name the build index alone | Not contested. |

## HIGH

### H1 · The render's foreign-index guard compares the handed index with itself (id 4)

**Should stop the push: yes.**

**Where:** `tools/memory-tree/tree_lib.py@9ecfe307:681` takes `GIT_INDEX_FILE` off the leak list. The guard it disables is `check_staged_write`, at `tools/memory-tree/gen_build_index.py@0c98c22c:1384-1394`. The hook sets the opt-in at `.githooks/pre-commit@de313f0f:457`.

**What is wrong:** `--write-staged` must decline when the index it was handed is neither the repository's own index nor that index's `.lock`. It learns the repository's own index from `git rev-parse --git-path index`. Unit 3 made the kit keep `GIT_INDEX_FILE` in git's environment when `GOV_HOOK_INDEX` names the same path. Git then answers that question with `GIT_INDEX_FILE` itself, so the guard compares the handed path with itself and always passes. The hook always sets `GOV_HOOK_INDEX` on this call, so the guard is dead on the only path that uses it.

**Consequence:** Take a plain or `-a` commit run with the user's own `GIT_INDEX_FILE` naming a private index or another worktree's index, while the build index is stale. `memory.staged-render` is on in this repository. Before this range the render was declined by name. Now:

- The hook writes the rendered files into this work tree and runs `git add` on them into the foreign index. That breaks the rule that a render never writes to another worktree's index.
- The repository's own index never receives them. After the commit it holds the reverse of the render, and the next commit can silently undo it.

The existing arm `TOOL-aTrimmedWait-3 AC3` (`tools/memory-tree/gen_build_index.py@0c98c22c:6870`) stays green because it runs without `GOV_HOOK_INDEX`.

A skeptic called `check_staged_write` both ways. With `GIT_INDEX_FILE` alone it declined by name. With `GOV_HOOK_INDEX` equal to it, it returned `(True, '')`.

**Grade:** id 4 high, binding. The path is narrow, since the user must commit under their own `GIT_INDEX_FILE` with a stale index.

**Fix (the finder's proposal was judged INSTANCE-ONLY; this is the skeptic's class-level fix):**

1. In `check_staged_write`, run the `rev-parse` for `own` under an environment without `GIT_INDEX_FILE`. Keep the later `env["GIT_INDEX_FILE"] = hook_index`. A `git commit -a` still passes, because the index's `.lock` is allowed.
2. In `write_commit_render` of `.githooks/pre-commit@de313f0f:340-341`, once `own` is known, decline by name when `partial` is empty, `hook_index` is set, and `hook_index` is the same file (`-ef`) as neither `$own` nor `$own.lock`. This function stages the codebase map into the handed index and never compares the two. That gap predates this range, but it is the same write to a foreign index.

The finder's proposal is step 1 with an extended self-test arm, and cures the cited instance alone. The specs' bar on editing the code of `gen_build_index.py` needs a line of revision.

**Left-shift gate:** one arm for each renderer that runs the real hook with a foreign `GIT_INDEX_FILE`. Each expects the named decline, with the foreign index and the work tree unchanged. Also run the existing `TOOL-aTrimmedWait-3 AC3` arm a second time with `GOV_HOOK_INDEX` equal to the foreign path, and see it red on the current code. Disposition `gate:build-index selftest`.

### H2 · A crash of the limits check admits the push, and the hook says a bar will grade it (ids 1, 5, 7, 13)

**Should stop the push: yes, unless the owner accepts the admission that spec 4 records.** (PINNED 2026-12-24)

**Where:** `.githooks/pre-push@093646aa:1066-1068`. The exits where no bar runs are `:1532` (`skip-nondefault`) and `:2757-2766` (`covered`).

**What is wrong:** The hook now refuses only on exit 1 beside a line that opens with `routed-commits FAILED`. Any other non-zero exit prints the output and "the bar still grades it", and refuses nothing. An uncaught Python exception exits 1 without that line, so a crash goes through. At the base of this range every exit 1 refused.

The printed promise is also false on two paths:

- **A push to a non-default branch.** With no `GOV_BRANCH_GATE_CMD` declared, the hook exits 0 and runs no bar. This repository's `.githooks/gate-env.sh` names that key only in a comment.
- **A default-branch push covered by a recorded green.** No bar runs, and the hook's header (`:15-18`) says a covered push does not grade legs that read history. The routed-commits leg is one of those.

The "the bar still grades them" text in the failed-listing line (`:1058`) and the missing-kit line (`:1072`) has the same fault.

**Consequence:** Take a broken or half-installed memory-tree kit, an unpublished `Red-fix:` commit over a limit, and a push to a feature branch. The commit is published ungraded. A remote-tracking ref then reaches it, so `--not --remotes` hides it from this check on every later push. The default-branch bar refuses it later, when no waiver excuses it and only a history rewrite cures it. The stated security model says a crash must not admit a push.

Spec 4 section 4 accepts the ungraded branch push in words, and the arm `TOOL-aSingleRefusal-4 AC1` (`.githooks/pre-push.test.sh@afc93b32:3835`) asserts it. The caller's by-design list does not cover it, so the two statements of intent disagree and the owner must settle it.

**Limits of the claim:** The covered path is rare. A cover needs the green's commit to be an ancestor of the pushed tip, so an amended or reworded commit on main does not take it, contrary to the example in id 5. A fix and its revert on top of a green could. The traceback and a NOT checked line are printed, so the hook does not certify the commit.

**Grades:** ids 1 and 13 high, ids 5 and 7 medium, all binding. The path needs both a crash and an over-limit fix.

**Fix (ids 1, 5 and 7: proposals REJECTED, and this is the skeptics' corrected fix; id 13: proposal judged INSTANCE-ONLY):**

1. Exit 0 passes. Exit 1 with a line opening `routed-commits FAILED` refuses as `red-fix-limits`, as now.
2. Exit 2 stays a printed line and no refusal. Reword the line so that it does not promise a bar: the bar grades the commit only on a push to the default branch, and otherwise it goes out ungraded.
3. Every other non-zero exit, including exit 1 without the FAILED line, prints its output and sets a second flag, for example `_rl_dead=1`. After the loop, refuse on that flag with its own reason, "the limits check could not judge `<sha>` (exit N)", and its own journal rule, for example `red-fix-limits-unjudged`.
4. Correct the same promise in the failed-listing and missing-kit lines. Both keep landing the push.
5. Turn the AC1 crash arm to expect the refusal, and leave the exit-2 and missing-kit arms expecting a landing. Add an arm where a commit with `Red-fix:` in its body, outside the trailer block, still lands.
6. Amend spec 4 S1, AC1 and section 4, the block comment, and `help/red-fix-lane.md@0e433268:159`.

**Where the skeptics disagree:** The class-level fix for id 13 also refuses exit 2. This report does not take that part, because three skeptics showed that it blocks legitimate pushes. The listing matches a `Red-fix:` line anywhere in a message, and the script answers exit 2 for one outside the trailer block. An older kit that does not know the verb also answers exit 2. Spec 2 lets both through on purpose (`memory/builds/aSingleRefusal/spec/2026-12-23-spec-TOOL-aSingleRefusal-2.md@6c988060:141` and `:159`). For the same reason exit 2 should not be tied to a `routed-commits REFUSED` line, as the notes for ids 5 and 7 suggest: the script's unknown-arguments answer does not print one.

The finder's proposal for id 13 cures the cited instance alone, because a signal exit or a launcher failure would still be admitted.

**If the owner accepts the admission instead:** steps 2 and 4 are still owed for every line that promises a bar, the crash line included, because the text is false either way.

**Left-shift gate:** the turned AC1 arm in `.githooks/pre-push.test.sh`, run by the `pre-push self-test` leg. It pushes an over-limit fix to a non-default branch with a script that raises `ImportError`. It expects the could-not-judge reason, not the over-limits one, and no ref on the remote. See it red on the current code. Disposition `class:swallowed-delegate-reads-as-clean` for all four ids.

## MEDIUM

### M1 · A change to the script that prints the refusal line selects no test that joins it to the hook (ids 2, 6, 9)

**Should stop the push: no.**

**Where:** the guard of `pre-push self-test` at `tools/gate-legs.json@1a6a02f8:843`, rendered from `[gate_leg.gov]` in `tools/govkit/entries/push-main.kit.toml@8ea8ea5f`. The hook reads the line at `.githooks/pre-push@093646aa:1066`, and the script prints it at `tools/memory-tree/routed_commits.py@fa3d365d:2366`.

**What is wrong:** The push refusal now depends on the literal `routed-commits FAILED`, which another kit prints. The only suite that runs the real script through the hook is guarded by `.githooks/` and `{prefix}/lib/`. A change to `routed_commits.py` alone therefore does not select it.

The script's own selftest is selected, but it does not check that line. Its `--red-fix-limits` arms assert the exit code and the limit texts. The arm that asserts an opening line (`:1739`) reads the range leg's separate print at `:834`. The skeptic's note on id 2 says that arm would catch a reworded print. Ids 6 and 9 show that it would not, and the code agrees with them.

**Consequence:** Reword the print at `:2366`, or the `SAY` constant, and a real breach falls to the NOT checked branch and is pushed with no selected leg red. Spec 4 section 4 names the push suite's real-script arms as the safeguard against exactly this. Before this range the hook read only the exit code, so the wording did not matter. The two strings match today.

**Grades:** ids 2, 6 and 9 medium, all binding.

**Fix (all three proposals judged SOUND by the skeptics):**

1. Add `{prefix}/memory-tree/routed_commits.py` and the modules it imports, `tree_lib.py`, `commit_trailers.py` and `history_store.py`, to the guard under `[gate_leg.gov]`. Then render the manifest with `python tools/run-gates/leg_factory.py --write`.
2. Have the `run_limits_verb` arms in `routed_commits.py` assert that an over-limit answer has a line starting with `routed-commits FAILED`, typed and not built from `SAY`.

**Left-shift gate:** that typed assertion in the `routed-commits selftest` leg, seen red with the print at `:2366` reworded in a scratch copy, plus the guard entry. Confirm that a change to `routed_commits.py` alone selects the `pre-push self-test` leg. Disposition `class:held-suite-guard-misses-a-sibling-kit` for all three ids.

### M2 · The `branch-guard self-test` guard omits files its new join arm runs (ids 3, 8, 11, 14)

**Should stop the push: no.**

**Where:** `tools/govkit/registry.toml@1a708523:628`, rendered at `tools/gate-legs.json@1a6a02f8:2826`. The arm is `.githooks/pre-commit.test.sh@c50e630b:768`.

**What is wrong:** Unit 4 added an arm for the red-fix join (`TOOL-aSingleRefusal-4 AC10`). It copies every `*.py` of the memory-tree kit and runs the real `build_records.py new red-fix`. It then commits through the hook, which runs `join red-fix --staged`. That path reads records through `design_lib.py` and commits through `routed_commits.py`. The guard names only three files of that kit: `check-memory-hygiene.sh`, `tree_lib.py` and `gen_build_index.py`.

**Consequence:** Suppose a change to `build_records.py`, `design_lib.py` or `routed_commits.py` makes the join ignore the index git handed the hook, or rewords its `J1` line. The only arm that would notice is then skipped, even when the held self-tests are asked for. The shipped join is correct today, and a full run ignores guards.

**Grades:** ids 3, 11 and 14 medium, id 8 low, all binding.

**Fix (id 3 judged SOUND, with the directory as its better option; ids 8, 11 and 14 judged INSTANCE-ONLY, and this is the skeptics' class-level fix):** in the `branch-guard self-test` row, replace the three memory-tree file entries with `{prefix}/memory-tree/`, and add `{prefix}/run-gates/`, whose `run-gates.sh` and `*.py` the same suite copies and runs (`.githooks/pre-commit.test.sh@c50e630b:309-321`). Then render the manifest with `python tools/run-gates/leg_factory.py --write`. Naming only the join's direct readers, as the finders' file lists do, cures the cited instance and leaves siblings such as `commit_trailers.py` and `id_grammar.py` out.

**Left-shift gate:** confirm that a change to `build_records.py` alone, to `design_lib.py` alone and to `commit_trailers.py` alone each selects the leg. The class returned one round after round 1's M3, so a check is worth designing that compares the kit files a held suite copies with its leg's guard. Disposition `class:held-suite-guard-misses-a-sibling-kit` for all four ids.

### M3 · No committed test covers the case where the opt-in must not apply (id 10)

**Should stop the push: no.**

**Where:** `tools/memory-tree/tree_lib.py@9ecfe307:681`.

**What is wrong:** `GIT_INDEX_FILE` must still be dropped when `GOV_HOOK_INDEX` is unset or names another path. Spec 3's AC4 observes that only with a command typed by hand. No suite sets `GOV_HOOK_INDEX` itself. The hook only ever sets it to the same path as `GIT_INDEX_FILE`, so the new arms run only the matching case. The parity arm at `tools/memory-tree/gen_build_index.py@0c98c22c:9265` runs with neither variable paired, so it catches only an unconditional removal.

**Consequence:** Weaken the condition to "any set value of `GOV_HOOK_INDEX`", the break AC4 names, and every suite stays green. A stray `GIT_INDEX_FILE` from another repository or worktree could then steer the kit's listings. The shipped condition is correct: the finder ran the four states and got True, True, True, False.

**Grade:** id 10 medium, binding.

**Fix (judged SOUND by the skeptic):** add one arm to the build-index selftest, whose guard already covers `{prefix}/memory-tree/`. It imports `tree_lib` in a child process under four environments: neither variable set, `GIT_INDEX_FILE` alone, two different paths, and one path. It expects True, True, True, False for `'GIT_INDEX_FILE' in GIT_ENV_LEAKS`.

**Left-shift gate:** that arm, in the `build-index selftest` leg, seen red with the equality replaced by a truth test of `GOV_HOOK_INDEX`. Disposition `class:rule-stated-with-no-check-that-fails`.

## LOW

### L1 · Four decline reasons of the render still have no arm (id 12)

**Should stop the push: no.**

**Where:** the loop at `.githooks/pre-commit.test.sh@c50e630b:654`, over `.githooks/pre-commit@de313f0f:338`, `:340`, `:343` and `:345`.

**What is wrong:** Spec 4's S9 says every reason the hook can give for a render that did not happen has an arm. The loop's twelve states never reach four of them:

- `git could not list the work tree's changes`
- `git could not name its index`
- `no temporary file for the index as it stood`
- `the index as it stood could not be copied`

**Consequence:** S9 reads as met when it is not. If the copy branch lost its `return 1`, the render would go on with an empty backup of the index, and a refused commit is restored from that backup. The suite would stay green. The temporary-file branch is safer, because the copy after it fails anyway. No behaviour is wrong today.

**Grade:** id 12 low, binding.

**Fix (the finder's proposal was REJECTED; this is the skeptic's corrected fix):** add four states to the loop, each expecting its own reason under the map's entry with the map unchanged.

- **No temporary file:** run the commit with `TMPDIR` at an absent directory. See it red with that branch's reason text replaced by another's. Cutting its `return 1` does not turn it red.
- **The other three:** export a bash function around the commit, since the hook runs under bash. `cp` returns 1. `git` returns 1 only for the exact arguments `diff --name-only`. `git` returns 1 only for `rev-parse --path-format=absolute --git-path index`. Every other git call passes through `command git`. See each red with its branch's `return 1` cut, and unset the functions after the state.

If any state is left out, narrow S9 to the reasons that have an arm and name the rest as unchecked.

**Left-shift gate:** those states, in the suite the `branch-guard self-test` leg runs. Disposition `class:observed-by-claim-no-arm-discharges`.

review-shape kind=diff-review round=2 intensity=full at=synth raw=14 confirmed=14 refuted=0 merged=0 unverified=0 blocker=0 high=3 medium=9 low=2 agents=11 out-tokens=104206 trigger=opt-in shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=- count=3 state=-

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | .githooks/pre-push:1067 | high | high | confirmed | Read at 1e3e4a68. The base's `1)` arm set _rl_bad for any exit 1, so a crash refused the push. The new `1:*'routed-commits FAILED'*` arm sends a crash (an uncaught exception exits 1, and the sibling imports run before main) to `*)`, which prints and sets no flag. The suite's AC1 crash arm asserts that an over-limit fix lands. A non-default push with no GOV_BRANCH_GATE_CMD then exits 0 as skip-nondefault, and gate-env.sh names that key only in a comment. A covered push exits 0 with no bar run, and the hook header says history-reading legs are not graded there. So `the bar still grades it` is false on both paths for that push. Spec 4 section 4 discloses the feature-branch case, but the stated security model says a crash must not admit a push, and the by-design block does not cover it. High and not blocker: it needs both a crash and an over-limit fix, and the traceback is printed. It should stop the push unless the owner accepts the admission. The fix is unsound as written: it refuses everything in `*)`, which includes exit 2. The listing greps the whole message, so a commit with a `Red-fix:` line in its body and not in its trailer block reaches the verb, which answers exit 2 because the lane does not grade it. Spec 2 (line 141) lets that through on purpose, as it does an older kit that does not know the verb (line 159). The fix would refuse those legitimate pushes and break the suite's exit-2 arm, which the finding does not mention. | unsound | - | class:swallowed-delegate-reads-as-clean |
| 2 | security | tools/gate-legs.json@1a6a02f8:843 | medium | medium | confirmed | The `pre-push self-test` leg's guard at 1e3e4a68 is [`.githooks/`, `{prefix}/lib/`], from the [gate_leg.gov] row of push-main.kit.toml. The base hook read only the exit code. This diff makes the refusal depend on the literal `routed-commits FAILED`, printed at tools/memory-tree/routed_commits.py@fa3d365d:2366. The push suite copies and runs the real script, and spec 4 section 4 names those arms as the safeguard against a reworded finding, yet a change to that script alone does not select the suite. Partly contained: routed_commits.py's own selftest types the word FAILED at line 1739, so rewording only the print would fail there. A change of SAY, or of the print and its selftest together, passes there and turns the push refusal into an admission. It does not need to stop the push. The fix is sound when the entries go in the [gate_leg.gov] guard that the manifest renders from, and include commit_trailers.py and history_store.py beside tree_lib.py, which its wording `the modules it imports` covers. | sound | held-suite-guard-misses-a-sibling-kit | class:held-suite-guard-misses-a-sibling-kit |
| 3 | security | tools/govkit/registry.toml@1a708523:628 | low | medium | confirmed | The AC10 arm added in this range runs the real `$mt/build_records.py new red-fix` at .githooks/pre-commit.test.sh@c50e630b:768, then commits through the hook, which runs the join from the same file. It matches the `J1 · <sha> · leg one` text printed by tools/memory-tree/build_records.py@d031be55:858. The `branch-guard self-test` guard, in both tools/govkit/registry.toml@1a708523:628 and the rendered manifest, lists check-memory-hygiene.sh, tree_lib.py, gen_build_index.py and the map test, and not build_records.py. The diff edited this guard and added the arm, so the gap is in scope. A change to build_records.py alone leaves the suite unselected. This affects which suite is selected, so it is above cosmetic, but it is contained: shipped behaviour is correct today and the leg is held on demand. It does not need to stop the push. The fix is sound. Widening to `{prefix}/memory-tree/` is the better of its two options, since the fixture copies every *.py of the kit. | sound | held-suite-guard-misses-a-sibling-kit | class:held-suite-guard-misses-a-sibling-kit |
| 4 | correctness | tools/memory-tree/tree_lib.py@9ecfe307:681 | high | high | confirmed | Re-run and true. `GIT_INDEX_FILE=C:/nowhere/foreign.idx git rev-parse --path-format=absolute --git-path index` prints the foreign path. I called check_staged_write with the policy read and the render inputs stubbed. With GIT_INDEX_FILE alone it returned (False, 'the hook's index ... is neither ... nor its .lock ...'). With GOV_HOOK_INDEX equal to it, it returned (True, ''). tools/memory-tree/tree_lib.py@9ecfe307:681 takes GIT_INDEX_FILE off the leak list, so _build_git_env() keeps it and the guard at tools/memory-tree/gen_build_index.py@0c98c22c:1384-1394 compares the handed index with itself. pre-commit:457 always sets the opt-in on the --write-staged call. The base hook (line 453) did not, so this diff killed the guard. memory.staged-render is on in this repo's policy file. After that, cmd_write writes the work tree and runs `git add` into the foreign index. The path is narrow, because the user must commit with their own GIT_INDEX_FILE while the build index is stale, so high and not blocker. It does break the stated rule against writing to another worktree's index, so it should be fixed before the push. The fix restores this guard, and `-a` still passes because index.lock is allowed. It leaves the hook's other renderer open: write_commit_render (pre-commit:340-341) stages the codebase map into ${hook_index:-$own} on a plain commit and never compares the two. That gap was there at the base, but it is the same write to a foreign index. | instance | - | gate:build-index selftest |
| 5 | correctness | .githooks/pre-push:1066 | high | medium | confirmed | The core is true. At the base any exit 1 refused. Now an exit 1 with no `routed-commits FAILED` line falls to `*)` at pre-push:1066 and the push goes on. A push to a non-default branch exits at :1532 (skip-nondefault) with no bar unless GOV_BRANCH_GATE_CMD is set, so 'the bar still grades it' is false for that push, and the crash admits it against the stated model. Spec 4 accepts the ungraded branch push knowingly, but the caller's model says a crash must not admit a push, so the owner should settle it. Two parts are overstated. First, the amend or reword example over main is not covered: check_cover_record requires the green's sha to be an ancestor of the pushed tip, and an amended commit's old sha is not, so a bar runs. A cover needs a rarer shape, such as a fix and its revert on top of a green. Second, the bar of the later push to the default branch grades the range past the remote main, so a fix published on a branch is still refused there. The hook also prints the traceback and 'NOT checked', so it does not certify the commit. The effect is contained, hence medium. The fix is unsound because its `*)` arm also takes exit 2. The listing greps any message line opening `Red-fix:`, while the verb raises a Refusal (exit 2) for a commit whose final trailer block has no such trailer. An ordinary commit that only mentions it in its body would then block every push. It would also break the existing arm that an exit 2 lands (TOOL-aSingleRefusal-2 AC5), and the proposed message-only amend arm over a covering green cannot be built. | unsound | - | class:swallowed-delegate-reads-as-clean |
| 6 | seams | .githooks/pre-push:1066 | medium | medium | confirmed | True as read. pre-push:1066 refuses only beside a line opening `routed-commits FAILED`, which the verb prints at tools/memory-tree/routed_commits.py@fa3d365d:2366. The rendered `pre-push self-test` leg in tools/gate-legs.json is guarded by `.githooks/` and `{prefix}/lib/` only, so a change to routed_commits.py does not select the one suite that drives the real verb through the hook. The `routed-commits selftest` leg is selected by that change, but its run_limits_verb arms assert exit codes and the L1 to L4 texts and never the opening line. The arm that uses limits_head reads run_check, whose line is a separate print at :834. A rewording would therefore turn a refusal into 'NOT checked' with no selected test red, and spec 4 relies on such a test. The shipped strings match today, so it need not stop the push. The fix covers both sides: the guard entry selects the hook suite, and the verb's own arm reds in the kit's selftest. | sound | - | class:held-suite-guard-misses-a-sibling-kit |
| 7 | seams | .githooks/pre-push:1068 | medium | medium | confirmed | Read at 1e3e4a68. The case at .githooks/pre-push:1064-1069 refuses only on exit 1 beside a line opening `routed-commits FAILED`. A traceback (exit 1) falls to `*)`, prints `the bar still grades it` and sets no _rl_bad. A non-default push with no GOV_BRANCH_GATE_CMD then exits 0 at `skip-nondefault`, before any bar. The base refused every exit 1, so this diff introduced the admission. The AC1 arm asserts that an over-limit fix lands on refs/heads/crash. Spec 4 accepts the outcome openly (`A push to another branch whose check crashed publishes the fix with that line and no grade`), but the review's security model says a crash must not admit a push, and the by-design list does not cover it. The printed line is also untrue for that push. Medium: it needs a broken kit and an over-limit fix together, the traceback and a NOT checked line are shown, and the default-branch bar grades the range later. It should stop the push only if the owner holds the security model over spec 4. The fix as written is unsound: refusing every unrecognised non-zero exit also takes in exit 2, the script's deliberate Refusal. That exit covers a blank ROUTED_PATHS or ROUTED_COMMIT_CUTOFF (check_conf) and a commit whose body has a `Red-fix:` line that is not a trailer, which the hook's --grep still selects. Those pushes would be blocked on every branch, and the existing arm `a verb that exits 2 is one line, and the push lands` would go red, though the fix names only the AC1 arm. | unsound | - | class:swallowed-delegate-reads-as-clean |
| 8 | seams | tools/govkit/registry.toml@1a708523:628 | low | low | confirmed | The guard at tools/govkit/registry.toml@1a708523:628, and its render in tools/gate-legs.json@1a6a02f8:2826, lists only check-memory-hygiene.sh, tree_lib.py and gen_build_index.py from the memory-tree kit. The real-index block of .githooks/pre-commit.test.sh (line 735) copies every *.py of that kit. The AC10 arm (lines 768-772) runs the real `build_records.py new red-fix`, then the staged join through the hook, and matches `J1 · <sha> · leg one`. That line is printed at tools/memory-tree/build_records.py@d031be55:858, from commits read through routed_commits.read_routed_commits (:819). This diff added both the arm and the widened guard, so a change to either file does not select the leg. Coverage gap only, with no wrong behaviour today; it need not stop the push. The proposed directory entry cures the memory-tree part. The same row still omits the run-gates kit, whose run-gates.sh and *.py this suite also copies from the source tree and runs (lines 309-321). | instance | - | class:held-suite-guard-misses-a-sibling-kit |
| 9 | verification | .githooks/pre-push:1066 | medium | medium | confirmed | Evidence re-run at 1e3e4a68. `git grep 'routed-commits FAILED'` over tools and .githooks finds the literal only in .githooks/pre-push (1048, 1066). The `pre-push self-test` guard is `.githooks/` and `{prefix}/lib/` (tools/gate-legs.json@1a6a02f8:844-847, from [gate_leg.gov] in push-main.kit.toml), so a change to routed_commits.py does not select it. The `routed-commits selftest` leg is selected, but its verb arms (AC1 to AC4 of TOOL-aNimbleMend-10) assert only the exit code and the L1 to L4 text. Its limits_head is built from SAY and is matched against run_check, the separate print at :834, not the verb's print at :2366. A reword of that print would therefore turn a real breach into a `NOT checked` line and an admitted push, with no selected leg red. At the base any exit 1 refused, so this diff created the dependence. Medium: the literal matches today, the unselected push suite would catch it if run, and the default-branch bar still grades the range. It need not stop the push. The fix is sound: the guard entry selects the suite that joins the two files, and a typed literal in the selftest catches a reword of either SAY or the verb's print. | sound | decision-re-derived-by-a-second-process | class:held-suite-guard-misses-a-sibling-kit |
| 10 | verification | tools/memory-tree/tree_lib.py@9ecfe307:681 | medium | medium | confirmed | Re-ran the grep at 1e3e4a68e2. Outside the hook, GOV_HOOK_INDEX appears only in comments, the `_pyexempt` name list and tools/memory-tree/tree_lib.py@9ecfe307:681, so no suite sets it directly. The hook sets it only to `$hook_index`, the same path as GIT_INDEX_FILE. The parity arm at tools/memory-tree/gen_build_index.py@0c98c22c:9265 and the leak loop in tools/check-spec-tokens.test.sh@e72c8f23:2148 run without the variable, so they catch an unconditional removal but not a condition weakened to `any set value`. Spec 3's AC4 names exactly that break and is only a hand-typed `python -c`. The shipped equality test is correct by reading, so this is a missing check with contained effect and does not stop the push. Fix: the four-state child-process arm turns red on the `two different paths` state under that break, and the build-index selftest's guard already holds {prefix}/memory-tree/. | sound | - | class:rule-stated-with-no-check-that-fails |
| 11 | verification | tools/govkit/registry.toml@1a708523:628 | medium | medium | confirmed | The guard at tools/govkit/registry.toml@1a708523:628, and the row rendered from it in gate-legs.json, names only three memory-tree files: check-memory-hygiene.sh, tree_lib.py and gen_build_index.py. The suite copies every *.py of the kit (.githooks/pre-commit.test.sh@c50e630b:735) and runs the real `build_records.py join red-fix --staged` for the AC10 arm. `check_red_fix_join` lists records through design_lib.read_tracked_builds, which calls design_lib.run_git, and reads commits through routed_commits. A change to any of those three files alone does not select the leg. This diff added both the arm and the guard entries. Effect is contained: the leg is in the held `selftests` chunk, so the gap shows only when held legs are asked for. It does not stop the push. Fix: the three-file option cures the join's direct readers but leaves other modules the same arms run: commit_trailers.py and history_store.py (imported by routed_commits), id_grammar.py and record_causes.py (imported by build_records), and the backlog, library_views and similar siblings gen_build_index imports. Only the directory alternative cures the class. | instance | - | class:held-suite-guard-misses-a-sibling-kit |
| 12 | verification | .githooks/pre-commit.test.sh@c50e630b:654 | low | low | confirmed | The four reason texts at .githooks/pre-commit:338, 340, 343 and 345 occur nowhere else under .githooks or tools, and none of the twelve states in the AC4 loop reaches them. Spec 4's S9 says every reason has an arm, while its section 4 lists only five states, so S9 is overstated. No wrong behaviour today, so it does not stop the push. The impact holds for the cp branch: with its `return 1` cut, the render goes on with an empty before_index. It does not hold for the mktemp branch, where the next `cp` to an empty name fails and returns 1 anyway. Fix: I replayed the mktemp and cp lines with TMPDIR at an absent directory and the first `return 1` cut. The result was still rc 1 with `no temporary file for the index as it stood` in the reason, so the proposed no-temp arm stays green under its own staged break. The PATH stub for `git` should not work either: git puts its exec path, which holds its own git.exe here, first on PATH when it runs a hook (known git behaviour, not run here). | unsound | - | class:observed-by-claim-no-arm-discharges |
| 13 | intent | .githooks/pre-push:1066 | high | high | confirmed | Observed at 1e3e4a68e2. The `case` in .githooks/pre-push refuses only on `1:*routed-commits FAILED*`. Any other nonzero exit falls to `*)`, which prints 'the bar still grades it' and never sets _rl_bad. At the base, exit 1 set _rl_bad=1 and refused, so this diff introduced the admission. For a push with no default-branch ref and no GOV_BRANCH_GATE_CMD (gate-env.sh sets none, it only mentions it in a comment), the hook exits 0 as skip-nondefault, 'nothing to gate'. No bar runs, so the printed sentence is false there. The new AC1 arm in pre-push.test.sh asserts this exact outcome: it amends the over-limit commit, pushes it to refs/heads/crash with a routed_commits.py that raises ImportError, and expects rc 0 with the ref on the remote. The listing uses `--not --remotes`, so later pushes do not regrade the commit. The RANGE half of routed_commits.py reads no waiver. Spec 4 section 4 admits this in words ('publishes the fix with that line and no grade'), and round 1 asked for it. However, the review's stated security model says a crash must not admit a push and a hook that cannot decide must refuse, and the by-design list does not cover it. The path is narrow: a broken kit, an over-limit Red-fix commit and a feature ref. The traceback is printed and the default-branch bar still refuses later, so this is high and not blocker. It should stop the push unless the owner accepts the behaviour that spec 4 records. On the fix: it cures only exit 1 without the finding line. Exit 2, a signal exit and a launcher failure go through the same `*)` branch, are equally ungraded and would still be admitted with the same false sentence. The no-kit and failed-listing lines carry that false sentence too. | instance | - | class:swallowed-delegate-reads-as-clean (PINNED 2026-12-24) |
| 14 | intent | tools/govkit/registry.toml@1a708523:628 | medium | medium | confirmed | Observed at 1e3e4a68e2. The registry row's guard, and its render in tools/gate-legs.json, name .githooks/, check-memory-hygiene.sh, tree_lib.py, gen_build_index.py, test_codebase_map.py and lib/. The new AC10 arm in .githooks/pre-commit.test.sh copies every *.py of the real memory-tree kit. It runs the real `build_records.py new red-fix`, then a commit whose hook runs the real `build_records.py join red-fix --staged`, and matches the text 'J1 · <sha8> · leg one'. That text is built in build_records.py. The records are listed by design_lib.read_tracked_builds through design_lib.run_git, and the commits are read by routed_commits.read_routed_commits. None of those three files is in the guard. run-gates.sh `changed()` skips a guarded leg when no guard path moved, unless GATE_FULL is set or there is no base. A change to build_records.py alone therefore does not select this suite, even with GATE_SELFTESTS set. The diff added both the arm and the incomplete guard, so it is in scope. The shipped join is correct and a full run bypasses guards, so the effect is contained and this need not stop the push. On the fix: its first option names three files, but the arm also loads other siblings. build_records.py imports id_grammar, record_causes and record_kinds, and routed_commits.py imports commit_trailers and history_store, so the same gap would remain for them. Only the alternative it offers, the whole directory, closes the class. | instance | - | class:held-suite-guard-misses-a-sibling-kit |
