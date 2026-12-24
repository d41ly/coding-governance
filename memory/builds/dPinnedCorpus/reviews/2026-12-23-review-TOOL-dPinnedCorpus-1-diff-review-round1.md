**Serves:** diff-review TOOL-dPinnedCorpus-1 TOOL-dPinnedCorpus-2 TOOL-dPinnedCorpus-3
**Caused-by:** TOOL-dPinnedCorpus-1

# dPinnedCorpus: Tier-2 diff review of the cumulative diff landing on main, round 1

Tier-2 · 2026-12-23 · adversarial fan: 5 finder lenses (`gov-reviewer`), 2 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). The range holds the build's three units: TOOL-dPinnedCorpus-1 (the batched `--rev` read in `extract.py`), TOOL-dPinnedCorpus-2 (the floor arms' corpus pinned at `CORPUS_REV`) and TOOL-dPinnedCorpus-3 (the selftest's order list and its `SELFTEST_ARMS` pin). The range also holds the build's records commits. Every line ref below is pinned to its blob at the reviewed sha `c8a811b9`.

**Reviewed range:** `e0f261ed0881e844cc78e86d48ed93c4bbf94519...c8a811b9cf360374d0aee9d03c4576d613df5881`. **ROUND 1.**

## Verdict: CLEAN WITH FIXES

No confirmed finding is a blocker or a high. One item is MEDIUM and one is LOW, with one confirmed finding per item. The MEDIUM item is a record defect: TOOL-dPinnedCorpus-3 claims to close an ask whose filed red came before the cause the unit fixes. The LOW item is a stale count in a docstring. Neither item changes shipped behaviour.

No `specs` and no `context` were supplied, so the lenses had only the range's commit messages for intent. The intent lens read the spec files in the diff as diff content, not as supplied intent.

No reviewer ran a gate. Every statement about a leg's colour is judged from source.

## Review shape

Intensity full, raw 2, confirmed 2, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| correctness | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| verification | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| intent | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 2 items, 0 BLOCKER, 0 HIGH, 1 MEDIUM, 1 LOW.
Adjudicated tally by raw confirmed finding: 2 findings, 0 blocker, 0 high, 1 medium (id 2), 1 low (id 1).
No item merges findings, so the two tallies agree.
Every finding keeps its binding grade.
No refuted finding was shown, so no twin is flagged.

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 2/2 returned, 0 DIED.
- Demotions and discards: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 2 judged sound, 0 judged UNSOUND, 0 judged INSTANCE-ONLY, 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 0 RE-GRADED by the skeptic.
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none were supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: neither `specs` nor `context` was supplied, so the lenses had only the range's commit messages.
- Checklist: 46 items acquired by the harness from `--for-diff e0f261ed0881e844cc78e86d48ed93c4bbf94519..HEAD`, each assigned to exactly one of 5 lenses: security 10, correctness 9, seams 9, verification 9, intent 9.
- By design: none supplied — no caller byDesign and a block of 0.
- Refuted findings shown: 0. Same-address pairs shown: 0.
- Dispositions: unclassed is refuse; 46 class slugs were handed, and 258 leg names were read from `tools/gate-legs.json`.

No lens or skeptic batch died and no finding is outstanding, so this run is complete.

## Items

### M1 (MEDIUM, finding 2): TOOL-dPinnedCorpus-3 claims to close an ask whose filed red predates the cause it fixes

**Where:** `memory/builds/dPinnedCorpus/spec/2026-12-23-spec-TOOL-dPinnedCorpus-3.md@6bde0622:3`, the header's `closes TOOL-dCalibratedLens-50`. The same claim is in `memory/builds/dPinnedCorpus/README.md@e6de306f:14`. The ask's new SCOPE row (`selftest.py@e0f261ed`) and its TOOL.md move to INPROGRESS under TOOL-dPinnedCorpus-3 carry it as well.

**What is wrong:** TOOL-dCalibratedLens-50 was filed on a red at `84acebdc` (2026-11-02, run 41446344406). At that commit `tools/memory-recall/selftest.py` has `SELFTEST_ARMS = 86` at :133, 86 `@check` decorators and 86 entries in `main()`'s order list. So the `80 arms declared, 83 ran` assert that this unit fixes could not have caused that red. The order-list gap was opened on 2026-11-23 by TOOL-dTotalRecall-21 and -43. The unit fixes that later red, and the records credit it with the earlier one.

TOOL-dEasedEffort-3 (red at `529b98a4`, 2026-11-02) and TOOL-dGroundRules-100 (red at `ce13efbe`, 2026-10-23) have the same shape. The build's baseline probe shows 26/26 arms green at `3d6c1702` (2026-11-24), and h drops to 9 only at `fe19ac9e` (2026-12-21). So the h-drift this build pins against is not what reddened those two asks when they were filed.

The skeptic found two parts of the claim overstated. First, the original `@84acebdc` sighting is not replaced: the ask's own line still carries it, and the SCOPE row sits beside it. Second, spec 3 §4 says the accept line is observed only after landing, so the ask is INPROGRESS, not closed.

**Consequence:** The records misattribute the cause. Whatever reddened the suite at `84acebdc` is never named, investigated or shown fixed, and the README's line 14 will mislead whoever reads the closed ask. The effect is contained. Closing the ask still depends on the held suite being observed green at the tip, and that run would show the `84acebdc` cause if it still stood.

**Fix (judged SOUND by the skeptic):** In spec 3 §1 and the README, say that the `84acebdc` red predates the order-list cause, citing `git show 84acebdc:tools/memory-recall/selftest.py` (86 order entries, 86 defs, `SELFTEST_ARMS=86`). Keep TOOL-dCalibratedLens-50 open until the held suite is observed green at the tip, as its accept line requires. Do the same for TOOL-dEasedEffort-3 and TOOL-dGroundRules-100. Either name the cause of their filed reds, or record that it was cleared before 2026-11-24 and that the h-drift fixed here is a separate later red. As an alternative, keep the original `@84acebdc`, `@529b98a4` and `@ce13efbe` sightings next to the new SCOPE rows, with the attribution stated.

**Left-shift gate suggestion:** Add a bug-class checklist entry for the intent lens. When a spec says `closes <ask>`, reproduce the unit's named cause at the ask's filed sighting sha, not only at the build's base. If the cause is absent there, the spec must name the earlier red separately. A records check could do the mechanical half: refuse a `closes` header whose ask carries a sighting sha older than every SCOPE row the unit adds, unless the spec cites that sha.

### L1 (LOW, finding 1): the `build_base_dir` docstring still says "a dozen arms"; the file registers 26

**Where:** `tools/memory-recall/test_recall_floor.py@bbf5ef8a:255`, in the `build_base_dir` docstring: "There are a dozen arms;".

**What is wrong:** The file registers 26 arms (`grep -c '^@check('` returns 26). The comment block above `CORPUS_REV`, added by this diff at about line 208, says "all 26 arms are green". The "dozen" phrase is older than this diff: the base `e0f261ed` had it too, with 26 arms. But this diff rewrote the docstring sentence and carried the wrong count into the new text, about 50 lines below a contradicting "26" (DERIVED: line 208 to line 255). The inconsistency is new to this diff, so the exclusion for pre-existing defects does not apply.

**Consequence:** This is a comment only, with no effect on behaviour. One file now gives two counts that disagree. The docstring understates by more than half how many arms share the one base extraction, which weakens the cost argument it makes.

**Fix (judged SOUND by the skeptic):** Reword it to "There are 26 arms", or drop the count: "every arm filters a copy; extracting per arm would put the whole leg's cost into a step none of them is testing". Probe: `grep -c '^@check(' tools/memory-recall/test_recall_floor.py` prints 26, and `grep -n 'a dozen arms'` prints line 255.

**Left-shift gate suggestion:** Dropping the count is the class-level cure, because a prose count of arms goes stale whenever an arm is added. A checklist entry under `two-answers-to-one-question` could ask, when a diff touches an arm file, that every prose count of its arms match the registered `@check` count. Another option is an arm in the `recall floor arms` leg's suite that greps the file's prose arm counts against its registry.

review-shape kind=diff-review round=1 intensity=full at=synth raw=2 confirmed=2 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=1 low=1 agents=8 out-tokens=69252 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | correctness | tools/memory-recall/test_recall_floor.py@bbf5ef8a:255 | low | low | confirmed | At c8a811b9, tools/memory-recall/test_recall_floor.py@bbf5ef8a:255 reads 'There are a dozen arms;'. `grep -c '^@check('` on that blob returns 26, and the new CORPUS_REV comment the diff added at line 208 says 'all 26 arms are green'. The base e0f261ed also had 26 arms and the phrase 'there are a dozen arms', so the stale count is older than this diff. But the diff did not leave that line alone. It rewrote the docstring sentence, carried the wrong count into the new text, and put a contradicting '26' about 50 lines above it (DERIVED: line 208 to line 255). That makes the inconsistency in this file new to this diff, so the pre-existing exclusion does not apply. It is a comment only, with no effect on behaviour, so it is low. | sound | - | class:two-answers-to-one-question |
| 2 | intent | memory/builds/dPinnedCorpus/spec/2026-12-23-spec-TOOL-dPinnedCorpus-3.md:3 | medium | medium | confirmed | I checked this against the code at 84acebdce5 (2026-11-02). `git show 84acebdc:tools/memory-recall/selftest.py` has SELFTEST_ARMS = 86 at :133. It has 86 `@check` decorators, and an AST count gives 86 entries in main()'s order list. So the `80 declared, 83 ran` assert that spec 3 §1/§4 fixes could not have caused the red TOOL-dCalibratedLens-50 was filed on. That ask's line at base dCalibratedLens/BACKLOG.md:7 names 84acebdc and run 41446344406. Even so, spec 3's header says 'closes TOOL-dCalibratedLens-50'. The added README line 14 and the new SCOPE row (selftest.py@e0f261ed) tie the ask to the order-list gap, and TOOL.md moves the ask to INPROGRESS under TOOL-dPinnedCorpus-3. The baseline probe backs the same point for TOOL-dEasedEffort-3 and TOOL-dGroundRules-100: 26/26 at 3d6c1702 (2026-11-24) and h=9 only at fe19ac9e (2026-12-21). Their filed reds at 529b98a4 and ce13efbe came before the h-drift this build fixes. Two parts of the claim are overstated. First, the original @84acebdc sighting is not replaced: the ask's own line still carries it, and the SCOPE row is added beside it. Second, spec 3 §4 does say the accept line is observed only after landing, so the ask is INPROGRESS, not closed. The consequence is contained. The records misattribute the cause, but closing the ask still depends on the held suite being observed green, which would show if the 84acebdc cause were still there. Medium. | sound | amendment-leaves-its-other-half-standing | class:amendment-leaves-its-other-half-standing |
