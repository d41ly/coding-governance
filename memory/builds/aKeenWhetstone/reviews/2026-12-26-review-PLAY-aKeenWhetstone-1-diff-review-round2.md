**Serves:** diff-review PLAY-aKeenWhetstone-1 PLAY-aKeenWhetstone-2 PLAY-aKeenWhetstone-3
**Caused-by:** PLAY-aKeenWhetstone-1

# aKeenWhetstone: Tier-2 diff review of the fold of round 1, round 2

Tier-2 · 2026-12-26 · adversarial fan, full: 5 finder lenses (`gov-reviewer`), 4 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). The range holds the repair of round 1's thirteen items: the comparison the owner decides from, its checker, a new sensitivity script with its output, and two deviation records. It is a research build with no product code. Every line ref in the items is pinned to its blob at the reviewed sha `fff1de70`.

**Reviewed range:** `c1f75930a2a0e585c1019d081accae7519fc3253...fff1de70e13c2f19ef313f1940bac323f2b015bb`. **ROUND 2.**

## Verdict: CLEAN WITH FIXES

No confirmed finding is a blocker or high. The 11 confirmed findings make 8 items: 6 MEDIUM and 2 LOW.

Four of the items bear most on the owner's choice of a plan or a commit:

- **M1:** plan D's lead at the trial's real tokens, counted for each agent turn, exists only if its gate edits count. The record never shows the two readings together.
- **M2:** later code stands on plan B's improvements far more often than the record says: 40.5% of the files it reads, not 7.5%.
- **M3:** plan D may also land through a patch build, which the trial did not model. The record calls landing with the build firm for both plans.
- **M4:** eight of the ten proven commits owe a timing. The row the owner picks landings from says seven.

No finding moves a frozen verdict, a losing condition or the recommendation. The order of plans B and D stays unsettled.

Four items are round 1 repairs that are only partly done: M5 (round 1's H1), M4 (H3), and M2 and L1 (M4 of round 1).

## Review shape

Intensity full, raw 12, confirmed 11, refuted 1, merged 0, unverified 0 (0 uncertain), precision 0.92.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 4 | 3 | 1 | 0 | 0 | 0 | 0.75 |
| verification | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 8 items, 0 BLOCKER, 0 HIGH, 6 MEDIUM, 2 LOW.
Adjudicated tally by raw confirmed finding: 11 findings, 0 blocker, 0 high, 8 medium (ids 1, 2, 3, 4, 6, 8, 11, 12), 3 low (ids 7, 9, 10).
Every finding keeps its binding grade.
The one refuted finding, 5, is flagged as a twin of findings 3 and 12 under M1. The flag changes no verdict, grade or count.

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 4/4 returned, 0 DIED.
- Demotions and discards: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 6 judged sound, 1 judged UNSOUND (finding 12), 4 judged INSTANCE-ONLY (findings 1, 3, 6 and 11, each curing the cited instance and leaving its class standing), 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 1 RE-GRADED by the skeptic (finding 4, from high to medium).
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none were supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: no spec was supplied; `context` was the caller's statement.
- Checklist: 33 items acquired by the harness from `--for-diff c1f75930a2a0e585c1019d081accae7519fc3253..fff1de70e13c2f19ef313f1940bac323f2b015bb`, each assigned to exactly one of 5 lenses: security 7, correctness 7, seams 7, verification 6, intent 6.
- By design: none supplied — no caller byDesign and a block of 0.
- Refuted findings shown: 1. Same-address pairs shown: 2.
- Dispositions: unclassed is refuse; 33 class slugs were handed as this run's checklist, and 260 leg names were read from `tools/gate-legs.json`.

This synthesis ran no gate. With read-only probes over the committed files it re-derived the figures in M1, M2 and M4 and repeated the checker probes in M6 and the `not a gate edit` probe in L2. All agree with the skeptics.

The second grade of three of arm W's commits is owed at the main loop and is no finding here.

## Limits on the fold

- Section 1 may hold at most 10 non-blank lines and now holds exactly 10. M1 and M3 both change it, so rewrite its lines and add none.
- The checker reports a digit in prose with no source as `uncited`. Write a derived figure in words, or cite where it comes from.
- M1 adds two rows at the end of the section 3 table. The bullet at line 171 says "The last row takes away plan B's lead by version" and means the session yield row, so it has to name that row.
- M6 fixes the list of readings in that table. Fold it with M1, so that the list holds seven readings and not five.
- M2 and L1 change the same script function, the same section 5 bullet and the same deviation record. Fold them together.

## Items

### M1 (MEDIUM, findings 3 and 12): the two readings that decide the order are never applied together

**Where:**

- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-1-comparison.md@2f296658:170`: "These two pull in opposite directions, and neither settles the order."
- The same file at `:16` and `:19` (section 1), `:167` (section 3), `:268` (section 5) and `:297` (the plan default in section 7), which give plan D's lead at real tokens with no condition.
- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-14-sensitivity.py@f487b742:107`: the reading without gate edits, computed at the priced tokens alone.

**What is wrong:** The record sets two corrections against each other: the arms' real tokens, where plan D leads, and leaving out the gate edits, where plan B leads. They are independent, both come from the trial, and nothing in the record or the script applies both. Applied together, from the committed `15-sensitivity.json`:

| Reading, without the gate edits | B by version | D by version | B by path | D by path |
|---|---|---|---|---|
| the arm's real tokens for each agent turn | 9.32 | 4.70 | 4.28 | 3.11 |
| the arm's real tokens for each file read | 4.06 | 3.21 | 1.87 | 2.13 |

For each turn plan B leads on both figures. For each file read the order splits.

**Consequence:** An unattended pass pays real tokens and may not edit a gate, so the combined case is the closest to what the owner would get. The section 7 default gives plan D's lead at real tokens as the caveat against plan B, and does not say that for each turn this lead rests on three gate edits by arm M. The printed sentences are true and the order is still called open, which limits the harm.

**Fix (the class-level fix the skeptic gave for finding 3, joined with the skeptic's corrected fix for finding 12, whose own proposal was REJECTED):**

1. Add `no_gate_turn_tokens` and `no_gate_file_tokens` to `14-sensitivity.py`, each `derive_score(m, len(kept) / shown, ...)` at one of the two measured token totals. Name both in the docstring and commit the new `15-sensitivity.json`.
2. Add the two rows to the section 3 table. Its lead-in at line 157, "Each row after the first changes one thing and keeps the rest", then has to say that the last two rows change two things together.
3. Replace the bullet at line 170 with the combined result: plan B leads on both figures for each turn; for each file read plan B leads by version and plan D by path; the order stays unsettled.
4. In sections 1, 3, 5 and 7, wherever plan D's lead at real tokens is stated, say that for each turn it depends on counting the gate edits.
5. Correct the count of five readings in deviation 10.

The finder's proposal for finding 3 cures the cited instance alone: it leaves the section 5 sentence as it is and makes the table's lead-in false.

**Twin:** refuted finding 5 describes this same defect at the same address, with the same figures. Its skeptic judged it a useful extra row and no defect. It stays refuted and uncounted.

**Left-shift gate suggestion:** Have the sensitivity script print the joint reading of every two corrections it holds that move the order in opposite directions. No gate can judge the wording, so the class entry carries the reviewer question: two corrections disagree, so what do they say together?

**Disposition:** `new:opposed-corrections-never-applied-together`.

### M2 (MEDIUM, finding 4): review fixes land on plan B's look about five times as often as the record says

**Where:**

- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-14-sensitivity.py@f487b742:78`: the pattern is tested on the subject of each flight's last pass only. Line 75 selects that pass.
- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-1-comparison.md@2f296658:239`: 6 of 70 flights and 7.5% of the files read. Line 68 points there as saying "how often" this happens.
- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-2-deviation-9.md@055e3d8a:11`: the same low figures.

**What is wrong:** A flight is one build and one landing. When any pass follows the closing review's fix pass, the script does not count the flight, although the review's fix and more code after it both stand on plan B's look. Testing every pass of a flight for "closing review" gives:

| Test | Flights | Files read by plan B | Share |
|---|---|---|---|
| the last pass only, as printed | 6 of 70 | 48 of 642 | 7.5% |
| any pass of the flight | 14 of 70 | 260 of 642 | 40.5% |

The eight missed flights are aPrunedIndex, dFreeFlow, dWellOiledMachine, aPunctualDriver, aLeashedReaper, aProvenMerge, aLapsedWaiver and aNumberedPlace. In aPunctualDriver, for example, `d5b3944138` ("the closing review's fix pass") is followed by `2dd9b311a4`. One flight, dWellOiledMachine, holds 174 of the 260. The script's "does NOT see" list omits this limit.

**Consequence:** This figure answers round 1's M4. The owner reads that a late fix is rare for plan B, beside 92.4% for plan A. The true share is near two fifths, much closer to the limit of one half in L2. It is still under that limit, so no verdict or rank moves.

**Fix (judged SOUND by the skeptic):**

1. For each flight, test every pass subject, and count the flight when a pass that names the closing review stands anywhere in it.
2. Commit the new `15-sensitivity.json`, then update section 5 and deviation 9.
3. If the last-pass reading stays, print the any-pass figure beside it, call the last-pass one a lower bound, and add the limit to the docstring.

Caution: this fix is for the "closing review" pattern. The wide pattern tested the same way gives 18 flights and 377 files (DERIVED) read, 58.7%, because it also catches fix passes made in the middle of a build. Do not print that as late fixes of the closing review.

**Left-shift gate suggestion:** Give the script a small planted history in which one pass follows the closing review's fix, and expect that flight to be counted. Round 1 asked for a similar plant in the replay's self-test.

**Disposition:** `new:event-tested-only-at-the-last-position`.

### M3 (MEDIUM, finding 6): plan D is said always to land with its build, and its plan says otherwise

**Where:**

- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-1-comparison.md@2f296658:288`: plan D's closing pass is "the same added unit at the same moment, with the same record and stop rule".
- The same file at `:18` ("What is firm"), `:139` (plans A, B and D "add no new meeting"), and `:40` and `:43` (plan D's zeros for added collision and landings added).
- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-2-1-plans.md@55d2c761:98`: plan D lands "with the build that caused the signal, else a patch build". Line 104 repeats the patch build.

**What is wrong:** The plans record gives plan D a second landing route, a patch build. It also gives plan D its own trigger (a signal over its pin), its own seam (the pass legs) and its own switch (`improve.signals`, not `improve.close`). Only the replay places plan D's look at the landing. The comparison mentions a patch build for plan C and never for plan D. Part of the claim holds: until the chain lands, plan D compares its readings at the close, and both plans take their stop readings from the methodology.

**Consequence:** The owner is told that the firmest result of the trial is a property plan D does not always have. A patch build lands on its own, which is the exposure that made plans C and E lose on L1. Plan D's 0.0% added collision and 0 added landings cover only the route the replay modelled. Its verdict is frozen and plan B is recommended, which limits the harm.

**Fix (INSTANCE-ONLY; this is the skeptic's class-level fix):**

1. In line 18 and in the section 6 paragraph, say that plan D lands with the build as the replay modelled it, and that its plan also allows a patch build, whose collisions and landings the trial did not count.
2. In section 6, limit the shared part to the proof command and the added-unit mechanism, and name what differs: trigger, pins, policy keys and stop.
3. Qualify the same assumption in section 3's bullet on L1 and in section 2's reading notes for added collision and landings added: plan D's zeros hold only for improvements that land with the build that caused the signal, and its patch-build route was not replayed.
4. Add one line on it to section 8.

The finder's proposal, steps 1 and 2, cures the cited instance alone.

**Left-shift gate suggestion:** Have the replay print, for each plan, the landing routes that its plan names and the replay does not model. A zero in the score table can then carry that mark.

**Disposition:** `class:restated-rule-drops-its-other-arms`. The "else a patch build" arm stayed behind in the plans record.

### M4 (MEDIUM, findings 2, 7 and 11): the counts of missing timings are wrong where the owner picks commits to land

**Where:**

- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-1-comparison.md@2f296658:305`: "All ten owe their suites, and seven owe a timing".
- The same file at `:329` ("seven of the ten were not timed") and `:212` ("Timing is owed by seven of the ten").
- The same file at `:193`: the row of `85e4fe8e24`, "owed: timing at another input size, suites".

**What is wrong:** Three populations are given one number.

- Eight of the ten proven commits were never timed. Their `speed` is null in the three trial files.
- Seven of those eight owe a timing. The eighth, `3058e5a36b`, is of a class that owes none.
- Eight owe a timing in all: those seven, and `85e4fe8e24`, which was timed at one input size where its class asks for more than one.

So section 8's count is false, and section 7's leaves out one debt that section 4 lists. The other timed commit, `003f2d4825`, has two pairs that point opposite ways, 17.1 s slower and 7.3 s faster, with the reading `not-shown`. Section 7 does not say so.

**Consequence:** An owner who lands from section 7 would take `85e4fe8e24`, the only commit shown to be faster, as owing nothing but its suites. This is the misreading that round 1's H3 was raised to remove. Section 4 states the debt in full, which limits the harm.

**Fix (the skeptic's class-level fix for finding 11, which was judged INSTANCE-ONLY; it covers the fixes of findings 2 and 7, both judged SOUND):** Use one count in all three places.

1. Section 4 bullet: timing is owed by eight of the ten. Seven were never timed, and `85e4fe8e24` was timed at one input size only.
2. Section 7: all ten owe their suites and eight owe a timing. The timing of `003f2d4825` was taken and showed no gain.
3. Section 8: no held suite ran, and eight of the ten were not timed, one of which (`3058e5a36b`) is of a class that owes no timing. Of the two that were timed, `85e4fe8e24` has one input size and `003f2d4825` showed no gain.

Finding 11's own proposal cures the cited instance alone, because it leaves the wrong counts in sections 4 and 8. Finding 2's fix asked to keep the section 4 bullet; the class-level fix replaces its opening count.

Finding 7 is graded low and findings 2 and 11 medium. Finding 7 covers the section 7 row alone.

**Left-shift gate suggestion:** Have the comparison's checker count the section 4 rows (DERIVED) whose Why cell owes a timing and the proven commits whose `speed` is null, and require the counts in sections 4, 7 and 8 to be cited from those. Today they are written in words, which the checker cannot see.

**Disposition:** `class:hand-typed-count-of-an-enumerated-population`, for all three findings.

### M5 (MEDIUM, finding 1): the build sequence carries the judge's gate exemption into the shipped proof command

**Where:**

- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-1-comparison.md@2f296658:280`: the proof command row, "The trial's judge is the start of it". It names one gap to close first, the unreached branch.
- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-2-4-judge.py@ecd2c577:610`: the test for banned and gate files skips every path that is in `shown`.

**What is wrong:** The judge refuses an edit to a gate, test, fixture or waiver file only when the file is not one it was shown. It can prove a commit only through the commands of files it was shown. So any file the pass can prove is one the gate test skips. In the closing pass the shown files are the build's touched files, and the refusal could never fire on a gate that the build touched. Sections 3, 4 and 8 describe the exemption, but no step, stop rule or decision row removes it.

**Consequence:** A proof command built from this row would grade an unattended pass's edit to a merge-bar checker as `proven`, and the closing pass keeps what is proven. The methodology leaves such an edit to the owner in every case. Round 1's H1 asked that the proof command print `gate edit, owner decides` whether or not the file was picked, and that was not carried over. Nothing is built and the owner sees the plan first, which limits the harm.

**Fix (INSTANCE-ONLY; this is the skeptic's class-level fix):**

1. In the section 6 proof command row, name the second gap beside the first. A commit that edits a gate, test, fixture or waiver file reads `gate edit, owner decides` and never `proven`, even when the file is a subject.
2. Say that the gate set is the judge's pattern plus every file that a leg in `tools/gate-legs.json` runs, so that `gen_build_index.py` and `govkit.py` are covered too.
3. Name two self-test plants, both of which have to be withheld: a work-reducing commit on a shown `check_*.py` file, and one on a shown leg file whose name does not match the pattern.
4. In the closing pass row, say that such a commit is not kept without the owner's word.

The trial's judge and its verdicts stay frozen. The finder's proposal cures the cited instance alone: it drops the exemption for files that match the name pattern, and edits to `gen_build_index.py` and `govkit.py` would still read `proven`.

**Left-shift gate suggestion:** The two plants in step 3 are the regression check. They belong in the proof command's self-test from its first commit.

**Disposition:** `class:restated-rule-drops-its-other-arms`. The methodology's owner-only limit is described as a fact about the trial and is missing from the row that will be built.

### M6 (MEDIUM, finding 8): the checker does not tie the new ranking table's cells to their row and column

**Where:**

- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-2-comparison-check.py@3fada107:292`: every table except the score table goes through `check_prose`, which compares a figure only with the source printed next to it.
- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-1-comparison.md@2f296658:159`: the ranking table, which carries the repairs of round 1's H1 and H2.

**What is wrong:** The table's header, its set of rows and the plan of each column are never read. Two breaks were tried on the text in memory, and both gave no finding:

- swapping plan B's and plan D's `turn_tokens` version cells, each with its source;
- deleting the row "without the commits that edit a gate".

The checker's "does NOT see" list does not name this. The section 2 table and the commit table are both bound to their sources, so this is the only cited figure table left without a shape check.

**Consequence:** This table is the owner's evidence that the lead changes hands. A later edit could name the wrong plan as leader, or drop the reading that favours plan B, and the checker would still report 0 findings. The committed cells are correct today.

**Fix (judged SOUND by the skeptic):**

1. Treat the table as `check_scores` treats section 2: a fixed header, and a fixed list of readings mapped to `priced`, `turn_tokens`, `file_tokens`, `no_gate` and `session_yield`. If M1 is folded, its two parts join the list.
2. Require each cell's source to be `sensitivity#<part>.<plan of column>.<version|path>`.
3. Observe the swapped cell and the dropped row as red in a scratch copy, and record it.
4. If the table is not gated, name it in the docstring's "does NOT see" list.

**Left-shift gate suggestion:** The fix is the gate. As a general rule for such a checker: refuse a table with cited figures that no shape check claims, so that a new table cannot join unread.

**Disposition:** `new:figure-checked-against-its-own-label-and-not-its-place`.

### L1 (LOW, finding 9): the late-fix counts are a floor, and the owner is not told

**Where:**

- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-14-sensitivity.py@f487b742:38`: the `WIDE` pattern. The finding cites line 44, which is not where the pattern stands.
- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-1-comparison.md@2f296658:242`: 11 of 70 flights and 14.8%, with no such limit stated.

**What is wrong:** The counts read commit subjects, so they miss a review fix whose subject does not say so. One such flight is aLighterUnit's, which ends in `f4e0ab9f26`: "the repair of M3 comes back out, and the repair of H1 stays". Its body opens "The third diff review found that the repair of M3 drops every unit". With it, the wide reading is 12 of 70 flights and 98 of 642 files (DERIVED) read, not 11 and 95. Only the script's docstring states the limit. Section 5 and deviation 9 do not.

**Consequence:** The owner reads a minimum as a measurement. The difference is small, and no verdict changes, because L2's limit is half.

**Fix (judged SOUND by the skeptic):** In section 5, say that these counts read commit subjects only, so they are the least that can be true. Optionally, widen the pattern to include `repair of [HML]\d`, and update the JSON, the comparison and deviation 9 together. The sentence is what cures the class, since any subject pattern will miss some fixes.

**Left-shift gate suggestion:** Have the script print the limit as a field beside the counts, so that the record that cites them has it in view.

**Disposition:** `class:degradation-known-but-unreported`. The limit is known in the docstring and missing from what the owner reads.

### L2 (LOW, finding 10): the checker's two new joins have no recorded failure, and one matches too loosely

**Where:**

- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-deviation-10.md@e8178ed4:11`: the Evidence line covers the script's refusals only.
- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-13-acceptance-ledger.md@a4471312:15`: AC5 records "each of the six breaks", which are older than these joins.
- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-2-comparison-check.py@3fada107:204`: the mark is tested with `GATE_MARK in cells["Change"]`.

**What is wrong:** The gate-edit mark and the four named files are new joins, and no record shows either one failing. Both do fire: removing the mark, adding it to the `3058e5a36b` row, and no longer naming `tools/memory-tree/tree_lib.py` each gave one `commit` finding in memory. The mark test is a bare substring match, so a Change cell that reads "not a gate edit: reads the landed policy once" passes.

**Consequence:** The charter holds that a gate never seen red is not a gate, and the record offers no red for these two. No committed row is wrong.

**Fix (judged SOUND by the skeptic):**

1. Record the three breaks (mark removed, mark added to an unmarked row, a shown file not named) with their `commit` output, in the ledger's AC5 row or in deviation 10.
2. Test the mark with `cells["Change"].startswith(GATE_MARK + ":")`. All six marked cells already begin that way, so the record stays green.

**Left-shift gate suggestion:** Keep the breaks as a small self-test beside the checker, one for each join, so that a new join without its break is visible.

**Disposition:** `class:refusal-branch-with-no-arm`.

review-shape kind=diff-review round=2 intensity=full at=synth raw=12 confirmed=11 refuted=1 merged=0 unverified=0 blocker=0 high=0 medium=8 low=3 agents=10 out-tokens=71362 trigger=owed shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=- count=0 state=-

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-1-comparison.md:280 | medium | medium | confirmed | Read the judge: `banned` is built only from paths `not in shown`, and `commands` come only from `shown`. So a commit that touches only files the judge can prove never meets the gate refusal. The section 6 proof command row at fff1de70 says 'The trial's judge is the start of it' and names one gap to close first, the unreached branch. The fold itself discloses the exemption in sections 3, 4 and 8, and says an unattended pass may not make such a change. No row of section 6 removes the exemption, and section 7 treats gate edits only for landing the trial's own commits. Round 1's H1 asked that the proposed proof command print `gate edit, owner decides` whether or not the file was picked, and that is not carried over. The row did name the judge at the base, but the fold rewrote it to list the judge's gap and left this one out, so it is in scope as an incomplete repair of H1. The effect is contained: nothing is built, and the plan goes to the owner first. The fix cures files that match the name pattern. Section 4 says `gen_build_index.py` and `govkit.py` also run as merge bar legs and do not match that pattern, so edits to those would still read `proven`. | instance | - | class:restated-rule-drops-its-other-arms |
| 2 | correctness | memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-1-comparison.md:329 | medium | medium | confirmed | Printed `speed` for all ten proven commits. Only 003f2d4825 and 85e4fe8e24 hold a reading, and the other eight are null, including arm T's 3058e5a36b. Section 8's 'seven of the ten were not timed' is therefore false, since eight were not. Seven is the count that owe a first timing. Section 7's 'seven owe a timing' leaves out 85e4fe8e24, whose Why cell reads 'owed: timing at another input size', so eight rows list a timing as owed. The fold introduced both sentences. The section 4 bullet and table state the facts correctly, which contains the effect, but section 7 is the row the owner picks landings from. The fix corrects both wrong places and matches section 4. | sound | rate-quoted-without-its-denominator | class:hand-typed-count-of-an-enumerated-population |
| 3 | correctness | memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-1-comparison.md:170 | medium | medium | confirmed | Recomputed from the committed inputs. For each turn at real tokens and without gate edits, B is 9.32 by version and 4.28 by path, and D is 4.70 and 3.11, so B leads on both. For each file read, B is 4.06 and 1.87, and D is 3.21 and 2.13, so the order splits. The table changes one input at a time and says so, and 'neither settles the order' stays true. But sections 1, 3 and 7 give plan D's lead at real tokens with no condition. For each turn, that lead needs the gate edits that section 8 says an unattended pass may not make. The section 7 default uses that lead as its caveat against plan B, and the combined reading is nowhere in the record. The effect is contained because the order is already called open and both single readings are printed. The finding's claim that the doubt 'mostly goes away' is a little strong, since D still leads by path for each file read. The fix's figures are right, but it leaves the section 5 sentence it cites unchanged. It would also make the table's lead-in, 'Each row after the first changes one thing and keeps the rest', false. | instance | - | new:opposed-corrections-never-applied-together |
| 4 | seams | memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-14-sensitivity.py@10cd42c6:78 | high | medium | confirmed | Reproduced. measure_late_fixes reads only the subject of commits[f['last']]. I loaded the script's own replay functions and tested every pass subject of each flight for 'closing review': 14 of 70 flights holding 260 of 642 looks, 40.5%, against the printed 6 flights, 48 looks and 7.5%. The eight missed flights are the ones the finding names. aPunctualDriver is one: d5b3944138 is followed by 2dd9b311a4. In each of them the closing review's fix, and more code after it, stands on plan B's look, so the last-pass test undercounts what section 2 says section 5 answers ('how often'). The docstring's 'does NOT see' list omits this limit. The sentence 'end in a pass that names the closing review' is literally true but is offered as the answer to a wider question. Graded medium: 40.5% is still under L2's half, so no verdict or rank moves, but the owner reads a figure about five times too low. Fix: sound for the 'closing review' pattern, which is what it asks for. Caution when applying it: the wide pattern tested the same way gives 18 flights and 377 looks, 58.7%, because it also catches fix passes made in the middle of a build. That wide figure should not be read as late fixes of the closing review. | sound | - | new:event-tested-only-at-the-last-position |
| 5 | seams | memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-1-comparison.md:170 | medium | - | refuted | The arithmetic is right (B 9.32 and 4.28, D 4.70 and 3.11 for each turn; B 4.06 and 1.87, D 3.21 and 2.13 for each file), but it shows no false or unsupported sentence. The table says that each row after the first 'changes one thing and keeps the rest'. The bullets say only that the two readings pull in opposite directions and that neither settles the order. The joint result leaves that true, since the finding itself finds it split for each file read. The fix brief asked for exactly this: say both beside each other and do not call the order settled by either. The combined effect is also not wholly absent: section 5 says that without the gate edits arm M has 1 proven commit and arm W 3, 'and arm W then paid less for each', which is real tokens and no gate edits together. Section 1 also puts the gate-edit caveat directly after plan D's lead. The recommendation is already plan B. This is a useful extra row, not a defect. | sound | - | - |
| 6 | seams | memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-1-comparison.md:288 | medium | medium | confirmed | The plans record gives plan D the landing route 'with the build that caused the signal, else a patch build', repeats the patch build in its P19 row, triggers on a signal over its pin, has the pass legs as its seam, and is switched by `improve.signals`, not `improve.close`. The new text calls it 'firm' that 'Both plans improve at the end of a build and land with it', and section 6 says 'the same added unit at the same moment'. Neither sentence is in the base version. The comparison mentions a patch build only for plan C and never for plan D, so the owner is not told that plan D's 0.0% added collision and 0 added landings cover only the route the replay modelled. Part of the section 6 claim holds: until the chain lands, plan D compares its readings at the close, both plans take their stop readings from the methodology's section 8, and the text does name the pins and the list of readings as extra. The effect is contained: the plan D verdict is frozen and the recommendation is plan B. Fix: it corrects line 18 and section 6, but section 3's L1 bullet still says that plans A, B and D 'add no new meeting', and the zeros for plan D in the section 2 table stay unqualified. | instance | - | class:restated-rule-drops-its-other-arms |
| 7 | seams | memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-1-comparison.md:305 | low | low | confirmed | I read the comparison at fff1de70e1. The section 7 row on landing improvements says 'All ten owe their suites, and seven owe a timing'. In section 4 seven proven rows carry 'owed: timing, suites', and an eighth, `85e4fe8e24`, carries 'owed: timing at another input size, suites'. The section 4 prose says its class asks for more than one input size. So the row the owner decides from leaves out one timing debt. This diff wrote the sentence. The effect is contained because section 4 states the debt twice. A grep finds the short form in section 7 only, since the section 4 bullet already adds the `85e4fe8e24` sentence, so the fix covers every instance. Its new text has no bare digit for the checker to flag. | sound | - | class:hand-typed-count-of-an-enumerated-population |
| 8 | verification | memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-2-comparison-check.py@f9938b8a:292 | medium | medium | confirmed | I re-ran the probe by importing the checker and calling check_record on the text in memory. The unmodified record gives 0 findings. With the turn_tokens B and D version figures swapped it gives []. With the row 'without the commits that edit a gate' deleted it also gives []. In the source, check_record sends every table except the score table through check_prose, which only compares a figure with the source printed next to it. The header, row set and column of the ranking table are never read. The docstring's 'does NOT see' list does not name this. The diff added the table, and its committed cells are correct, so the effect is contained to later edits. The proposed fixed header, fixed list of readings and source bound to each column would catch both breaks. The section 2 table is already bound this way and the commit table is bound to its entries, so this is the only cited figure table left without a shape check. | sound | - | new:figure-checked-against-its-own-label-and-not-its-place |
| 9 | verification | memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-14-sensitivity.py@10cd42c6:44 | low | low | confirmed | I ran measure_late_fixes in memory with `repair of [HML]\d` added to WIDE. It returned 12 of 70 flights and 98 of 642 looks, against the printed 11 and 95. The added flight ends in f4e0ab9f26 (3 looks), whose body opens 'The third diff review found that the repair of M3 drops every unit'. It is a review fix that the pattern misses. Section 5 and deviation 9 give the counts with no word that they can miss such a fix; only the script's docstring says so. No verdict moves, because L2's limit is half. The section 5 sentence is the part of the fix that cures the class, since any subject pattern will miss some fixes. Calling the count a minimum looks fair: three of the wide-only hits I opened (f2aae168f9, a01a755b28, a889cd633b) all say in their bodies that they fix closing review items. The pattern widening alone would cure only this instance, but it is offered as optional. | sound | - | class:degradation-known-but-unreported |
| 10 | verification | memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-deviation-10.md:11 | low | low | confirmed | Read at fff1de70. The ledger's AC5 row records only 'each of the six breaks'. Deviation 10's Evidence line covers only the script's refusals, so neither new join has a recorded red. I called check_record in memory. The committed text gives []. Removing the mark, adding it to the 3058e5a36b row, and un-naming tree_lib.py each give one `commit` finding. Changing the cell to 'not a gate edit: reads the landed...' gives [], because checker line 204 tests `GATE_MARK in cells["Change"]`. Both joins do fire, so this is a gap in the record plus a loose match. No committed row is wrong. The fix covers both joins and the match, and all six marked cells already begin with 'gate edit:', so startswith keeps the record green. | sound | - | class:refusal-branch-with-no-arm |
| 11 | intent | memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-1-comparison.md:305 | medium | medium | confirmed | Section 7 line 305 says 'seven owe a timing'. The section 4 row for 85e4fe8e24 says 'owed: timing at another input size, suites', so the record's own table gives eight. Methodology section 4 asks algorithmic cost for timing at more than one input size, and section 5 says a missing part is never a pass. In trial-W the `speed` of 85e4fe8e24 holds one command (`selfcheck`). For 003f2d4825 it holds two pairs, +17.119 s and -7.278 s, with the reading `not-shown`. The base had no such sentence, so this diff introduced it. The effect is contained, because the section 4 rows (DERIVED) and the bullet at 212-213 do state both exceptions. On the fix: it corrects section 7, but it leaves two miscounts standing. Section 8 would still say 'seven of the ten were not timed', while the trial files show eight with a null `speed`: the seven that owe a timing, plus 3058e5a36b, whose class owes none. The section 4 bullet would still open with 'Timing is owed by seven of the ten'. | instance | - | class:hand-typed-count-of-an-enumerated-population |
| 12 | intent | memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-1-comparison.md:170 | medium | medium | confirmed | I recomputed from the committed 15-sensitivity.json. Scaling turn_tokens by 3/5 for B and 1/4 for D gives B 9.32 and 4.28 against D 4.70 and 3.11. Scaling file_tokens gives B 4.06 and 1.87 against D 3.21 and 2.13. These match the finding. 14-sensitivity.py computes no_gate only at the priced tokens and the token parts only at the full yield, and no sentence in the record gives the combined result. Lines 15-21, 167-170 and 297 present the two readings as opposed. Line 297 gives plan D's lead at real tokens with no mention that it depends on arm M's three gate edits. Lines 271-273 touch this only as cost for each commit. The printed sentences are true and the order is still called unsettled, so the effect is contained. On the fix: the figures and the script change are right. But line 157 introduces the table with 'Each row after the first changes one thing and keeps the rest', and the two added rows would make that false. The fix also leaves section 1 and the section 7 default, the two places its own impact names, unchanged. | unsound | - | new:opposed-corrections-never-applied-together |
