**Serves:** diff-review TOOL-aDeferredReader-1 TOOL-aDeferredReader-2 TOOL-aDeferredReader-3
**Caused-by:** TOOL-aDeferredReader-1

# aDeferredReader — Tier-2 diff review, round 6

*2026-11-30. This review reads the cumulative diff landing on main for build aDeferredReader, units TOOL-aDeferredReader-1, -2 and -3. It is the closing review after the round-5 fix pass, TOOL-aDeferredReader-1 rev-9, in which the kit-root threading also swaps policy's `resolve_kit_dir`. Five finder lenses ran, then skeptic batches told to refute each finding, then this synthesis. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer. Intent: 3 spec documents were supplied as `specs`, beside the range's commit messages. The checklist had 34 items, each assigned to exactly one lens: security 7, correctness 7, seams 7, verification 7, intent 6. By design: none supplied, with no caller byDesign and no checklist block. Lens notes: none supplied, so every lens ran on the kit's generic brief.*

**Range reviewed: `78dbe002f4ca1547f88d099614e5660d4da335e5...8ba96eda0059a7a8d4e6c520eb13676ce3ba536c`**

**Round: 6.**

## Verdict: CLEAN WITH FIXES

There are 2 items, both low, and no blockers, highs or mediums. Both items are about records and provenance, and neither changes behaviour. Neither one blocks the landing. Both should be fixed in the next records commit.

## Review shape

Intensity full, raw 2, confirmed 2, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00. The adjudicated tally is the same counted by item and by raw confirmed finding: 2 items (0 blocker, 0 high, 0 medium, 2 low), and 2 raw confirmed findings (0 blocker, 0 high, 0 medium, 2 low).

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| correctness | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| seams | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| verification | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| intent | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |

## Run integrity

- Lenses: 5/5 returned, 0 died.
- Skeptic batches: 2/2 returned, 0 died.
- Demotions and discards: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 2 judged sound, 0 judged UNSOUND, 0 judged INSTANCE-ONLY, 0 with none proposed, 0 NOT JUDGED.
- Severity on confirmed findings: 0 ungraded by the skeptic, 1 re-graded by the skeptic (id 1, medium to low).
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Refuted findings shown: 0. Same-address pairs shown: 0. No twins were flagged.
- Dispositions: unclassed refuse. 34 class slugs were handed in, and 231 leg names were read from tools/gate-legs.json.

All of these counts are zero where they need to be, so the run is complete. Four lenses returned zero findings. Because every lens returned, that zero is evidence of absence within each lens's brief.

## Items

### 1. LOW — rev-9 spec says the full bar runs before the unit closes, but the unit closed with no bar run (id 1)

- **Where:** `memory/builds/aDeferredReader/build/2026-11-30-build-TOOL-aDeferredReader-1-4-acceptance-ledger.md@116a1d5e:9`, against `memory/builds/aDeferredReader/spec/2026-11-28-spec-TOOL-aDeferredReader-1.md@66c2947d:864`.
- **What is wrong:** Rev-9 adds a new sentence to spec §7: "The full bar, `bash tools/run-gates/run-gates.sh`, runs before the unit closes, as the brief asks." The sentence first appears at 4c30c00c1, and no earlier spec revision has it. The rev-9 acceptance ledger records "No merge bar ran." Commit 8ba96eda0 still sets TOOL-aDeferredReader-1 and the build to CLOSED (README.md:51,57).
- **Consequence:** The spec sets a condition for closing the unit, and the records show that condition was not met. BUILD-METHOD.md:202-204 runs the bar once, after the last unit is terminal, so closing a unit without the bar is what the method prescribes. The ledger says plainly that no bar ran, so no false green is certified, and the bar still runs at the lander. What is wrong is a spec sentence that contradicts both the method and the unit's own close.
- **Grade:** low. The finder graded it medium. The skeptic re-graded it low because it has no effect on behaviour, and that grade is binding.
- **Fix (judged SOUND by the skeptic):** Choose one of these:
  - Run `bash tools/run-gates/run-gates.sh` at fd2f33431 or later. Then record its exit code and tip sha in the rev-9 acceptance ledger, so the unit can stay CLOSED.
  - If the bar is meant to be left to the lander, delete the sentence from §7, which is the version that matches BUILD-METHOD.md.
- **Left-shift gate:** Extend `memory hygiene` with this check: when a unit's spec claims a bar run before close, fail a CLOSED unit whose acceptance ledger records no bar exit code and tip sha. This is an instance of the class `observed-by-claim-no-arm-discharges`.

### 2. LOW — F2's departure from the owner's brief is recorded as agent-delegated, but the commit message says the owner ratified it (id 2)

- **Where:** `memory/builds/aDeferredReader/spec/2026-11-28-spec-TOOL-aDeferredReader-1.md@66c2947d:895`.
- **What is wrong:** F2 departs from the owner's brief. The brief asked for a loader local to `check_policy` and an unchanged sub-case, and rev-9 builds neither. F2 records this as "RESOLVED (agent, 2026-11-30, delegated): (a), under handoff.py owner-question --kind fork, which answered resolve". The message of commit 4c30c00c1 says instead "The owner ratified the pick: \"(a) Swap both (Recommended)\"". A grep of memory/ and .claude/ finds no record that holds that owner answer. The only "ratif" hits are the spec headers' ratification of 2026-11-28.
- **Consequence:** The record and the commit message disagree on who approved departing from the brief's Items 1 bullet and its Reuse line. A later reader of the spec sees a departure from an owner brief, delegated to the agent, with no owner sign-off on record. The effect is on provenance only.
- **Grade:** low, the binding grade. The finder and the skeptic agree on it.
- **Fix (judged SOUND by the skeptic):** Choose whichever matches what happened:
  - If the owner did answer, record the answer in F2 or in the revision record, for example `RESOLVED (owner, 2026-11-30): (a), "(a) Swap both (Recommended)"`.
  - If the agent resolved F2 by delegation, correct the commit message's claim in the next records commit.
- **Left-shift gate:** New class `owner-answer-claimed-in-a-commit-no-record-holds`. Add a check to `routed commits name a specced unit`: when a commit message says "owner ratified" or quotes an owner answer, the quoted answer must appear in a record touched by that commit. Failing that, the record's resolution must name the owner.

review-shape kind=diff-review round=6 intensity=full at=synth raw=2 confirmed=2 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=0 low=2 agents=8 out-tokens=46327 trigger=- shape=- efforts=- role-sha=-
review-round round=6 limit=- prior=0,1,0,1,0 count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | intent | memory/builds/aDeferredReader/build/2026-11-30-build-TOOL-aDeferredReader-1-4-acceptance-ledger.md:9 | medium | low | confirmed | The finding is in scope. The sentence at spec line 864 ('The full bar ... runs before the unit closes, as the brief asks') is new in rev-9. It first appears at 4c30c00c1, and none of the earlier spec revisions (6a332bcdd, 069b8bac2, 09b8d6758, b416d313b) has it. The rev-9 ledger (build/...-1-4-acceptance-ledger.md:9) says 'No merge bar ran', and 8ba96eda0 marks the unit and the build CLOSED (README.md:51,57). So the spec states a precondition for closing that the records show was not met. This is not a duplicate of R5-1 or R5-2. The round-3 refutation of a similar finding rested on §7 naming legs only and on the method. This spec now goes further and claims a timing itself. The consequence is small. BUILD-METHOD.md:202-204 says the bar runs ONCE, after the last unit is terminal (at the push boundary or under a mandate), so closing a unit without the bar is the method. The ledger says plainly that no bar ran, so no false green is certified, and the bar still runs at the lander. What is wrong is a spec sentence that contradicts the method and the unit's own close. It has no effect on behaviour, so the grade is low. | sound | observed-by-claim-no-arm-discharges | class:observed-by-claim-no-arm-discharges |
| 2 | intent | memory/builds/aDeferredReader/spec/2026-11-28-spec-TOOL-aDeferredReader-1.md:895 | low | low | confirmed | The finding holds. At spec line 895, F2 reads 'RESOLVED (agent, 2026-11-30, delegated): (a), under handoff.py owner-question --kind fork, which answered resolve'. The message of commit 4c30c00c1 says instead 'The owner ratified the pick: "(a) Swap both (Recommended)"'. I grepped memory/ and .claude/ for 'swap both' and found no match. The only 'ratif' hits in the build directory are the spec headers' 2026-11-28 ratification. No record holds the claimed owner answer, so the record and the commit message disagree on who approved the departure. That departure is real: F2(a) states that 'the brief's first bullet and its reuse line, the sub-case unchanged, do not hold'. This diff introduced both F2 and the commit. The effect is only on provenance and records, not on behaviour, so the grade is low. | sound | - | new:owner-answer-claimed-in-a-commit-no-record-holds |
