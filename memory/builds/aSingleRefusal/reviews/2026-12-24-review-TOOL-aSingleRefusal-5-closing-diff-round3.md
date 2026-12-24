**Serves:** diff-review TOOL-aSingleRefusal-5
**Caused-by:** TOOL-aSingleRefusal-5

# Closing diff review, round 3: aSingleRefusal, the foreign-index guards and the refusal of a crashed limits check

Tier-2 · 2026-12-24 · adversarial fan through `tier2-review.js`: 5 finder lenses (`gov-reviewer`), 3 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`).

The subject is unit 5, which answers H1 and H2 of `2026-12-24-review-TOOL-aSingleRefusal-3-closing-diff-round2`. A render of the commit hook no longer writes into a foreign index, and a red-fix limits check that crashes refuses the push. Every line ref in the items is pinned to its blob at `a94d0c94e9709c4f54e46ac5f705a9975b8a62a5`.

**Reviewed range:** `aa8261027d5caf454d8e94d03540aa66731efbaf...a94d0c94e9709c4f54e46ac5f705a9975b8a62a5`. **ROUND 3.**

## Verdict: CLEAN WITH FIXES

**No item should stop the push.** The waiting push of local main can go ahead on this review.

- **M1 need not stop the push.** The refusal is correct today for every exit it covers. A test arm for exits above 2 is missing.
- **L1 need not stop the push.** One printed sentence is untrue on two uncommon paths. No decision of the hook changes.
- **L2 need not stop the push.** A help page describes exit 2 wrongly. The hook's own line is right about it.
- **L3 need not stop the push.** Two terms of one test arm prove nothing. The arm's other terms still can fail.

The 6 confirmed findings describe 4 defects. None is a blocker or high.

## Review shape

Intensity **full** · raw **6** · confirmed **6** · refuted **0** · merged **0** · unverified **0** (0 uncertain) · precision **1.00**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| seams | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| verification | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |

- Adjudicated tally by item: 4 items, 0 BLOCKER, 0 HIGH, 1 MEDIUM, 3 LOW.
- Adjudicated tally by raw confirmed finding: 6 findings, 0 blocker, 0 high, 2 medium (ids 2, 4), 4 low (ids 1, 3, 5, 6).
- The tallies differ because M1 holds ids 2 and 4, and L1 holds ids 1 and 6.
- Every finding keeps its binding grade.

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 3/3 returned, 0 DIED.
- Demotions and discards: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 4 judged sound (ids 1, 2, 3, 4), 1 judged UNSOUND (id 5), 1 judged INSTANCE-ONLY (id 6), 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 0 RE-GRADED by the skeptic.
- Unverified findings: 0 answered UNCERTAIN by a skeptic, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Intent: 1 spec document supplied as `specs`, beside the range's commit messages.
- Checklist: 45 items from `--for-diff aa8261027d5caf454d8e94d03540aa66731efbaf..a94d0c94e9709c4f54e46ac5f705a9975b8a62a5`, split security 9, correctness 9, seams 9, verification 9, intent 9.
- By design: the caller's `byDesign`.
- Refuted findings shown: 0. Same-address pairs shown: 0. No twin flags.
- Dispositions: unclassed is refuse; 45 class slugs and 258 leg names were handed.

No lens or batch died and no verdict was demoted, so this run is complete.

The confirmed findings rest on reading the code. They report no replayed push, commit or suite. The commit message says that each new arm was run by itself, red and then green, and that no suite was run whole.

## Are H1 and H2 of round 2 closed?

"Not contested" means that no confirmed finding of this round disputes the closure. It is not a separate proof.

| Round 2 item | State after unit 5 |
|---|---|
| H1, the foreign-index guard compared the handed index with itself | Not contested. `check_staged_write` asks for the repository's own index without `GIT_INDEX_FILE`, and `write_commit_render` declines by name. One of the new arms carries two terms that prove nothing: L3 below. |
| H2, a crash of the limits check admitted the push | Not contested for the refusal itself. Its rule for exits above 2 has no arm: M1 below. |
| H2, the hook promised a bar that may not run | Partly closed. The new sentence is right for a push to another branch with no branch bar. It is still wrong on the covered path that H2 named: L1 below. |
| M1, M2, M3 and L1 of round 2 | Out of this unit's scope. Spec 5 section 3 leaves them until after the push. |

## MEDIUM

### M1 · No test drives the limits check to an exit above 2 (ids 2, 4)

**Should stop the push: no.** The shipped behaviour is correct.

**Where:** `.githooks/pre-push.test.sh@92c53fe0:3841`, with the two arms that match `(exit 1)` at `:3846` and `:3854`. The rule they should cover is the `*)` branch at `.githooks/pre-push@f6c4e291:1072`.

**What is wrong:** The hook refuses the push on every exit of the limits check but 0 and 2, and on exit 1 where no finding line is printed. Spec 5 says so in S3, "Observed by AC4", and its section 4 names "a crash or a signal's exit included" (`memory/builds/aSingleRefusal/spec/2026-12-24-spec-TOOL-aSingleRefusal-5.md@dc5eee30:29` and `:96`). Every crash arm raises `ImportError`, which is exit 1. The other stubs exit 1 with a finding line, or exit 2. The spec records exit 137 from a prototype run only (`:111`), and that run was not kept as an arm.

**Consequence:** If a later edit narrows the refusing branch to `1:*)` and lets the other exits go on, every arm stays green. A check killed by a signal or for lack of memory (exit 137, 139 or 143) would then publish an ungraded commit again. That is the defect of round 2's H2.

**Grades:** ids 2 and 4 medium, both binding.

**Fix (judged SOUND by a skeptic for both ids):** Add one push directly after the `ImportError` arm, with a stub of `import sys; sys.exit(137)`. Expect all of these:

- the push is refused with the token `red-fix-limits-unjudged`;
- the output holds `could not judge <sha8> (exit 137)`;
- the remote has no such branch.

`HEAD` is still the unpublished crash commit there, so no new commit is needed. One exit above 2 is enough, because the hook does not tell those exits apart.

**Left-shift gate:** that arm, run by the `pre-push self-test` leg. See it red by changing the hook's last case from `*)` to `1:*)` with a default that goes on. Disposition `class:observed-by-claim-no-arm-discharges` for both ids: the scope item names AC4, and AC4 never reaches the exits that the item adds.

## LOW

### L1 · The "NOT checked" line is still wrong about when a bar runs (ids 1, 6)

**Should stop the push: no.** Only a message is wrong, and letting these cases through is by design.

**Where:** `_rl_goes` at `.githooks/pre-push@f6c4e291:1057`, printed by the lines at `:1061`, `:1071` and `:1076`. `help/red-fix-lane.md@fe6e36ce:167-168` repeats the sentence.

**What is wrong:** Where the limits were not checked, the hook ends its line with "a bar grades it only on a push to the default branch, and on any other it goes out ungraded." That is untrue on two paths:

- **A default-branch push that a recorded green covers.** The hook prints "no bar runs" and exits 0 (`:2769-2777`). Its header (`:15-18`) says that a covered push does not grade legs that read history. The routed-commits leg is one of those. Round 2's H2 named this path.
- **A push to another branch with `GOV_BRANCH_GATE_CMD` declared.** That bar does run (`:1522-1541`) and can grade the commit.

AC6 of spec 5 searches only for the old phrase "still grades", so it cannot see this.

**Consequence:** On a covered push whose check exits 2, or that has no kit, no python or no listing, the operator reads that a bar grades the commit. None runs. Once published, the commit is hidden from this check by `--not --remotes`. A declared post-merge bar can still grade it. The covered case is rare, because the pushed commits must net to the tree of an earlier green. This repository declares no branch bar.

**Grades:** ids 1 and 6 low, both binding.

**Fix (id 6: the finder's proposal was judged INSTANCE-ONLY, and this is the skeptic's class-level fix):**

1. Use this text, which is true on every path: "it goes out ungraded unless this push runs a bar that grades it; a push to another branch, or one a recorded green covers, may run none."
2. Put it in `_rl_goes`, in `help/red-fix-lane.md`, in the shared text of spec 5 section 4 (`@dc5eee30:108`) and in `rl_line` of `.githooks/pre-push.test.sh@92c53fe0:3834`.
3. Reword S5 of spec 5 (`@dc5eee30:33`) to match. It now requires the line to say that only a push to the default branch has a bar that grades the commit, and it would contradict the new text.

The finder's proposal for id 6 is steps 1 and 2 without step 3, and cures the cited instance alone. The fix of id 1 was judged SOUND, and its wording adds "that no recorded green covers". This report takes the text of id 6 instead, because id 1's wording still says that a push to any other branch goes out ungraded.

**Left-shift gate:** one arm in `.githooks/pre-push.test.sh`, run by the `pre-push self-test` leg. It pushes to the default branch a tip whose tree has a recorded green, with a `Red-fix:` commit whose check exits 2. It expects both "no bar runs" and the corrected line. Disposition `class:amendment-leaves-its-other-half-standing` for both ids: the promise was corrected for one of the two paths that H2 named.

### L2 · The help page says that a check with no answer refuses the push, but every exit 2 goes on (id 5)

**Should stop the push: no.** Only the documentation is wrong.

**Where:** `help/red-fix-lane.md@fe6e36ce:159`, and its list of cases that go on at `:166-168`. The hook's branch is `.githooks/pre-push@f6c4e291:1070-1071`.

**What is wrong:** The page says that a check that "ends in any other way that is no answer, refuses the push too". It lists as cases that go on only a missing kit or python, a `Red-fix:` line that is no trailer, and a failed listing. The hook lets every exit 2 go on. `routed_commits.py` answers exit 2 for every refusal of its own (`tools/memory-tree/routed_commits.py@fa3d365d:2431-2433`): a missing `.memory-tree.conf`, a blank or bad `ROUTED_PATHS` or `ROUTED_COMMIT_CUTOFF`, or a git call that failed. It also answers 2 for an argument it does not know (`:2427-2429`), as an older kit does for this verb.

**Consequence:** A reader with a broken conf expects a refusal, while the hook publishes the commit ungraded. The hook's own line does say that the limits were not checked, with the exit.

**Grade:** id 5 low, binding.

**Fix (the finder's proposal was REJECTED; this is the skeptic's corrected fix):** State the rule on the page by exit alone.

- The push goes on, with one line that says the limits were not checked, where the check exits 2. Examples are a `Red-fix:` line that is no trailer, a `.memory-tree.conf` it cannot use, a git call that failed, or an older kit without the verb.
- The push also goes on where the kit or python is missing, or the listing fails.
- Exit 1 with a `routed-commits FAILED` line refuses as over a limit.
- Every other exit but 0 refuses as could not judge.

Do not tie exit 2 to the word REFUSED, because the unknown-argument answer does not print it. L1 changes the next sentence of the same paragraph, so make both edits together.

**Left-shift gate:** no existing leg reads this page's prose against the hook. The nearest check is one arm in the limits block of `.githooks/pre-push.test.sh` that runs the real script with a blank `ROUTED_PATHS`, and expects the push to land with the one line. That pins the case the page now leaves out. Disposition `class:two-answers-to-one-question`: the page and the hook state one rule and differ.

### L3 · Two terms of the stale-build-index arm cannot fail (id 3)

**Should stop the push: no.** The arm's other terms still test the guard.

**Where:** `.githooks/pre-commit.test.sh@ad9470eb:792-793`, in the arm that starts at `:790` with a reset to `$at`, set at `:784`.

**What is wrong:** The arm commits under a foreign index with a stale build index, and expects a refusal with `HEAD` unmoved. It first resets to `$at`, which is a `Red-fix: leg one` commit with no record. The join check J1 refuses any next commit over that `HEAD`, as the AC10 arm just above it (`:787-789`) shows. So the exit code and the comparison of `HEAD` hold even where the build-index guard is broken.

**Consequence:** The arm's title says more than those two terms prove. The arm can still go red through `check_reason_line`, which needs the decline that names the foreign index, and through the comparison of both indexes and the README. The sibling arms for the map start from a clean commit and do not share the fault.

**Grade:** id 3 low, binding.

**Fix (judged SOUND by a skeptic):** Reset to `$at~1`, the commit before the `fix: other` one. It has no `Red-fix:` trailer, and its README does not name the record. Set `at` to that commit too, so that the comparison of `HEAD` still holds. Check 9 alone then decides the exit.

**Left-shift gate:** the corrected arm, run by the `branch-guard self-test` leg. Put the `rev-parse` of `check_staged_write` back under `env`, and see the commit land. Disposition `class:criterion-asserts-what-its-own-command-cannot-show`.

review-shape kind=diff-review round=3 intensity=full at=synth raw=6 confirmed=6 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=2 low=4 agents=9 out-tokens=49012 trigger=- shape=- efforts=- role-sha=-
review-round round=3 limit=- prior=- count=0 state=-

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | .githooks/pre-push:1057 | low | low | confirmed | Observed at a94d0c94e9: .githooks/pre-push:1057 sets `_rl_goes` to 'a bar grades it only on a push to the default branch, and on any other it goes out ungraded.' The exit-2, missing-kit and failed-listing branches print it and go on. The same push can then reach the cover exit, which prints 'no bar runs' and exits 0 with RUNLOG_DECISION=covered. The hook's header says a covered push does not grade legs that read history. tools/gate-legs.json declares the routed_commits.py leg with a `history` read ('two commits with one tree and different messages grade differently'), so a new commit over an already-green tree can go out ungraded after this line. Round 2's H2 named the covered path explicitly. This diff wrote the new sentence and left that half uncorrected, so it is a defect in the fix, not a duplicate of the original. byDesign covers letting exit 2 through, not the wording. Only the message is affected: no decision changes, and a declared post-merge bar can still grade the commit. It need not stop the push. The proposed wording is true on the covered path and names every live copy: the hook variable, help/red-fix-lane.md, spec 5 section 4, and `rl_line` in the suite. All three printing lines share the one variable. | sound | - | class:amendment-leaves-its-other-half-standing |
| 2 | verification | .githooks/pre-push.test.sh@92c53fe0:3841 | medium | medium | confirmed | Read the whole limits block of .githooks/pre-push.test.sh at a94d0c94e9 and re-ran the finder's grep. The stubs there are `raise ImportError('x')` (exit 1), a script mixing that crash with a printed finding and sys.exit(1), and sys.exit(2). No arm drives an exit above 2. The hook's `*)` arm does refuse on such exits, so shipped behaviour is correct. But a mutant that refuses only on `1:*` and sends the rest to the print-and-go-on line would pass every limits arm. Spec 5 S3 and section 4 promise 'a crash or a signal's exit included', and exit 137 is recorded only from a prototype run. The effect is contained to a missing regression check, so it need not stop the push. The proposed arm is workable: after the ImportError arm, HEAD is still the unpublished `rl_crash` commit, the next arm overwrites the stub, and the named mutant would turn it red. One exit above 2 exercises the whole remaining class, because the hook does not distinguish among those exits. | sound | rule-stated-with-no-check-that-fails | class:observed-by-claim-no-arm-discharges |
| 3 | verification | .githooks/pre-commit.test.sh@ad9470eb:792 | low | low | confirmed | Read at a94d0c94e9. Line 784 sets `at` to the `Red-fix: leg one` commit, and the new arm at line 790 starts with `git reset -q --hard "$at"`. It stages only the prompt record into the foreign index, so no red-fix record answers that HEAD. The hook runs `build_records.py join red-fix --staged` under the handed index (.githooks/pre-commit:490), and J1 reports an unanswered fix at HEAD. The AC10 arm at lines 787-789 already asserts that refusal over the same HEAD. So the exit code and the HEAD comparison stay green even if the build-index guard is broken. The arm can still go red: `check_reason_line` needs the `render NOT staged` line naming alt.index under check 9, and the index and README comparison would see a render written into alt.index. The effect is limited to two terms that carry no evidence. This should not stop the push. The fix is sound: `$at~1` is the AC3 commit, which landed with a right README and has no Red-fix trailer, so check 9 alone decides, provided `at` is reassigned for the HEAD comparison. The sibling map arms at line 639 start from a clean fixture commit and do not share the fault. | sound | criterion-asserts-what-its-own-command-cannot-show | class:criterion-asserts-what-its-own-command-cannot-show |
| 4 | intent | .githooks/pre-push.test.sh@92c53fe0:3846 | medium | medium | confirmed | Spec 5 S3 (line 29) says any exit but 0 and 2 refuses, 'Observed by AC4', and its table (line 99) includes a signal's exit. In .githooks/pre-push.test.sh the only stubs that reach the refusing `*)` branch raise ImportError, which is exit 1, and both arms match `(exit 1)`. The other stubs exit 1 with a finding line, or exit 2. Spec line 114 records exit 137 only as a prototype run. I read the hook's case: narrowing the last branch to `1:*)` with a default that goes on would leave every arm green while a killed check let the commit through. The hook as shipped handles 137 correctly through `*)`, so this is a gap in the tests, not a live fault, and should not stop the push. The fix is sound: a stub with `sys.exit(137)` reaches the `*)` branch, produces `could not judge <sha8> (exit 137)` and the token `red-fix-limits-unjudged`, and goes red under the proposed break. | sound | staged-break-substitutes-a-synthetic-value | class:observed-by-claim-no-arm-discharges |
| 5 | intent | help/red-fix-lane.md:159 | low | low | confirmed | Read at a94d0c94e9. The help page says a check that 'ends in any other way that is no answer, refuses the push too', and its go-on list names only a missing kit or python, a `Red-fix:` line that is no trailer, and a failed listing. The hook's `2:*)` arm (.githooks/pre-push:1070-1071) lets every exit 2 go on. In routed_commits.py, `--red-fix-limits` calls load_conf, check_conf and run_git before it looks at the trailer. Each raises Refusal on a missing .memory-tree.conf, a blank or bad ROUTED_PATHS or ROUTED_COMMIT_CUTOFF, or a failed git call, and main maps every Refusal to exit 2. Unknown arguments also return 2. So the page tells a reader with a broken conf that the push is refused, while the hook publishes the commit ungraded. The go-on is by design. The page's description of it is new in this diff and wrong. The effect is documentation only, because the hook's own line states the exit and that the limits were not checked. It should not stop the push. The proposed fix states the rule by exit correctly, but it equates exit 2 with 'where it says REFUSED' and lists the older kit under that. The unknown-argument path prints `unknown arguments ...` and returns 2 without the word REFUSED, so the new sentence would be false for that case. | unsound | - | class:two-answers-to-one-question |
| 6 | intent | .githooks/pre-push:1057 | low | low | confirmed | Read at a94d0c94e9. `_rl_goes` (.githooks/pre-push:1057) says 'a bar grades it only on a push to the default branch, and on any other it goes out ungraded'. (1) The covered path prints 'no bar runs' and exits 0. The header at :15-18 says a covered push does not grade legs that read history, and gate-legs.json declares `reads.history` for the routed-commits leg. So a default-branch push can also go out ungraded, which the text does not say. Round 2's H2 named this path as one where the promise is false. (2) With GOV_BRANCH_GATE_CMD set, a push to another branch runs that bar, and a declared run-gates.sh can grade the commit, so the flat 'on any other it goes out ungraded' can be false. help/red-fix-lane.md:167-168 repeats the sentence. This diff wrote the text, and the by-design list covers the go-on, not the wording. Round 2's repair step suggested similar words, but that does not make them true. Only a message is wrong. The covered case needs a rare shape such as a fix and its revert on top of a green, and this repository sets no branch bar. It should not stop the push. The proposed text is true on every path, but the fix list leaves the spec's S5, which requires the line to say 'that only a push to the default branch has a bar that grades the commit'. S5 would then contradict the new line. | instance | - | class:amendment-leaves-its-other-half-standing |
