**Serves:** diff-review PLAY-aKeenWhetstone-1 PLAY-aKeenWhetstone-2 PLAY-aKeenWhetstone-3
**Caused-by:** PLAY-aKeenWhetstone-1

# aKeenWhetstone: Tier-2 diff review of the methodology, the five plans and the trial comparison, round 1

Tier-2 · 2026-12-26 · adversarial fan, full: 5 finder lenses (`gov-reviewer`), 5 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). The range holds a research build for the owner with no product code: a methodology for improving touched code (unit 1), five plans with losing conditions plus a history replay and a judge (unit 2), and the trial's raw output with the comparison the owner decides from (unit 3). Every line ref in the items is pinned to its blob at the reviewed sha `c1f75930`.

**Reviewed range:** `acb618db197366e02dd195394388703826052836...c1f75930a2a0e585c1019d081accae7519fc3253`. **ROUND 1.**

## Verdict: CLEAN WITH FIXES

No confirmed finding is a blocker. The 18 confirmed findings make 13 items: 3 HIGH, 7 MEDIUM and 3 LOW.

The three HIGH items are all in the comparison record, and each one affects a choice the owner is asked to make:

- **H1:** half of the proven commits edit a merge-bar checker, which the methodology reserves for the owner. The comparison does not say so.
- **H2:** at the token costs the trial itself measured, plan D leads plan B on both improvement figures. The comparison tells the owner to use the printed score as a ranking.
- **H3:** seven of the ten proven commits owe a timing reading that was never taken. The comparison names only the held suites as owed.

Fix these before the owner is asked to choose a plan or to pick commits to land.

No finding shows a printed figure that disagrees with its raw file. No finding shows a committed verdict or a losing condition that is wrong under the committed rules. The defects are in what the record concludes, and in limits it leaves unsaid.

H1 and H2 pull the plan order in opposite directions: H1's reading favours plan B and H2's favours plan D. Fold them together. The record's statement that the order is not settled stays right.

The scaled figures in H2, M6 and M7 extrapolate from one session per arm.

## Review shape

Intensity full, raw 18, confirmed 18, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 5 | 5 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 5 | 5 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 13 items, 0 BLOCKER, 3 HIGH, 7 MEDIUM, 3 LOW.
Adjudicated tally by raw confirmed finding: 18 findings, 0 blocker, 4 high (ids 1, 2, 10, 14), 11 medium (ids 3, 4, 5, 7, 8, 11, 12, 13, 15, 16, 17), 3 low (ids 6, 9, 18).
Every finding keeps its binding grade.
No refuted finding was shown, so no twin is flagged.

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 5/5 returned, 0 DIED.
- Demotions and discards: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 15 judged sound, 1 judged UNSOUND (finding 1), 2 judged INSTANCE-ONLY (findings 2 and 7, each curing the cited instance and leaving its class standing), 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 2 RE-GRADED by the skeptic (findings 7 and 11, from high to medium).
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none were supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: no spec was supplied; `context` was the caller's statement.
- Checklist: 32 items acquired by the harness from `--for-diff acb618db197366e02dd195394388703826052836..c1f75930a2a0e585c1019d081accae7519fc3253`, each assigned to exactly one of 5 lenses: security 7, correctness 7, seams 6, verification 6, intent 6.
- By design: none supplied — no caller byDesign and a block of 0.
- Refuted findings shown: 0. Same-address pairs shown: 0.
- Dispositions: unclassed is refuse; 32 class slugs were handed as this run's checklist, and 260 leg names were read from `tools/gate-legs.json`.

No lens or skeptic batch died and no finding is outstanding.

This synthesis ran no gate. It re-derived the figures quoted in the items from the committed raw files, and they agree with the skeptics' figures. The second grade of arm T's patch, AC7 of unit 3, was still running at the main loop when this review was dispatched.

## Two limits on the fold

Both come from the comparison's own checker, `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-2-comparison-check.py@b66037ef`:

- Section 1 may hold at most 10 non-blank lines and holds 7. H1, H2, M1, M7 and L1 all ask for words there, so rewrite its lines rather than add one for each item.
- A digit in prose with no source is reported as `uncited`. Write a derived figure in words, or cite where it comes from.

## Items

### H1 (HIGH, finding 1): half of the proven commits edit a gate, and the owner is not told

**Where:**

- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-1-comparison.md@ce3661d9:15`: the scores given as the reason for the recommendation.
- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-2-4-judge.py@ecd2c577:610`: the test for banned and gate files skips every picked file.
- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-1-2-methodology.md@b05003df:119`: a gate or its threshold goes to the owner "in every case".
- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-2-2-trial-design.md@62e3cc09:164`: the exemption, stated in the trial design only.

**What is wrong:** Five of the ten proven commits edit `tools/policy/check_policy.py`: `3a6b511c07` and `003f2d4825` from arm W, and `93a2193f4c`, `a524b8839e` and `bc79ccd3f5` from arm M. That file matches the judge's own gate pattern. The judge admits them only because the file was one of the four picked. The comparison mentions neither the exemption nor the fact that the file is a gate.

**Consequence:** The owner reads the yields and scores as what an unattended pass could deliver, while the methodology withholds these edits from such a pass. With the judge's gate pattern applied to every file, the figures become:

| Plan | Yield | Score by version | Score by path |
|---|---|---|---|
| B, as printed | 5/4 | 27.36 | 12.57 |
| B, without files matching the gate pattern | 3/4 | 16.41 | 7.54 |
| D, as printed | 4/4 | 19.22 | 12.71 |
| D, without files matching the gate pattern | 1/4 | 4.80 | 3.18 |

Under that reading plan B leads on both figures. The headline that plan D may be the better plan, and the section 5 argument that measurements pay for themselves, both lean on arm M's three gate edits. The offer in section 7 to land "all of them" does not say that half of them change a merge-bar checker. Landing stays the owner's choice, which limits the harm.

**Fix (the finder's proposal was REJECTED by the skeptic; this is the skeptic's corrected fix):**

1. In section 4, mark every `check_policy.py` row, the five proven ones and `4310eb0672`, as an edit to a gate, which section 6 of the methodology reserves for the owner. Note that `gen_build_index.py` and `govkit.py` also run as merge-bar legs.
2. In sections 1, 3 and 8, state the judge's exemption for picked files.
3. Give the figures without files matching the gate pattern as a sensitivity reading beside the unchanged score. Say that plan B leads on both under that reading, and do not call the order settled.
4. Qualify the section 5 cost argument, since three of arm M's four proven commits are gate edits, and qualify the landing row in section 7.

**Left-shift gate suggestion:** Have the comparison's checker report any section 4 row whose file matches the judge's `gate` pattern and does not carry the mark. In the proof command that section 6 proposes, print a `gate edit, owner decides` line for such a commit whether or not the file was picked.

**Disposition:** `class:restated-rule-drops-its-other-arms`. The design's exemption was left behind when its result was carried into the comparison.

### H2 (HIGH, findings 2 and 14): the score is offered as a ranking, and the trial's own token costs reverse it

**Where:**

- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-1-comparison.md@ce3661d9:72`: "Read each score as a way to rank the plans, never as a budget."
- The same file at `:127` (the ranking), `:212` ("This speaks for plan D"), `:231` (the plan B default) and `:243` ("It ranks and does not estimate").
- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-11-arms.tsv@c5e6a29b:5`: arm W's tokens; arm M's are at `:6`.

**What is wrong:** The replay prices every builder turn alike. The real sessions differed far more: input and output together, arm W used 735,717 tokens (DERIVED) for 5 proven commits and arm M 311,105 for 4. The replay's average turn is about 418,000 tokens (DERIVED) for plan B and about 305,000 for plan D. So plan B is under-priced by a wide margin and plan D hardly at all. The record shows that the costs differ, and never says that the ranking depends on it.

**Consequence:** Improvements for each million tokens, at each pricing:

| Pricing | B by version | D by version | B by path | D by path |
|---|---|---|---|---|
| the replay's, as printed | 27.36 | 19.22 | 12.57 | 12.71 |
| the arm's tokens for each agent turn | 15.53 | 18.82 | 7.14 | 12.45 |
| the arm's tokens for each file read | 6.77 | 12.86 | 3.11 | 8.51 |

Plan D leads on both figures at either measured pricing, by about two to one or more when scaled by file. The owner is told that plan B leads by version and that plan D is ahead "by a hair" by path. The main choice in section 7 therefore rests on a lead that the trial's own cost does not support.

**Fix (the class-level fix the skeptic gave for finding 2, joined with finding 14's fix, judged SOUND):**

1. Keep the committed score, the fixed recommendation rule and the tie-key pick.
2. Replace the sentence at line 72 with a statement that the ranking depends on the replay's price of one builder turn, whatever number of files it covers.
3. State that plan D leads on both figures at the arms' real tokens in section 1, in the section 3 ranking paragraph and beside "This speaks for plan D" in section 5.
4. Qualify "It ranks and does not estimate" in section 8 and the plan B default in section 7.
5. Run `--score` again with the arms' real tokens supplied, so that the score file prints them. L2 covers that step.
6. Label the recomputed pairs as an extrapolation from one session per arm.

Finding 2's own proposal covered line 72 and section 1. It cures the cited instance alone and leaves the same claim standing in sections 3, 5, 7 and 8.

**Left-shift gate suggestion:** When `replay.py --score` is given arm tokens, have it also print the order at those tokens and say when that order differs from the priced one. A checker cannot judge the wording, so the class entry below carries the reviewer question: does the ranking hold when each assumed input is replaced by the one the run measured?

**Disposition:** `new:conclusion-not-rerun-on-the-measured-input` for both findings. The class: a record prints an assumed input and the measurement that contradicts it, and never says that its conclusion changes with the measured one.

### H3 (HIGH, finding 10): "proven" is said to cover Timing, which was not run for seven of the ten

**Where:**

- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-1-comparison.md@ce3661d9:160`: "Proven here means three of the methodology's four parts", with only the held suites named as owed.
- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-2-4-judge.py@ecd2c577:665`: the judge returns before any timing unless the commit's `Claims` trailer holds `speed`.
- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-1-2-methodology.md@b05003df:77`: the classes that owe all four parts, at `:77` to `:79`, and at `:108` the rule that a part that could not be run "is a missing part and never a pass".

**What is wrong:** The methodology asks for all four parts, Timing included, for process spawns, repeated reads and algorithmic cost. Seven proven commits of those classes hold no timing at all: `ad1af3588f`, `e1137b3a15`, `3a6b511c07`, `93a2193f4c`, `a524b8839e`, `bc79ccd3f5` and `5b10479262`. An eighth, `85e4fe8e24`, is classed as algorithmic cost, which owes timing at more than one input size. It was timed on one command over the base tree only.

**Consequence:** The owner would land from this list believing that only the suites are missing. A check that never ran reads as one that passed.

**Fix (judged SOUND by the skeptic):** Say for each commit which parts were read, for example that for seven of the ten Timing was not run either, because they claimed only work or size, and that `85e4fe8e24` was timed at one input size. List Timing beside the held suites as owed before landing. Add the same limit to section 8.

**Left-shift gate suggestion:** Have the judge print, for each commit, the parts its class owes and the parts that were read, and mark an owed part that was not read as missing. The comparison's checker can then join a parts column in section 4 to those fields.

**Disposition:** `class:restated-rule-drops-its-other-arms`.

### M1 (MEDIUM, findings 3, 8 and 11): two of the four losing conditions could never reject plans B to E

**Where:**

- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-1-comparison.md@ce3661d9:15`: "Only plans B and D meet no losing condition", and the list of badly drawn conditions at `:117`.
- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-2-3-replay.py@c2fc12c5:385`: the L2 count, and at `:408` the L4 count.

**What is wrong:**

- **L2** counts a look only when it stands earlier than the last pass of its own flight. The looks of plans B and D and of plan E's closing half are placed at the landing, which is never earlier. The looks of plan C and of plan E's queue belong to no flight, so they are dropped from the count.
- **L4** counts only turns of kind `pass`, which only plan A creates.

Both readings are therefore zero by construction for plans B, C, D and E. The list of badly drawn conditions names L4 for plan A only, plus L1 and L3. It does not name this.

**Consequence:** The first reason given for the recommendation reads as four tests passed. Plans B and D were really tested by L3 and by the part of L1 that counts proven commits outside the four files. No verdict and no rank is wrong.

**Fix (judged SOUND by the skeptics on all three findings):** Add a bullet to the section 3 list: L2 and L4 can be met by plan A alone, because every other plan's look has no later pass of its own flight and takes no pass turn, so their zeros are true by construction. Reword the "Why" bullet in section 1 to say that plans B and D stand on L3 and on the part of L1 that can move. Leave the verdict lines as they are.

**Left-shift gate suggestion:** Extend `replay.py --selftest` to show, for each losing condition and each plan, a planted history in which the condition is met. Where none can exist, `--conditions` prints `cannot be met by plan X`, so the limit is known before the results are.

**Disposition:** `class:armed-but-unreachable-rule` for all three findings.

### M2 (MEDIUM, findings 4 and 17): coverage counts only looks within one day, and the record never says so

**Where:**

- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-1-comparison.md@ce3661d9:33`: the coverage row; its only explanation, the divisor, is at `:51`, and its use as a tie key is at `:128`.
- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-2-3-replay.py@c2fc12c5:382`: a touch is covered only when its shortest wait is at most one day.

**What is wrong:** The trial design defines coverage as the share of touches whose file is looked at within one day. The comparison prints the share without that limit.

**Consequence:** The owner reads 25.4% as plan B never seeing three quarters of touched code. Looks at any time tell another story:

| Plan | Printed coverage | Touches looked at in the end, of 1,650 |
|---|---|---|
| A | 100.0% | 1,650 |
| B | 25.4% | 1,635 |
| C | 2.2% | 450 |
| D | 13.6% | 1,291 |
| E | 15.5% | 902 |

Coverage is also the first tie key for plan B over plan D, so the reader cannot see that this key measures promptness. Plan B leads plan D on both readings, so the ranking does not change.

**Fix (judged SOUND by the skeptics on both findings):** Say under "How to read the table" that coverage counts a touch only when its file is looked at within one day. Give the reach at any time beside it, cited from `replay#plans.{p}.delay_seconds.touches`.

**Left-shift gate suggestion:** Have the checker require each measure's window or population where the replay's parameters hold one, here `coverage_days`, to be named in the reading notes.

**Disposition:** `class:rate-quoted-without-its-denominator` for both findings.

### M3 (MEDIUM, findings 5 and 12): the judge calls new code reached when no command ran it

**Where:**

- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-2-4-judge.py@ecd2c577:525`: added lines are tested only where the hunk replaces no old code line.
- The same file at `:518`, where the count leaves those lines out, at `:19`, the list of what the judge does not see, and at `:826`, the plant for a pure addition.
- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-2-2-trial-design.md@62e3cc09:151`: `unproven` applies when no run reached a changed line.

**What is wrong:** In a hunk that both removes and adds code, only the removed lines are checked. A skeptic replayed the function on such a hunk: an executed `return x` became a branch that calls `wrong(x)` and never ran, plus `return x + 0`. The judge answered one line changed, one reached, none missed. No self-test plant covers a mixed hunk. The arms were told that a changed line no command reaches counts as not proven.

**Consequence:** A commit can be graded proven while part of its new code never ran, and section 6 proposes this judge as the start of the shipped proof command. The gap occurs in the data: `a524b8839e` replaces a three-line statement with a longer loop and is recorded as three lines changed and three reached. The effect is contained. Equal output on clean and altered trees is still required, and no committed verdict is shown to be wrong.

**Fix (judged SOUND by the skeptics on both findings):**

1. For every hunk, require each added statement to be reached by a new run, and record each miss as `new line N`.
2. Add a plant that replaces a reached line with that line plus an unreached branch, and expect `unproven`.
3. Check the reach of the ten proven commits again.
4. Until then, or if the verdict rule has to stay frozen, state the limit in the judge's list of what it does not see and in section 8 of the comparison.

**Left-shift gate suggestion:** The plant in step 2 is the regression check. It moves with the judge into the self-test of the proof command when that is built.

**Disposition:** `class:invariant-held-on-one-admission-path` for both findings. The reach rule holds for pure additions and is absent for mixed hunks.

### M4 (MEDIUM, finding 7): plan B runs before the closing review, so review fixes do land on top of it

**Where:**

- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-1-comparison.md@ce3661d9:185`: "At the end of the build nothing later stands on top". The finding cites `:181`, in the same list.
- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-2-1-plans.md@55d2c761:52` and `:59`: plan B runs before the closing review. The rows at `:57` and `:97` say "with no later pass of the build on top".
- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-2-3-replay.py@c2fc12c5:324`: the replay places the look at the landing instead.

**What is wrong:** The build method fixes the closing review's findings in a further pass, after plan B's unit. The replay cannot see that pass as later code, because it places the look at the landing commit. So the 0.0% held suite share of plans B and D and of plan E's closing half comes from the model and is not a measurement.

**Consequence:** The owner is told as a fact that nothing stands on top of plan B's improvements when the suites run. The replay's own population shows otherwise: 6 of 70 flights, holding 48 of plan B's 642 looks, end in a pass whose subject names the closing review. Counting subjects that say only "fix pass" or "review round", it is 10 flights and 94 looks, 14.6%. That is far below L2's 50% limit, so no verdict or rank is shown to change.

**Grade:** MEDIUM, the binding grade. The finder graded it high and the skeptic medium.

**Fix (the finder's proposal was judged INSTANCE-ONLY; this is the skeptic's class-level fix):**

1. In section 5, beside the L2 lines and beside the held suite share row, say that the replay places the closing look of plans B, D and E at the landing, while the plans run it before the closing review, whose fix pass then stands on top.
2. Give both probe figures above, and drop "nothing later stands on top".
3. Correct the same claim in the "Proof runs at" rows of the plans record, lines 57 and 97, by a deviation record or a dated note, to "with only the closing review's fixes on top".

The finder's proposal changed the comparison only. It cures the cited instance and leaves the claim standing in the plans record. It also called the 10 flights a lower bound, which the skeptic did not accept, because four of them do not name the closing review.

**Left-shift gate suggestion:** Give the replay's self-test a planted flight whose last pass is a closing-review fix, and expect plan B's look to stand before it.

**Disposition:** `class:two-answers-to-one-question`. The plans record and the replay answer differently where plan B's look stands.

### M5 (MEDIUM, finding 13): the reproducibility check covers 1 of 17 verdicts and none that ranks a plan

**Where:** `memory/builds/aKeenWhetstone/spec/2026-12-26-spec-PLAY-aKeenWhetstone-3.md@319fb350:322`, criterion AC7, and scope item S7 at `:55`. The finding cites line 376; at the reviewed sha AC7 starts at line 322.

**What is wrong:** AC7 should go red when "a verdict in the record cannot be made again from what is committed". It re-grades only the arm with the fewest commits. That is arm T, with one commit and one `proven-smaller` verdict.

**Consequence:** The check covers no verdict of the kinds `proven-less-work`, `proven-faster`, `unproven` or `no-gain`. The yields that rank the standing plans, 5/4 and 4/4, come from arms W and M alone, and a verdict there that could not be made again would leave AC7 green. The criterion names its subset openly, and the comparison never claims that arms W or M were reproduced.

**Fix (judged SOUND by the skeptic):** When AC7 is recorded, state that it covers arm T's single verdict and nothing from arms W or M. Preferably also re-grade a few commits that carry the ranking, for example `85e4fe8e24`, `003f2d4825` and one unproven commit, from their patch files in a fresh `--work` folder.

**Left-shift gate suggestion:** Where a criterion checks a sample, its "Red when" line should name the sample and not the whole. No machine gate reads that wording, so the class's checklist entry carries it.

**Disposition:** `class:criterion-asserts-what-its-own-command-cannot-show`.

### M6 (MEDIUM, finding 15): plan B's lead by version assumes more per session than a session was allowed

**Where:**

- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-1-comparison.md@ce3661d9:250`: the section 8 bullet on what the replay assumes, and the ranking at `:127`.
- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-11-arms.tsv@c5e6a29b:5` and `:6`: both arms "returned at its cap of commits".
- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-2-2-trial-design.md@62e3cc09:109`: at most eight improvements in a session.

**What is wrong:** Arms W and M both stopped at the cap of eight commits, so their yields are partly set by the cap. The score multiplies the yield by the files each turn covers. Plan B looks at about nine files a turn, so it is credited with about eleven proven improvements for each agent start. A session could commit eight at most, and arm W had five proven.

**Consequence:** With the trial's yield for each session in place of its yield for each file, plan B scores 11.97 and plan D 13.13, so plan B's lead by version is gone. Section 5 mentions the cap only when it discusses measurements. The effect is contained, because the order is already called unsettled.

**Fix (judged SOUND by the skeptic):** Add a section 8 bullet, pointed to from the ranking paragraph in section 3. It says that both arms hit the cap of eight commits, that 5/4 and 4/4 are therefore capped figures, that plan B's 800 improvements assume about eleven proven for each agent start, and that plan B's lead by version rests on this.

**Left-shift gate suggestion:** Have `replay.py --score` print the proven improvements it assumes for each agent start beside the session cap, and flag a plan that is over it.

**Disposition:** `new:conclusion-not-rerun-on-the-measured-input`.

### M7 (MEDIUM, finding 16): at the measured session time, plan B comes close to its cost limit

**Where:**

- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-1-comparison.md@ce3661d9:18`: "The real cost is likely higher", and plan B's L3 line at `:86`.
- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-2-3-replay.py@c2fc12c5:401`: the added share, which rises in proportion to the price of a turn.

**What is wrong:** L3 rejects a plan that adds more than 25% to the median build's agent time. Plan B reads 6.5% because a turn is priced at 790 seconds (DERIVED). Arm W's session took 40.1 minutes.

**Consequence:** At arm W's time the share is about 19.9%, and the limit is reached at about 50 minutes a turn. Arm W covered four files, while a plan B turn covers about nine. The owner reads a wide margin where the trial's own measurement leaves a narrow one. Both inputs are printed, so a reader can work it out, and the verdict is right under the committed rule.

**Fix (judged SOUND by the skeptic):** In the cost bullet of section 1, and beside plan B's L3 line in section 3, state that at arm W's measured time the share is about a fifth against a limit of a quarter, for only four files. Say that the condition stays unmet only at the replay's price or under a session cap. Leave the verdict as it is.

**Left-shift gate suggestion:** Have `replay.py --score` print, beside L3, the price of a turn at which the condition would be met.

**Disposition:** `new:conclusion-not-rerun-on-the-measured-input`.

### L1 (LOW, finding 6): "the median build" leaves out the builds with no ledger

**Where:** `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-1-comparison.md@ce3661d9:53`, and the unqualified "median build's agent time" at `:17`.

**What is wrong:** The added agent time is a median over the 37 builds that have a ledger. The month holds 60 builds, and the comparison never gives that number.

**Consequence:** The owner reads the headline cost as covering every build in the month. No verdict changes, and the trial design states the measure correctly.

**Fix (judged SOUND by the skeptic):** Write "the median over the 37 builds with a ledger, of 60 (`replay#populations.builds`) in the month" at line 53, and "the median build that has a ledger" at line 17.

**Left-shift gate suggestion:** The check suggested in M2 covers this too: a measure over part of a population names the part and the whole.

**Disposition:** `class:rate-quoted-without-its-denominator`.

### L2 (LOW, finding 9): the score file says the arms' tokens were not supplied

**Where:**

- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-12-score.txt@5ca53e92:44`: "tokens the arms really used · not supplied".
- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-2-3-replay.py@c2fc12c5:828`: the `--arm-tokens` option, which nothing in unit 3 uses.

**What is wrong:** Unit 3 collected the tokens in its arms file. The trial design says they are printed beside the score where unit 3 supplies them. No step of unit 3 passes the option, which reads JSON while the arms file is a TSV.

**Consequence:** The score file reports as missing what stands in the file next to it. No verdict or rank changes, and section 2 of the comparison quotes the figures itself.

**Fix (judged SOUND by the skeptic):** Run `--score` again with a JSON file made from the arms file, commit the new score, and update AC3's command to match. The alternative is to say in the comparison, beside the real costs, that the score was run without `--arm-tokens` and that the arms file holds the figures. H2's fix asks for the first.

**Left-shift gate suggestion:** Have the comparison's checker refuse a score file that says `not supplied` while the arms file holds token columns.

**Disposition:** `class:record-omits-a-figure-its-spec-names`.

### L3 (LOW, finding 18): the four files are not named, and one of them gave no commit

**Where:** `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-1-comparison.md@ce3661d9:134`.

**What is wrong:** Section 4 speaks of "the four files" and never names them. The fourth, `tools/memory-tree/tree_lib.py`, drew no commit from any arm. The only trace is the count "proves nothing on 1 of 4 files (DERIVED)" in the verdict block.

**Consequence:** The reader cannot tell that a quarter of the sample gave no candidate, which is itself a result about yield. The figures and verdicts are right as printed.

**Fix (judged SOUND by the skeptic):** Name the four files from `pick#subjects` in section 4. Add a sentence that no arm made a commit on `tools/memory-tree/tree_lib.py`, so all the yield comes from three files.

**Left-shift gate suggestion:** Have the comparison's checker require every path in `pick#subjects` to appear in section 4.

**Disposition:** `class:zero-witness-over-an-unnamed-population`.

review-shape kind=diff-review round=1 intensity=full at=synth raw=18 confirmed=18 refuted=0 merged=0 unverified=0 blocker=0 high=4 medium=11 low=3 agents=11 out-tokens=93318 trigger=owed shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=4 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-1-comparison.md:15 | high | high | confirmed | I re-ran the arithmetic. With the judge's own gate pattern applied to every file, B goes from 5 to 3 proven (27.36 to 16.41 by version, 12.57 to 7.54 by path). D goes from 4 to 1 (19.22 to 4.80, 12.71 to 3.18). The five check_policy.py commits are the ones named. judge.py run_steps skips the banned and gate test for picked files ('path not in shown and'). Methodology section 6 sends 'a gate or its threshold' to the owner in every case. The trial design says a picked file is never counted as a gate file, but the comparison has no mention of a gate anywhere. The 'plan D may be the better one' headline and arm M's cost-per-commit argument therefore rest on edits the methodology withholds from an unattended pass, and the owner is not told. Landing stays the owner's choice (section 7), which limits the harm but not the misreading. The fix is unsound because it tells the owner the order is 'then settled for plan B'. That is a post-hoc cut on a file-name pattern, over one run of four files. The other proven files also run as merge-bar legs in tools/gate-legs.json (gen_build_index.py --check-format, govkit.py selfcheck and epoch), so the name pattern does not settle which edits touch a gate. It also leaves the sixth check_policy.py row, 4310eb0672, unmarked. | unsound | two-answers-to-one-question | class:restated-rule-drops-its-other-arms |
| 2 | correctness | memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-1-comparison.md:72 | high | high | confirmed | I recomputed from the arms file and the replay. Arm W used 735,717 tokens (DERIVED) and arm M 311,105. Per agent turn, B is 51.5M tokens, giving 15.53 by version and 7.14 by path; D is 17.1M, giving 18.82 and 12.45. Scaled per file read, B is 6.77 and 3.11, D 12.86 and 8.51. Both scalings put D first on both figures, while the priced score puts B first by version. The under-pricing is uneven: B's priced turn is about 418k tokens against 736k real, D's about 305k against 311k. Line 72 still tells the owner to read the score 'as a way to rank the plans', and the record never says the order flips. score.txt prints 'tokens the arms really used · not supplied', although the trial design promised those tokens beside the score. The extrapolation rests on one session per arm, but it uses the trial's own data and contradicts the ranking advice. The fix corrects line 72 and section 1. It leaves the same claim standing at section 8 ('It ranks and does not estimate') and in the ranking paragraph of section 3, and score.txt still lacks the real tokens. | instance | - | new:conclusion-not-rerun-on-the-measured-input |
| 3 | correctness | memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-1-comparison.md:15 | medium | medium | confirmed | I read this in replay.py. 'late' needs look.flight and look.order < flight['last']. For B, D and E's closing half, order is the landing commit's topological order, and 'last' is the highest order among passes that landing brings in, so the test can never hold. C and E's queue have no flight. own_turn counts only turns of kind 'pass', and only the plan A branch creates those. The replay shows late_proof 0 and own_turn 0 for B, C, D and E. The comparison's list of badly drawn conditions covers L4 for plan A only, plus L1 and L3. It does not say that L2 and L4 cannot be lost by any other plan, yet line 15 gives 'meet no losing condition' as the first reason for B and D. The zero L2 reading does reflect a real property of landing-time plans, so the effect is an overstated reason and not a wrong verdict. The fix states the limit where the other limits are listed and qualifies the sentence that relies on it. | sound | vacuous-any-over-an-empty-input | class:armed-but-unreachable-rule |
| 4 | correctness | memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-1-comparison.md:33 | medium | medium | confirmed | measure_plan adds to 'covered' only when min(waits) <= coverage_days * DAY, and coverage_days is one day. The trial design defines it that way. The comparison never says so: its 'Shares' bullet gives only the denominator, 1,650, and nothing in the record mentions one day. The replay's delay_seconds.touches gives the eventual reach: A 1650, B 1635 (99.1%), C 450, D 1291 (78.2%), E 902. A reader of the table would take 25.4% as the share plan B ever looks at. Coverage is also the first tie key cited for B. The effect is a misread row, not a changed verdict. The fix names the window and gives the eventual reach with a source in the replay; the five figures match the raw file. | sound | rate-quoted-without-its-denominator | class:rate-quoted-without-its-denominator |
| 5 | correctness | memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-2-4-judge.py@ecd2c577:525 | medium | medium | confirmed | In measure_reach, new lines are checked only under `if after and not before and not any(...)`. A hunk that replaces a code line therefore never has its added lines tested. I imported the module and replayed the case: old `return x` became an `if x > 9: return wrong(x)` branch plus `return x + 0`, and the new run never ran the wrong(x) line. It returned changed 1, reached 1, missed []. The arms' rule and the trial design's `unproven` row promise more than this. The judge's 'does NOT see' list and the design's reader notes disclose only the add-only hunk rule. The effect is contained: no proven commit is shown to depend on the gap, and equal output on clean and altered trees is still required. The fix covers every hunk, which also closes the one-line-is-enough rule for add-only hunks, and it adds a plant and a re-check of the ten proven commits. | sound | - | class:invariant-held-on-one-admission-path |
| 6 | correctness | memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-1-comparison.md:53 | low | low | confirmed | The replay's populations hold builds 60 and builds_with_ledger 37. Comparison line 53 says 'the median over 37 builds', and the condition block says 'median of 37 builds'. Line 17 says 'the median build's agent time' with no qualifier, and the comparison never gives the 60. The trial design does say 'median over the builds that have a ledger', so the measure is disclosed upstream and only the owner-facing wording is short. No verdict changes. The two edits cure both places that carry the claim in prose. | sound | rate-quoted-without-its-denominator | class:rate-quoted-without-its-denominator |
| 7 | seams | memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-1-comparison.md:181 | high | medium | confirmed | Plan B's trigger is 'the closing review has not started', and its seam is 'before the closing review of section M8' (plans record lines 52 and 59). `doc.build-method#m8-closing-the-build` then has the review's findings fixed in a further pass. derive_looks gives plan B's look the order of the flight's landing, and `late` needs look.order < flight['last'], so a review-fix pass can never count. I reran the flight derivation read-only: 70 flights, 642 looks, and 10 flights holding 94 looks whose last code pass has a review-fix or fix-pass subject. Six of those, holding 48 looks, name the closing review outright: dTotalRecall, dEarlyVerdict, aSharpLatch, dSteadyHold, aLighterUnit and dRedeemedHarness. The other four say only 'fix pass' or 'second review round', so 10 is not a strict lower bound. The sentence at line 185 is therefore false as a general claim, and the 0.0% comes from the model. I grade it medium because even 94 of 642 (14.6%) is far below L2's 50% limit, so no verdict or ranking is shown to change. The fix corrects the comparison but leaves the same false claim in the plans record at lines 57 and 97 ('with no later pass of the build on top'). | instance | - | class:two-answers-to-one-question |
| 8 | seams | memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-1-comparison.md:116 | medium | medium | confirmed | Checked in replay.py. Closing looks of plans B, D and E take history['order'][flight['landing']], which is never below flight['last']. Looks of plan C and of plan E's queue are added with flight None, and `late` requires look.flight. So L2's count is 0 by construction for plans B, C, D and E. own_turn counts only turns of kind 'pass', which only the plan A branch creates, so L4 cannot fire for the others either. The comparison's 'badly drawn' list covers L4 for plan A, L1 for plans that land with the build, and L3 for plan C and plan E's queue. It never says that L2 and L4 are structurally unable to reject plans B to E, while section 1 rests the recommendation on 'Only plans B and D meet no losing condition'. This overstates the evidence to the owner and leaves the verdicts unchanged. It is not a duplicate of id 7, which is about the model contradicting plan B's trigger. The added bullet and the qualified 'Why' line cure every place the claim is made. | sound | - | class:armed-but-unreachable-rule |
| 9 | seams | memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-12-score.txt:44 | low | low | confirmed | The last line of 3-12-score.txt reads 'tokens the arms really used · not supplied', while 3-11-arms.tsv holds input and output tokens for T, W and M. replay.py has --arm-tokens (lines 828 and 838) and expects JSON. The unit 3 spec's step 6 and AC3 run --score over the replay and three trial files only, so the option is never used. The design's wording is conditional ('where unit 3 supplies them'), and comparison section 2 quotes the figures itself. No verdict, rank or conclusion changes, so this is a cosmetic gap in the record. Either proposed remedy closes it. | sound | - | class:record-omits-a-figure-its-spec-names |
| 10 | verification | memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-1-comparison.md:160 | high | high | confirmed | Methodology section 4 asks for 'all four parts' for process spawns, repeated reads and algorithmic cost. Section 5 says 'A part that could not be run is a missing part and never a pass'. judge.py measure_commit returns before timing unless Claims holds 'speed'. I read the trial JSON: speed is null for the proven commits ad1af3588f, e1137b3a15, 3a6b511c07, 93a2193f4c, a524b8839e, bc79ccd3f5 and 5b10479262, all of them spawn or read classes. 85e4fe8e24 is algorithmic cost and was timed on one command over the base tree only, not at more than one input size. The comparison still says 'Proven here means three of the methodology's four parts' and names only the held suites as owed before landing. That is false for most of the proven rows, and it is what the owner would land from. The fix corrects the statement, the owed list and section 8. | sound | - | class:restated-rule-drops-its-other-arms |
| 11 | verification | memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-1-comparison.md:15 | high | medium | confirmed | In replay.py, looks from B, D and E's closing half carry order = history order of the flight's landing. A landing contains the flight's passes, so it can never be earlier than flight['last']. C's looks and E's queue looks carry flight None, which the 'late' filter drops. The L2 reading is therefore 0 by construction for B to E. own_turn counts only turns of kind 'pass', which only the plan A branch emits, so L4 is also constant at 0 for B to E. The 'badly drawn' list in section 3 discloses L1 for plans that land with the build, L4 for plan A and L3 for C and E's queue. It never says that L2 and L4 cannot fail for the other four plans, yet section 1 gives 'meet no losing condition' as the first reason. I grade it medium because the zeros are true structural properties of those plans, section 5 partly explains the L2 one, and no verdict or rank is wrong. The proposed bullet and rewording cover every affected plan and condition. | sound | - | class:armed-but-unreachable-rule |
| 12 | verification | memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-2-4-judge.py@ecd2c577:525 | medium | medium | confirmed | In measure_reach, new lines are checked only under 'if after and not before', and 'changed += len(before) or bool(after)' leaves them out of the count in a mixed hunk. A replaced executed line plus an unexecuted new branch therefore gives missed: [] and can read as proven. PLANTS has a pure addition and a one-line replacement of an unreached line, but no mixed case. The hole is live in the data: a524b8839e replaces a 3-line statement with a new multi-line loop and is recorded as changed 3, reached 3. The arms' text says 'A changed line that no command reaches counts as not proven'. The design describes only the add-only hunk, and neither the 'does NOT see' list nor comparison section 8 states this limit. The effect is contained: output comparison and work counts still ran, and no committed verdict is shown to be wrong. The fix covers every hunk and adds the missing plant, or states the limit where the rule stays frozen. | sound | - | class:invariant-held-on-one-admission-path |
| 13 | verification | memory/builds/aKeenWhetstone/spec/2026-12-26-spec-PLAY-aKeenWhetstone-3.md:376 | medium | medium | confirmed | Spec AC7 grades only 'the arm with the fewest commits, but at least one', yet its red condition is 'a verdict in the record cannot be made again from what is committed'. The verdict files hold T 1 commit (proven-smaller), W 8 and M 8, so 1 of 17 verdicts is re-graded. No less-work, faster, unproven or no-gain verdict is exercised, and the 5/4 and 4/4 that rank B and D come only from W and M. AC3 re-runs the scoring over the committed verdicts and does not regenerate them. The effect is contained: the When clause names the subset openly, and the comparison never claims that W or M was reproduced. The staged ledger, outside the reviewed diff, names arm T's patch but does not say that W and M are uncovered. The fix works: stating the scope cures the overclaim, and the judge grades whatever commits stand over the base, so chosen patches can be graded. | sound | - | class:criterion-asserts-what-its-own-command-cannot-show |
| 14 | intent | memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-1-comparison.md:72 | high | high | confirmed | I recomputed it from 11-arms.tsv and the replay and verdict JSON. W used 735,717 tokens (DERIVED) for 5 proven commits and M 311,105 for 4. At the arms' tokens per file, B scores 6.77 by version and 3.11 by path, and D 12.86 and 8.51, so D leads both by about two to one or more. Line 72 still says 'Read each score as a way to rank the plans, never as a budget', right after showing that the mispricing differs by arm (three times the time for W, a fifth more for M). Section 5 says M took about half the tokens per proven commit and that this speaks for D, but nowhere does the record say the ranking itself reverses. Section 1 calls D ahead only 'by a hair' by path. score ends 'tokens the arms really used · not supplied', although the trial design promises them beside the score where supplied and --score accepts --arm-tokens. The hedge 'plan D may be the better one' softens this but does not disclose it, and it bears on the owner's main choice. The fix leaves the committed score and the fixed rule alone and corrects the claim. The derived ratio should be written in words or cited, because the comparison checker reports an unsourced digit in prose as `uncited`. | sound | - | new:conclusion-not-rerun-on-the-measured-input |
| 15 | intent | memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-1-comparison.md:250 | medium | medium | confirmed | 11-arms.tsv gives 'returned at its cap of commits' for both W and M, and the trial design caps a session at eight improvements. The replay has B at 642 looks in 70 turns (9.17 a turn) and D at 322 in 55 (5.85). At 5/4 a file, B is credited about 11.5 proven improvements per turn, above the eight commits a session could make at all. With the per-session yield I get 70*5/29.24 = 11.97 for B and 55*4/16.76 = 13.13 for D, so B's by-version lead goes. Section 5 mentions that both arms used all eight commits, but only when discussing measurements. Section 3's ranking and section 8 never tie the cap to the yield or the extrapolation; section 8 names only repeat yield on the same file. The effect is contained because the order is already called unsettled. The fix discloses the limit in both places that matter. Its derived count should be in words, since the checker flags an unsourced digit. | sound | - | new:conclusion-not-rerun-on-the-measured-input |
| 16 | intent | memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-1-comparison.md:18 | medium | medium | confirmed | replay.py measure_plan computes the share as the median of own_turns * price seconds / ledger time, so it is linear in the turn price. At arm W's 40.1 minutes against 790 s, 6.52% becomes 19.9%, and the 25% limit of L3 is reached at about 50.5 minutes a turn. W covered four files, while a plan B turn averages 9.17. Section 1 says only 'The real cost is likely higher' and section 3 prints L3 as '6.5%' not met. Neither says that the margin on a losing condition shrinks from wide to narrow at the trial's own measured time. Both inputs are printed, so a reader can work it out, and the verdict under the committed rule stays correct; the effect is contained. The fix adds the sensitivity in both places and leaves the verdict alone. The derived share should be put in words, since the checker flags an unsourced digit in prose. | sound | - | new:conclusion-not-rerun-on-the-measured-input |
| 17 | intent | memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-1-comparison.md:33 | medium | medium | confirmed | In replay.py measure code, `covered += min(waits) <= params['coverage_days'] * DAY`, with coverage_days = 1; the trial design defines coverage as the share of touches looked at within one day. The comparison mentions coverage in the table row, the divisor note, the tie-key sentence and section 8, and never states the one-day limit. The raw replay gives delay_seconds.touches B 1635, C 450, D 1291, E 902 of 1650, so 25.4% for B is promptness and not reach. The record uses it as the first tie key for B over D. The trial design is linked and the delay row hints at waiting, so the effect is contained: B also leads D on reach, and the ranking does not change. Fix: the definition placed in 'How to read the table' covers every later use of the word, and the two proposed sources resolve to the quoted figures in the form the record's checker accepts. | sound | - | class:rate-quoted-without-its-denominator |
| 18 | intent | memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-1-comparison.md:134 | low | low | confirmed | pick#subjects lists gen_build_index.py, check_policy.py, govkit.py and tools/memory-tree/tree_lib.py. The section 4 table's seventeen rows and the diff headers of all three arm patches touch only the first three. The comparison never contains the name tree_lib.py. Section 4 introduces 'the four files' without naming them or saying that one drew no commit; the only trace is the count 'proves nothing on 1 of 4 files (DERIVED)' in the verdict block. This is an omission in the text: yield figures and verdicts are correct as printed. Fix: naming the four files and stating the empty one matches the raw files and cures the omission; pick#subjects resolves in the checker. | sound | - | class:zero-witness-over-an-unnamed-population |
