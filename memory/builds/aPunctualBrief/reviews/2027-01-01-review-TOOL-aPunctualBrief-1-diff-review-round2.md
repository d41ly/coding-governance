**Serves:** diff-review TOOL-aPunctualBrief-1 TOOL-aPunctualBrief-2 TOOL-aPunctualBrief-3
**Caused-by:** TOOL-aPunctualBrief-1

# aPunctualBrief — Tier-2 diff review, round 2

*2027-01-01. The subject is the fix pass of round 1. The build makes a unit's `brief` row in the run record `RUN.md` land before the commit that builds the unit. The fix pass repaired round 1's eleven items in the row reader, the commit check, the brief-recorded leg, the work-order check, `close_pass.py`, the build harness hand-out, `improve.py` and the docs. The question is whether each repair holds and broke nothing beside it.*

**Range reviewed: `4236b71d7efa3ba2cfe9393ece97d880953f7d40...5a3255788796929515d74d29b3f863deed50fba4`**

**Round: 2.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER or HIGH.
M1 is the one defect in shipped behaviour: round 1's repair of the misread rule now takes a sibling unit's pass commit for this unit's build, and the leg reds a unit that was recorded correctly.
It is a false red only. No confirmed finding lets a row that was never written, or was stamped after the build commit, pass.
M2, M3 and L2 are missing regression checks over code that is right today.
L1 is two shipped descriptions that still give the old order.
Four of the five fixes were judged sound, and the one judged instance-only carries the skeptic's class-level fix below.
This was a light review. The security and intent lenses were not run, so it is not a full review.

## Review shape

Intensity light, raw 5, confirmed 5, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| correctness | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |

**Adjudicated tally.** By item: 0 BLOCKER, 0 HIGH, 3 MEDIUM, 2 LOW, 5 items. By raw confirmed finding: 0 blocker, 0 high, 3 medium, 2 low, 5 findings. Every finding keeps its binding grade.

| item | severity | findings | subject |
|---|---|---|---|
| M1 | MEDIUM | 1 | the misread rule takes a sibling's pass commit for this unit's build |
| M2 | MEDIUM | 3 | no fixture tests the path condition of the new stop |
| M3 | MEDIUM | 4 | nothing ties `RELAYED` to the programs whose lines it must match |
| L1 | LOW | 2 | two shipped descriptions of the `facts` cut keep the old order |
| L2 | LOW | 5 | no arm runs the attended branch of `cutFacts` |

**Run integrity.**

- Lenses: 3/3 returned, 0 died.
- Skeptic batches: 5/5 returned, 0 died.
- Verdicts: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 4 judged sound, 0 judged unsound, 1 judged instance-only, 0 with none proposed, 0 not judged.
- Severity on confirmed findings: 0 ungraded by the skeptic, 0 re-graded by the skeptic.
- Unverified findings: 0 answered uncertain by a skeptic, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer.
- Intensity: light. The security and intent lenses were not run, so their classes were swept only through the checklist shares.
- Intent: 3 spec documents supplied as `specs`.
- Checklist: 92 items, acquired by the harness from `--for-diff 4236b71d7efa3ba2cfe9393ece97d880953f7d40..5a3255788796929515d74d29b3f863deed50fba4`, each assigned to exactly one of 3 lenses: correctness 31, seams 31, verification 30.
- By design: the caller's byDesign, and 1 invariant from the checklist's by-design block.
- Refuted findings shown: 0. Same-address pairs shown: 0, so no twin is flagged.
- Dispositions: unclassed refuse, 92 class slugs handed, 262 leg names read from `tools/gate-legs.json`.

## MEDIUM

### M1 — the misread rule takes a sibling's pass commit for this unit's build

**Findings:** 1 (medium).

**Where:** `tools/unattended/brief_row.py@be7170a5:288`, in `scan_pass_commit`, called by `read_settlements`.

**What is wrong.** Round 1 added a stop: the walk from a records pick to the unit's pass commit ends at an untrailered build of the unit.
The stop tests only that the unit is absent from the commit's `Pass:` value. It never asks whether that value names another unit.
So a sibling unit's pass commit that writes product code and only mentions this unit in its subject ends the walk.
The kit's one attribution rule, `derive_attribution` with view `replace`, ignores the subject of any trailered commit, and the leg's own pick of a build commit uses it.
The two readers therefore disagree about the same commit.
The skeptic ran the function in memory over a records pick, a commit trailered `Pass: TOOL-x-2` whose subject mentions `TOOL-x-1`, then the unit's own commit trailered `Pass: TOOL-x-1`. It returned None; the version before this diff would have returned the unit's own commit.
Spec 3 and the round 1 fix brief word the condition as "not in its `Pass:` value", but both call the case an untrailered build, which a sibling's pass commit is not.

**Consequence.** The unit answers `stands`, and the brief-recorded leg reds it although its row is usable at its own pass commit.
History cannot be edited, so an adopter needs an exception row, which the misread rule exists to avoid.
The effect is a false red on a narrow path, never a false pass.

**Fix (judged sound).** Read the subject only where the commit's `Pass:` tokens are empty or hold `none`.
For example: `named = derive_tokens(" ".join(commit["trailers"]["Pass"]))`, then `elif (not named or "none" in named) and unit in derive_tokens(commit["subject"]) and ...`.
The stop still fires on an untrailered build and on a `Pass: none` build, so round 1's repair holds.

**Left shift.** Add a `check_history` case to the module's `--fixture`: a records pick, a sibling's trailered commit that names the unit in its subject and writes product, then the unit's good pass commit.
It must answer `misread`, and it is red against the current code.
Disposition: class `two-guards-one-question-two-answers`.

### M2 — no fixture tests the path condition of the new stop

**Findings:** 3 (medium).

**Where:** `tools/unattended/brief_row.py@be7170a5:288`, the same `elif` as M1. This is a separate defect: M1 is a wrong condition, and this is a right condition that nothing tests.

**What is wrong.** The stop ends the walk only where the untrailered commit wrote a path outside the memory root.
The one fixture step that reaches it, `{FX_UNIT} builds it` in `check_settlements`, writes `product.txt`, so it shows when the stop must fire and never when it must not.
The leg suite's `misread` fixture has no commit between the pick and the pass commit, so it misses this too.
The skeptic ran three versions in memory, with a middle commit that names the unit:

| middle commit writes | as shipped | path condition deleted | `root` replaced by `folder` |
|---|---|---|---|
| the build folder only | the pass commit | None | the pass commit |
| `records/guides/x.md` | the pass commit | None | None |
| `product.txt` | None | None | None |

The existing case is the last row, which cannot tell the three apart.

**Consequence.** The shipped behaviour is correct.
An untrailered records or spec commit that names the unit is ordinary history, so if the condition is later dropped or narrowed, units that owe nothing red in an adopter's leg while `--fixture` stays green.

**Fix (judged sound).** Add one `check_history` case that expects `misread`: the records pick, an untrailered commit whose subject names `FX_UNIT` and which writes `records/guides/x.md`, then the trailered pass commit with a usable row.
The path needs a new `write_state` key.
The middle step must keep `product.txt` at the pick's text and the brief absent.

**Left shift.** The case is the gate. Observe it red twice: once with the path condition removed, and once with `root` replaced by `folder`.
Disposition: class `filter-term-no-fixture-reaches`.

### M3 — nothing ties `RELAYED` to the programs whose lines it must match

**Findings:** 4 (medium).

**Where:** `tools/roles/close_pass.py@df2f00fa:73`, the `RELAYED` prefixes; the arm is `tools/roles/render_agents.py@4bad255c:2483`.

**What is wrong.** Round 1's M4 was repaired by relaying each hook line that opens with one of two prefixes, `unattended: --check-commit ` and `commit-msg: `.
The new arm 31 case plants a fake commit-msg hook that echoes two strings typed in the test, so it proves the filter against its own copy of the prefixes.
The same arm already searches gov's real pre-commit hook for the literals `close_pass.py` reads from it. That guard was not extended to `.githooks/commit-msg` or `tools/unattended/unattended.sh`.

**Consequence.** The prefixes match today, so nothing is lost now.
If either program rewords how those lines open, `RELAYED` matches nothing, and a builder again gets a clean `committed <sha>` for a commit whose brief row was never checked.
The finder said every suite would stay green. That is partly overstated: `tools/unattended/unattended.test.sh` pins the `unattended: --check-commit` opening, so a rewording there reds that suite, though mending that test would not point at `RELAYED`.
The skeptic found no check that ties the `commit-msg: ` opening to `RELAYED`.

**Fix (judged sound).** Extend the literal guard of `check_close_pass_arm`.
Where gov's hooks stand above the kit, require an uncommented line in `.githooks/commit-msg` that prints text opening `commit-msg: `.
Where the unattended kit resolves, require an uncommented `echo "unattended: --check-commit could not check` in `unattended.sh`.
Print a SKIP line otherwise.
Build the searched text from `close_pass.RELAYED`; otherwise the red observation below cannot happen.

**Left shift.** The extended guard is the gate, in the `roles render selftest` leg. Observe it red with one `RELAYED` prefix altered.
Disposition: class `consumer-armed-against-a-stub-of-its-producer`.

## LOW

### L1 — two shipped descriptions of the `facts` cut keep the old order

**Findings:** 2 (low).

**Where:** the text that moved is `tools/workflows/unattended-build.template.js@028df147:3899`. The text left behind is `tools/workflows/README.md@1f0d8f72:927` to line 931, and the header comment at `tools/workflows/unattended-unit.js@4654b182:459` to line 460.

**What is wrong.** The fix pass made `dispatch.cutFacts` order the unit's `--brief` and a records commit before the `facts` cut, and updated the same sentence in `VERBS.template.md`.
The workflows README still says the main loop runs the cut "immediately before each unit's call, after `declare`'s `--dispatch`", with no mention of the brief row or its commit.
The comment in `unattended-unit.js` says the same.

**Consequence.** In an unattended run, a reader who follows the README meets a refusal from `handoff.py facts`, because HEAD holds no committed brief row.
The refusal names the repair and the emitted hand-out is correct, so only the documentation is wrong.

**Fix (the skeptic's class-level fix).** In `tools/workflows/README.md` lines 929 to 931 and in the `facts` comment at `tools/workflows/unattended-unit.js` lines 459 to 460, say that in unattended mode the main loop runs the cut after the unit's `--dispatch`, its `--brief` and the records commit holding that row, as `tools/unattended/VERBS.template.md@26c8e144:1772` does.
The finder proposed the README change alone, which cures the cited instance and leaves the comment stale.

**Left shift.** No gate fits prose that restates an order. The class checklist is the home: when a fix moves the order in `cutFacts`, search the shipped files for `facts` beside `--dispatch` and correct every restatement in the same commit.
Disposition: class `restated-rule-drops-its-other-arms`.

### L2 — no arm runs the attended branch of `cutFacts`

**Findings:** 5 (low).

**Where:** `tools/workflows/unattended-build.test.sh@a0fdc508:3523`, the PB3 row.

**What is wrong.** `cutFacts` now branches on mode, and only its unattended text orders `--brief` and a records commit.
PB3 reads `OC_T0`, a run in the default unattended mode.
The key exists only where `roles.builder` is passed, and no attended run in the suite passes roles.
The attended row that forbids a `--brief` instruction, at line 865, therefore runs where `cutFacts` is absent and cannot fail on it.

**Consequence.** The shipped text is correct in both modes, so only the protection is missing.
If the mode test were dropped, an attended hand-out would order `--brief` and a commit of a run-state file that attended mode does not have, the run would stop at its first unit, and the suite would stay green.

**Fix (judged sound).** Beside PB3, run `A_UNITS` with `"roles":$OC_ROLES` spliced in.
Assert that its RESULT carries `cutFacts` with `/handoff.py facts --build tBFix`, and that `cutFacts` contains neither `--brief` nor `--dispatch`.
Raise `FLOOR_ASSERTIONS` by the rows added.
The sibling fields that depend on mode, `declare`, `startGroup` and `nextAction`, already have attended rows, so no other instance remains.

**Left shift.** The new rows are the gate, in the `unattended-build self-test` leg. Observe them red with the mode test removed from `cutFacts`.
Disposition: gate `unattended-build self-test`.

review-shape kind=diff-review round=2 intensity=light coverage=skip at=synth raw=5 confirmed=5 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=3 low=2 agents=9 out-tokens=58941 trigger=- shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=1 count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | correctness | tools/unattended/brief_row.py@be7170a5:288 | medium | medium | confirmed | I read scan_pass_commit: its elif tests only that the unit is absent from `Pass:`, never whether `Pass:` names another unit. I called the function in memory with a records pick, then a commit trailered `Pass: TOOL-x-2` whose subject mentions TOOL-x-1 and which writes t.py, then the unit's own `Pass: TOOL-x-1` commit. It returned None, so read_settlements answers `stands`, and the leg keeps the violation even where the row is usable at the later commit. The base version's filter reads only the `Pass:` value and would return that later commit, so this diff introduced the defect. derive_attribution (view `replace`) drops the subject of any trailered commit, and the leg's build pick reads that attribution, so the leg never treats the sibling's commit as this unit's build. Spec 3 and the round 1 fix brief do word the condition as `not in its Pass: value`, but both call the case an untrailered build. Neither declares a sibling's pass commit to be one, so this is not by design. The effect is contained: a false red on a narrow path, never a false pass. The fix is sound: reading the subject only when the trailer tokens are empty or hold `none` skips every sibling-trailered commit. It still stops at the untrailered and `Pass: none` builds, which my probe also showed returning None. This elif is the only place in the module that reads a unit from a subject. | sound | two-guards-one-question-two-answers | class:two-guards-one-question-two-answers |
| 2 | seams | tools/workflows/unattended-build.template.js@028df147:3899 | low | low | confirmed | Observed at 5a32557887: tools/workflows/README.md@1f0d8f72:927-931 describes dispatch.cutFacts as run 'immediately before each unit's call, after `declare`'s `--dispatch`', with no brief row or records commit. At the base that matched the cutFacts text (template line 3897). This diff rewrote cutFacts (template line 3899 on) to order --brief and a records commit first, and updated the same sentence in tools/unattended/VERBS.template.md@26c8e144:1772, but tools/workflows/README.md is not in the diff stat. The README's mismatch with the field it describes therefore comes from this diff, although the facts refusal itself (tools/roles/handoff.py@1d5e5664:4797-4798, check_brief_row) already stood at the base. It is documentation only: the emitted hand-out is correct, and the refusal names the repair, so the effect is low. The fix cures the README, but the same stale order also stands in the shipped header comment at tools/workflows/unattended-unit.js@4654b182:459-460 ('cut by the main loop immediately before this call, after its `--dispatch`'), so it cures one instance and leaves another. | instance | restated-rule-drops-its-other-arms | class:restated-rule-drops-its-other-arms |
| 3 | verification | tools/unattended/brief_row.py@be7170a5:288 | medium | medium | confirmed | This diff introduced both the `elif ... return None` stop in scan_pass_commit and its one fixture case. I re-ran the probe in memory over a records pick, an untrailered commit naming the unit, and a trailered pass commit. - As shipped: the pass commit is returned when the middle commit wrote only the build folder or `records/guides/x.md`, and None when it wrote product.txt. - With the path condition deleted: None in all three. - With `root` replaced by `folder`: the pass commit for the build folder case, None for the guides case, None for product.txt. So the product.txt case gives the same answer under all three versions. Reading check_settlements, the only later step whose subject names FX_UNIT without a matching `Pass:` value is `{FX_UNIT} builds it`, and it writes product.txt. The `aside` and `inside` subjects do not name the unit, and `inside` takes the trailer branch. The leg suite's `misread` fixture makes the records commit and then the pass commit, with nothing between them. No fixture therefore tells the condition from its absence or from the narrowed form. The shipped behaviour is correct. The effect is a missing regression check whose failure would be a false red in the leg, so medium. Fix: one middle commit that writes `records/guides/x.md` returns the pass commit as shipped and None under both mutations, so a single `misread` case catches both. write_state maps its keys by position over FX_FILES and already accepts None for an absent file, so a new key fits. The middle step must keep product.txt at the pick's text and the brief absent, which the fix's 'writes only under records/' already requires. | sound | - | class:filter-term-no-fixture-reaches |
| 4 | verification | tools/roles/close_pass.py@df2f00fa:73 | medium | medium | confirmed | Confirmed by reading the code. RELAYED is new in this diff (tools/roles/close_pass.py@df2f00fa:73) and is used once, at :438, as a startswith filter. A grep for RELAYED over tools and .githooks finds only the definition, that use, a docstring in each of close_pass.py and render_agents.py, and one README line. The new arm 31 case (tools/roles/render_agents.py@4bad255c:2484-2490) plants a hook echoing two strings typed in the test, so it exercises the filter and never the real producers. The guard for this drift in the same arm (about :2539-2545) reads only .githooks/pre-commit, and only for HOOK_PREFIX+LIST_HEAD and ABOVE_ENTRY. It was not extended to .githooks/commit-msg or unattended.sh. The prefixes match today: tools/unattended/unattended.sh@4b5fc5e0:21949, 21977, 21988 and 22074, and commit-msg:159, 193, 199 and others. So the gap is latent: nothing is lost now, and a later rewording would silently drop the notes. The claim that every suite stays green is partly overstated. tools/unattended/unattended.test.sh@573687b0:11503, 11696, 11704 and 11804 pin the 'unattended: --check-commit' opening, so a rewording there reds that suite, though mending that test still would not point at RELAYED. For the 'commit-msg: ' opening, the test at tools/unattended/unattended.test.sh@573687b0:11638 matches text without the prefix, and I found no check that ties the hook's prefix to RELAYED. The proposed fix reuses the existing guard pattern, skips where gov's files are absent, and covers both RELAYED entries. Its own red observation, altering one RELAYED prefix, requires the searched text to be built from close_pass.RELAYED. | sound | - | class:consumer-armed-against-a-stub-of-its-producer |
| 5 | verification | tools/workflows/unattended-build.test.sh@a0fdc508:3523 | low | low | confirmed | tools/workflows/unattended-build.js@7f01f808:3899 branches on mode. At the base only a short --dispatch clause varied; this diff put the --brief order and the records commit into the unattended arm. Every suite read of cutFacts takes OC_T0, built from UNITS, which runs in the default unattended mode, or checks that the key is absent with no builder role. No line of the suite pairs mode attended with roles: the finder's grep prints 0, and the substituted attended runs (FA15_A, FA15_THIN, build_args_lu2, lines 1339-1397) pass none either. The attended rows at lines 850-865 therefore run with no cutFacts key and stay green if the mode test is dropped. I evaluated the shipped expression in both modes: attended carries neither --brief nor --dispatch, unattended carries both. The shipped text is correct and only regression protection is missing, hence low. The fix holds: the expression's attended output satisfies each proposed assertion and would fail them with the mode test removed. The sibling mode-dependent hand-out fields, declare, startGroup and nextAction, already have attended rows, so no other instance remains. | sound | - | gate:unattended-build self-test |
