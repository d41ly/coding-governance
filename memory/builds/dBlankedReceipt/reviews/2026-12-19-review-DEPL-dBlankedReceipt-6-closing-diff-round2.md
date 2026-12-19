**Serves:** diff-review DEPL-dBlankedReceipt-6 DEPL-dBlankedReceipt-5
**Caused-by:** DEPL-dBlankedReceipt-6

# Closing diff review, round 2: the fix of round 1's B1 (DEPL-dBlankedReceipt-6, the lookup-cutoff fixture arm builds and asserts its history)

Tier-2 review, full intensity, synthesized by gov-synthesizer from gov-reviewer finders and gov-skeptic batches.

Range: df09346b61a18d351b17445df3bfed04defd064b...dc45dcd58dd1b8bba914f957f21c2ee424c02028 · ROUND 2 · the commit under review is dc45dcd58, which rewrites `run_lookup_case` in `tools/memory-tree/check-memory-hygiene.test.sh`. The rest of the range is records, a regenerated charter line and lock, and registry rows.

## Verdict: CLEAN WITH FIXES

B1 is closed: no finding says a case can still run the engine over a history it did not build. One low finding is confirmed. The fix's new comment and one spec sentence claim the arm also proves each spec was graded, and it does not.

By item: 0 blocker, 0 high, 0 medium, 1 low (1 item). By raw confirmed finding: 0 blocker, 0 high, 0 medium, 1 low (1 finding).

Review shape: intensity full, raw 1, confirmed 1, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| correctness | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| seams | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| verification | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| intent | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |

## Run integrity

- Lenses: 5/5 returned, 0 died.
- Skeptic batches: 1/1 returned, 0 died.
- Demotions and discards: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 0 judged sound, 0 judged UNSOUND, 1 judged INSTANCE-ONLY (it cures the cited instance and leaves its class standing), 0 none proposed, 0 NOT JUDGED.
- Severity on confirmed findings: 0 UNGRADED by the skeptic, 1 RE-GRADED by the skeptic (id 1, from medium to low).
- Unverified findings: 0 answered UNCERTAIN by a skeptic, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer.
- Intent: 1 spec document supplied as `specs`, beside the range's commit messages.
- Checklist: 40 items, acquired by the harness from `--for-diff` over the range, each assigned to exactly one of 5 lenses (security 8, correctness 8, seams 8, verification 8, intent 8).
- By design: the caller's byDesign.
- Refuted findings shown: 0. Same-address pairs shown: 0.

Every lens and the skeptic batch returned, so this run is complete.

## The questions this round was asked

**Can a case still pass over a history that was not built?** No finding says so. Each case now runs under `set -e`, asserts the HEAD, MERGE_HEAD, deletion and index states it needs, and prints `setup ok` only when they hold. Each call site opens on a `hit` for that line.

**Can a case still pass over a spec that was not built?** Yes, for the four specs whose verdict is silence. That is item L1. It needs a failure confined to one of those specs, and no current path causes one.

**Does the merge case red at the base engine and pass at the current one?** The unit's acceptance ledger records both, as AC3 and AC2. Those are the builder's runs of the arm cut out of the suite. No finder or skeptic disputed them. The skeptic ran the merge case only with a broken spec helper planted. The ledger also says the full suite had not run at the pass commit, so that run is still owed by the main loop.

## Items

### L1 (LOW): the arm claims to prove each spec was graded, and nothing checks that for the specs expected to be silent

Ids: 1 (low).

Where:
- `tools/memory-tree/check-memory-hygiene.test.sh@76898077:5014`, the comment above the call sites.
- `memory/builds/dBlankedReceipt/spec/2026-12-19-spec-DEPL-dBlankedReceipt-6.md@a6ba4b1d:194`, the last bullet of section 4's "What the arm does not check".

What is wrong: The comment says each case proves "that its spec was staged and graded". The spec sentence says a `write_lookup_spec` that wrote nothing is caught by the verdict lines. Neither is true for specs 64, 66, 68 and 69, whose verdict is a `miss`.
- `write_lookup_spec` is a pipeline, `good10 | sed | sed > file`. The suite sets `set -u` and never `pipefail`, so a failure in `good10` or the first `sed` still returns 0 and leaves an empty or partial spec. The new `set -e` cannot see it.
- None of the setup assertions reads a spec.
- The engine's check 12 stops at a spec with no valid header. It prints `(missing/invalid **Status:** header in lines 1-5)` and moves on before it reaches section 10. The `miss '... (§10 Reuse audit'` line then passes on a spec whose section 10 was never graded.

Evidence: The skeptic planted `good10() { :; }` in a scratch harness holding the arm. The merge, shallow and deleting cases each still printed `setup ok` and the `staged as A` or SKIPPED line their hits need. For specs 64, 69 and 66 the engine printed only the missing-header line. Spec 68 was not run; by reading, nothing asserts that it is present or graded.

Consequence: A reader who trusts the comment or the spec will believe these four `miss` lines are guarded when they are not. The effect is contained. All the specs come from one shared helper with constant arguments, so a failure of the helper also breaks specs 65 and 67, whose `hit` lines red the suite.

Grade: id 1 keeps its binding grade, low. The weak pipeline and the `miss` lines predate this range. What this range adds is the false assurance, in a comment and a spec sentence.

Fix (the finder's proposal was judged INSTANCE-ONLY; this is the skeptic's class-level fix):
1. Before `setup ok`, read `git show ":$p"` for every spec the case names: 64 in merge, 65 in held, 67 and 68 in indel, 69 in shallow, 66 in deleting.
2. Require all three of these in each, and set `_lbad` otherwise: the `**Status:** SPECCED` header line, the `## 10. Reuse audit` heading, and the case's own probe text, `Recall terms used:`.
3. At the call sites of the silent specs (64, 66, 68 and 69), add `miss '<spec>.md (missing/invalid **Status:** header'`, so a spec the engine skipped before section 10 reds.
4. Correct the spec's section 4 sentence to match.

The finder's proposal cures the cited instance alone. It checked each staged spec only for the section 10 heading, or added `pipefail` with a staged assertion for 68 and 69. `good10` prints that heading with its own `printf`, so the heading check passes even when `good` writes nothing: with `good() { :; }` planted, the staged spec 64 still held the heading and the engine still stopped at the missing header.

Left-shift gate: Add two plants to the unit's section 6 harness, `good10() { :; }` and `good() { :; }`, and require a `setup FAIL` line from all five cases under each. The lasting guard is the spec-body assertion in step 2, which runs in the `memory-hygiene self-test` leg. Record the instance against the class `fixture-passes-by-finding-nothing`, whose gate is already held by TOOL-aPrunedIndex-25.

Twin note: none. The harness showed no refuted findings.

review-shape kind=diff-review round=2 intensity=full at=synth raw=1 confirmed=1 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=0 low=1 agents=7 out-tokens=35239 trigger=owed shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=4 count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | intent | tools/memory-tree/check-memory-hygiene.test.sh@76898077:5014 | medium | low | confirmed | Reproduced. I cut the arm out of the suite into a scratch harness and planted `good10() { :; }`. merge, shallow and deleting each still printed `setup ok`, plus the `staged as A` or SKIPPED line their hits need. The engine printed only `(missing/invalid **Status:** header in lines 1-5)` for specs 64, 69 and 66, so the §10 miss line passed on a spec that was never graded there. Not run for 68: by reading, nothing asserts its presence or grading. Scope: the weak pipeline in write_lookup_spec and the miss lines are unchanged from the base, so the vacuity itself is pre-existing. What this range introduces is the false assurance. The rewritten comment at line 5014 says each case proves its spec was 'staged and graded', and the new spec section 4 sentence says the verdict lines catch a write_lookup_spec that wrote nothing. Graded low: the new defect is a comment and a spec sentence. The helper is shared and takes constant arguments, so a helper failure also breaks specs 65 and 67, whose hits red the suite. Only a failure confined to one silent case's spec escapes, and no current path causes one. Fix: the lead proposal greps only for the section 10 heading. good10 prints that heading with its own printf, whatever `good` does. With `good() { :; }` planted, the staged spec 64 still held `## 10. Reuse audit`, so the proposed assertion would pass, while the engine again stopped at the missing Status header. It cures the empty-file instance only. | instance | - | class:fixture-passes-by-finding-nothing |
