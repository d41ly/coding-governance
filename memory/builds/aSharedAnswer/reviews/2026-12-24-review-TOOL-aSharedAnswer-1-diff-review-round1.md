**Serves:** diff-review TOOL-aSharedAnswer-1
**Caused-by:** TOOL-aSharedAnswer-1

# aSharedAnswer: Tier-2 diff review of TOOL-aSharedAnswer-1, round 1

Tier-2 · 2026-12-24 · adversarial fan: 5 finder lenses (`gov-reviewer`), 1 skeptic batch (`gov-skeptic`), then this synthesis (`gov-synthesizer`). The range holds one unit, TOOL-aSharedAnswer-1, whose spec is `memory/builds/aSharedAnswer/spec/2026-12-23-spec-TOOL-aSharedAnswer-1.md`. Its code change is under `tools/policy/`: `readLandedRevision` keeps its answer per process and per checkout top. Every line ref in the item below is pinned to its blob at the reviewed sha `27d5d2f3`.

**Reviewed range:** `c98353bda398a0fed9851aa10b559304f493fbeb...27d5d2f37c260b9d35e4fde02485f22c38393a78`. **ROUND 1.**

## Verdict: CLEAN WITH FIXES

The one confirmed finding is LOW: a gap in the new test case.
The shipped reader is correct, and the fix changes the test case or the spec's text, not the reader.

The caller stated the owner's limits: no hook budget raised, nothing any guard refuses changed, the stale and absent rules unchanged, the kept answer never outliving its process, and a truly stale mirror still reading stale. No confirmed finding reports a breach of any of them.

The finding was established by reading. No mutant was run.

## Review shape

Intensity full, raw 1, confirmed 1, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| correctness | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| seams | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| verification | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |

Adjudicated tally by item: 1 item, 0 BLOCKER, 0 HIGH, 0 MEDIUM, 1 LOW.
Adjudicated tally by raw confirmed finding: 1 finding, 0 blocker, 0 high, 0 medium, 1 low (id 1).
The finding keeps its binding grade.
No refuted finding was shown, so no twin is flagged.

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 1/1 returned, 0 DIED.
- Demotions and discards: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 1 judged sound, 0 judged UNSOUND, 0 judged INSTANCE-ONLY, 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 1 RE-GRADED by the skeptic (id 1, medium to low).
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none were supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: no spec was supplied to the harness. The lenses had the caller's `context` statement and the range's commit messages.
- Checklist: 32 items acquired by the harness from `--for-diff c98353bda398a0fed9851aa10b559304f493fbeb..27d5d2f37c260b9d35e4fde02485f22c38393a78`, each assigned to exactly one of 5 lenses: security 7, correctness 7, seams 6, verification 6, intent 6.
- By design: none supplied — no caller byDesign and a block of 0.
- Refuted findings shown: 0. Same-address pairs shown: 0.
- Dispositions: unclassed is refuse; 32 class slugs were handed, and 258 leg names were read from `tools/gate-legs.json`.

No lens or skeptic batch died and no finding is outstanding, so this run is complete.

## Items

### L1 (LOW, finding 1): no check fails if two worktrees of one repository share a kept revision

**Where:** `tools/policy/check_policy.py@82ffd9ba:3397`, the comment that opens the `mirror-landed-once` case. The rule it leaves unchecked is stated at `tools/policy/policy-mirror.js@bc7d07e7:171`, above the `LANDED` map.

**What is wrong:** The reader keeps each landed revision under the checkout's top directory. The comment above `LANDED` says the key is the top and not the git common directory, because two worktrees of one repository may answer differently. The case's comment says "one per top", but the case reads only two tops: the scratch repository and a separate `git clone`. Those two have different common directories. A map keyed by the common directory would therefore pass every line of the case.

The rule matters because `tools/policy/policy-shim.sh@46304007:45` reads `branch.<current>.remote` when `GOV_REMOTE` is unset. Two worktrees on different branches can therefore resolve different remotes.

The gap is also undeclared. The spec's "What the case does not check" (`memory/builds/aSharedAnswer/spec/2026-12-23-spec-TOOL-aSharedAnswer-1.md@db03f14d:136`) names only a landing during the process and the two spellings on a POSIX host.

**Consequence:** Nothing is wrong today. If a later edit rekeys the map by common directory, the case stays green. A process that reads two worktrees whose branches track different remotes would then answer the second from the first one's landed revision. That gives a wrong policy value or mirror verdict with no refusal.

**Why LOW:** The shipped key is correct and no current path gives a wrong answer. Harm needs a later edit that contradicts the comment above the map. The spec's AC3 claims only that two repositories get their own answers, so no criterion is falsely certified.

**Fix (judged SOUND by the skeptic):** Add a third top to the case: a linked worktree of the scratch repository on a second branch.

1. Add a second remote that holds a different landed revision. Set `branch.<second>.remote` to it and `branch.main.remote` to the first, with `GOV_REMOTE` unset.
2. In the same node process, call `readLandedRevision` over the worktree. Assert that it starts the shim once for that top and returns the second remote's sha.
3. Key the map by the common directory once, and see that line read WRONG.

A cheaper version adds a plain linked worktree and asserts only that its own `landed` start count is 1. Under a common-directory key that count is 0, so the line still reads WRONG.

If neither is wanted, declare the gap in the spec's "What the case does not check" and change the case comment to "one per repository".

**Left-shift gate suggestion:** The worktree line belongs in the `mirror-landed-once` case, so the `policy fixtures` leg holds it from then on. The class, `comment-claims-a-check-the-case-does-not-run`, has no machine gate, so its checklist entry is the home for this instance. The question for a reviewer is: when a comment states what a cache is keyed by, does the case hold two entries that only that key separates?

review-shape kind=diff-review round=1 intensity=full at=synth raw=1 confirmed=1 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=0 low=1 agents=7 out-tokens=18686 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | verification | tools/policy/check_policy.py@82ffd9ba:3397 | medium | low | confirmed | The gap is real and this diff introduced it. At 27d5d2f37c the mirror-landed-once branch reads only two tops: the scratch repository, and `clone/c`, made by `git clone` of the bare remote. Those have different git common dirs. The branch creates no worktree. The only `worktree add` in check_policy.py is in mirror-linked-worktree (line 3362), which starts a separate node process per read and so never shares a LANDED map. By reading, a map keyed by the common dir would still give the repository 1 start, the clone 2 starts after the planted refusal, and each its own L, so every line would stay right. No mutant was run. The comment above LANDED states the key is the top and not the common dir, because two worktrees may answer differently. policy-shim.sh supports that: resolve_remote_sh reads `branch.<current>.remote` when GOV_REMOTE is unset. The spec's 'What the case does not check' lists only a mid-process landing and the POSIX spellings, so the gap is undeclared. Graded low: the shipped key is correct, no current path gives a wrong answer, and harm needs a later rekey that contradicts the comment above the map. The case comment's 'one per top' describes the reader accurately, and AC3 claims only keying 'by the repository', so no stated criterion is falsely certified. The fix is sound: a linked worktree has its own top and shares the common dir, so its own `landed` start count would be 0 under a common-dir key and 1 as built. The version with a second remote also shows the differing answers, and the self-test already clears GOV_REMOTE (line 8080). Either version covers the one untested part of the key rule. | sound | comment-claims-a-check-the-case-does-not-run | class:comment-claims-a-check-the-case-does-not-run |
