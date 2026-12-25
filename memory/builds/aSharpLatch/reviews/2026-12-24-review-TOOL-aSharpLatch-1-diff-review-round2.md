**Serves:** diff-review TOOL-aSharpLatch-1 TOOL-aSharpLatch-2 TOOL-aSharpLatch-3
**Caused-by:** TOOL-aSharpLatch-1

# Diff review, round 2: aSharpLatch, the commit that repaired round 1's eight items

Tier-2 · 2026-12-24 · on `branch/focused-bell-ce5720` · adversarial fan through `tier2-review.js`: 5 finder lenses (`gov-reviewer`), 3 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). The range is one commit, `be3038dd91`, over 21 files, +372/−70 (DERIVED from `git diff --shortstat` over it). It repairs what [round 1](2026-12-23-review-TOOL-aSharpLatch-1-diff-review-round1.md) confirmed on the build's three units: the role gate's reading of a PowerShell assignment, the handoff render's file names, and the review's refusal of a `new:` name already on file. Every reference in the body is `<path>@<sha8>:<line>`, where `<sha8>` is the file's blob at the reviewed sha `be3038dd`.

**Reviewed range:** `e418c7eb7900d8faa25035393e714eb5913e646f...be3038dd91396c04be4242980ba226ec1f02bca5`. **ROUND 2.**

## Verdict: CLEAN WITH FIXES

**No item should stop the push.** Two items are MEDIUM and one is LOW. In all three the shipped code behaves correctly today: two are gaps in the new test arms, and one is a prompt that states a misleading count.

Seven of round 1's eight items are closed. L1 is half closed, and R2-L1 below is its other half. The review confirmed no defect in the hook's refusals, its admissions or its running time.

## Review shape

Intensity **full** · raw **3** · confirmed **3** · refuted **0** · merged **0** · unverified **0** (0 uncertain) · precision **1.00**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| correctness | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| seams | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |

Adjudicated tally by item: 3 items, 0 BLOCKER, 0 HIGH, 2 MEDIUM, 1 LOW.
Adjudicated tally by raw confirmed finding: 3 findings, 0 blocker, 0 high, 2 medium (ids 2, 3), 1 low (id 1).
Each item holds one finding, and every finding keeps its binding grade.

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 3/3 returned, 0 DIED.
- Demotions and discards: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 2 judged sound (ids 2, 3), 1 judged UNSOUND (id 1), 0 judged INSTANCE-ONLY, 0 none proposed, 0 NOT JUDGED.
- Severity on confirmed findings: 0 UNGRADED by the skeptic, 1 RE-GRADED by the skeptic (id 1, medium to low).
- Unverified findings: 0 answered UNCERTAIN by a skeptic, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: 4 spec documents supplied as `specs`, beside the range's commit messages.
- Checklist: 47 items, acquired by the harness from `--for-diff e418c7eb7900d8faa25035393e714eb5913e646f..be3038dd91396c04be4242980ba226ec1f02bca5`, each assigned to exactly one of 5 lenses: security 10, correctness 10, seams 9, verification 9, intent 9.
- By design: the caller's byDesign.
- Refuted findings shown: 0. Same-address pairs shown: 0. Twin flags: none.
- Dispositions: unclassed is `refuse`; 47 class slugs were handed; 258 leg names were read from `tools/gate-legs.json`.

No lens or skeptic batch was lost, and no finding is outstanding. The findings rest on reading the code and on probes of the pattern; none cites a run of a whole suite.

## Is each round 1 item closed?

This table is the synthesis's reading of the repair's diff, beside the findings the skeptics confirmed.

| round 1 item | closed? | what the repair did |
|---|---|---|
| M1 · left sides that carry the merge bar past the gate | yes | The pattern reads generic and array casts, quoted and variable properties, and an index three brackets deep. The suite holds a refused row per form. The hook's header and its README list what is still admitted. |
| M2 · plain values newly refused | yes | The step stops at every expression opener round 1 named. A number counts only before a comma, so `$o = 3rd/<script>` is still refused. |
| M3 · endless loop on a case-insensitive macOS volume | yes | `derive_prompt_name` lists the folder without `glob`, so the case-blind match decides on every platform. No macOS run is on record. |
| L1 · every class on file counted as handed | **half** | The printed count is right. The second count round 1 asked for is missing, and the text around it now disagrees with it: R2-L1. The new arm checks one of two renders: R2-M2. |
| L2 · no test of linear time | yes | A timed arm covers the four pieces round 1 asked for. It does not cover the index construct this same commit added: R2-M1. |
| L3 · no test of the newline fold | yes | An arm hands over `zeta-old\nFORGED` and wants it on one line. |
| L4 · stale acceptance ledger | yes | The ledgers and deviation 1 are restated from new probes, and deviation 4 records how the pattern departs from the spec. (PINNED 2026-12-24) |
| L5 · two stray spacing edits | yes | Both spacings are restored. |

## MEDIUM

### R2-M1 · The timed arm does not cover the index pattern this commit added (id 3)

**Where:** `tools/hooks/scratch-guard.test.sh@f2f181a5:1723`, over `tools/hooks/scratch-guard.js@72e07941:2861` (`ASSIGN_INNER`) and `:2862` (`ASSIGN_INDEX`).

**What is wrong:** the repair replaced a flat index with three nested repeated groups. That is the part of the pattern most exposed to runaway backtracking. The timed arm feeds four pieces: `[string]`, `['k']`, `.P` and `, $b`. Its only index piece is closed, flat and quoted, so the nested, unquoted index is never timed.

**Consequence:** a natural-looking later edit could hang the hook with every timed row green. The skeptic changed `[^\[\]'"]` to `[^\[\]'"]+` in a copy. All four pieces stayed fast. An unclosed `$a[` followed by a run of `x` took 3.8 ms at 20 characters, 69 ms at 24 and 245 ms at 26 (PINNED 2026-12-24), which is exponential.

The shipped pattern is not slow: it stayed linear on 5,000 repeats of ten other hostile shapes. By section 5 of the unit's spec, the pattern runs only for a role agent's PowerShell calls. The finding said every PowerShell call, which overstates the reach.

**Fix (judged SOUND by the skeptic):**

1. Add timed pieces: an unclosed index (`$a[` then `x` repeated), an unclosed nested one (`$a[` then `[x]` repeated), a nested index `[$b[0]]` and a quoted property `."k"`.
2. Give the node call a time limit, for example a child process with `timeout`. Without one the broken pattern hangs the suite and prints no FAIL.
3. Raise `FLOOR_ASSERTIONS` by the rows added.

The first and third pieces catch the edit above. The other two do not, and do no harm.

**Left-shift gate:** the rows above, run by the `scratch-guard self-test` leg. Stage them red by adding `+` after `[^\[\]'"]` in `ASSIGN_INNER`. Disposition `gate:scratch-guard self-test`.

### R2-M2 · The new count arm checks only the render used when no leg manifest is read (id 2)

**Where:** `tools/workflows/tier2-review.test.sh@06b353ba:3319` (the comment) to `:3322`, over `tools/workflows/tier2-review.template.js@2fc73287:4186` and `:4187`.

**What is wrong:** the repair corrected the handed count in two branches, one for a run that read a leg manifest and one for a run that did not. The new `bare` arm hands over no legs, so it renders only the second. Its comment says it goes red when the old count is restored in "the two synth-legs-line renders".

**Consequence:** a normal review reads a leg manifest, so its branch is the unchecked one. Putting `classSlugs.length` back at line 4186 alone would fail no assertion, and a real run would again state every class on file as handed. The shipped code is correct in both branches. The skeptic judged this from source and ran no suite.

**Fix (judged SOUND by the skeptic):** run the same assertion a second time with `legs: ['memory hygiene'], legCount: 1` in the probe's return. Assert `; 0 class slug(s) handed; 1 leg name(s) read from`, and raise `FLOOR_ASSERTIONS` by one. `runClasses` takes no legs today, so this second run needs its own probe stub. If R2-L1 is fixed in the same pass, both arms must want its new wording, `0 class slug(s) handed, 1 on file`.

**Left-shift gate:** that assertion, run by the `tier2-review self-test` leg. Stage it red by restoring `classSlugs.length` in the `synth-legs-line` branch alone and re-rendering. Disposition `class:observed-by-claim-no-arm-discharges`: that entry describes one behaviour rendered on two branches with an arm that reads one.

## LOW

### R2-L1 · The synthesis prompt states two class counts and explains neither (id 1)

**Where:** `tools/workflows/tier2-review.template.js@2fc73287:4186`, `:4187` and `:4196` · the wording at `tools/workflows/instructions.toml@1b5c8ffe:2163`, `:2165`, `:2174` and `:2196`.

**What is wrong:** the run-integrity line now counts only the slugs the checklist handed over. The slugs line of the same prompt still counts and lists those plus every bug class on file. With no checklist and N names on file, the prompt says `0 class slug(s) handed`, then `Class slugs (N): ...`. Two texts were left behind:

- The `class:` rule still limits that form to "a recurring class this run was handed".
- The `help` of `synth-legs-line` still calls the printed number the size of the list that dispositions are checked against.

Round 1's fix for L1 asked for both counts, and the on-file one was left out.

**Consequence:** the writer of a report is not told that the extra names are on file and legal for `class:`. The effect stops there. The rule also says the slug is "one of the class slugs below", the check accepts every listed name, and no code reads the count. No run is known to have gone wrong.

**Grade:** low, the skeptic's. The finder graded it medium because the whole disposition set could be refused, and that outcome is unproven.

**Fix (the finder's proposal was REJECTED; this is the skeptic's corrected fix):**

1. In `tools/playbook/templates/harness-prompt.template.md@539fd689:983` and `:990`, add `<!-- slot: filed -->` to both the `synth-legs-line` and `synth-legs-line-none` sections. An undeclared slot would print as a literal `{filed}`.
2. In `tools/workflows/instructions.toml`, make both units read `{slugs} class slug(s) handed, {filed} on file`, and correct the `help` of `synth-legs-line`.
3. Pass `filed: classesOnFile ? classesOnFile.length : 'unknown'` at both render sites in `tier2-review.template.js`.
4. Reword `synth-dispositions.p1` to "an instance of a recurring class this run was handed or one on file, `<slug>` being one of the class slugs below". Keep it within the block's 600-byte budget.
5. Re-render the template's message region with `render_playbook.py --render-scope messages`, then `tier2-review.js` with `check-protocol-parity.test.sh --render`.

**Left-shift gate:** change the `bare` SL3 arm to require `; 0 class slug(s) handed, 1 on file; ` and the new `class:` wording. Add an assertion that an incomplete list prints `unknown on file`. See both go red on the current render first. The `tier2-review self-test` leg runs them. Disposition `class:amendment-leaves-its-other-half-standing`.

review-shape kind=diff-review round=2 intensity=full at=synth raw=3 confirmed=3 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=2 low=1 agents=9 out-tokens=250049 trigger=opt-in shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=- count=0 state=-

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | seams | tools/workflows/tier2-review.template.js@2fc73287:4186 | medium | low | confirmed | Read at be3038dd91. Template lines 4186-4187 now pass handedSlugs.length to both synth-legs-line renders, while line 4196 still renders classSlugs.length and the full joined list. The synth-dispositions.p1 row still defines class: as 'a recurring class this run was handed, <slug> being one of the class slugs below'. With no checklist and N names on file, one prompt therefore says '0 class slug(s) handed' and then 'Class slugs (N): ...', and nothing says the extra names are on file. The SL3 `bare` arm (tools/workflows/tier2-review.test.sh@06b353ba:3321) asserts exactly that pair. The diff introduced the mismatch: at the base both numbers were classSlugs.length. Round 1's L1 fix, judged sound, asked for both counts, so L1 is only half closed. This is a defect in the fix, not a re-raise of L1. The help text 'their sizes show whether the check had anything to work with' is also no longer true of the printed number. It is low, not medium, because the claimed refusal of the whole set is unproven. p1 still says the slug is 'one of the class slugs below', p2 limits new: to 'a recurring class no slug below names', and checkDisposition accepts class: for every listed name. So the prompt still points to class: for an on-file name, no code reads the count, and the finder saw no run go wrong. It should not stop the push. The proposed fix is unsound as written because it adds a {filed} value without declaring the slot. The slots are declared in tools/playbook/templates/harness-prompt.template.md:983-994, which the fix never names, and renderSlots (template line 1462) replaces only declared names, so the prompt would print a literal '{filed}'. It also leaves the false help text it cites. The rewording itself fits the byte budgets: p1 is 571 of 600 bytes and the longer legs line is 149 of 200. | unsound | - | class:amendment-leaves-its-other-half-standing |
| 2 | verification | tools/workflows/tier2-review.test.sh@06b353ba:3319 | medium | medium | confirmed | Read at be3038dd. The diff changes `slugs:` to `handedSlugs.length` in both branches of the `legs ?` ternary (tools/workflows/tier2-review.template.js@2fc73287:4186 and 4187). The new `bare` arm (tools/workflows/tier2-review.test.sh@06b353ba:3320-3322) goes through `runClasses`, whose probe is `buildProbe()` plus `classes` and `classCount` only. `buildProbe` (line 742) carries no `legs`, so only `synth-legs-line-none` at 4187 renders. A grep of tools/ and .claude/ finds `class slug(s) handed` asserted in that one arm alone. The arms that do supply a whole leg list (r6 at 3216 and `whole` at 3287) check the `Class` slugs line, the `Leg` names and the dispositions, never the handed count. Restoring `classSlugs.length` at 4186 alone would therefore fail no assertion, although the comment at 3319 names both renders as the RED case. This diff introduced the arm and its comment. The shipped code is correct in both branches, so the effect is contained to a test gap and it should not stop the push. I judged this from source and ran no suite. The fix is sound: DIFF has no checklist, so with one leg and legCount 1 the prompt reads `; 0 class slug(s) handed; 1 leg name(s) read from`, which matches the text in tools/workflows/instructions.toml@1b5c8ffe:2163. With the existing arm, both branches are then covered. `runClasses` takes no legs today, so the second run needs its own probe stub, as the fix's wording allows. | sound | - | class:observed-by-claim-no-arm-discharges |
| 3 | verification | tools/hooks/scratch-guard.test.sh@f2f181a5:1720 | medium | medium | confirmed | Reproduced by loading the ASSIGN_* constants of scratch-guard.js at be3038dd91. The timed arm (tools/hooks/scratch-guard.test.sh@f2f181a5:1720-1733) has four pieces: `[string]`, `['k']`, `.P` and `, $b`. Its only index piece is closed, flat and quoted, so the nested, bare-character index this commit added is never timed. With `[^\[\]'"]` changed to `[^\[\]'"]+` in ASSIGN_INNER, all four pieces stayed under 0.2 ms on the pattern, and the five matching forms I tried in part were not needed to show the gap. On the same mutant, an unclosed `$a[` plus x took 3.8 ms at 20 characters, 17 ms at 22, 69 ms at 24 and 245 ms at 26, which is exponential. The shipped pattern took about 0 ms on those inputs and stayed linear on 5,000 repeats of ten other hostile shapes, so nothing shipped is slow. The base had a flat `\[[^\]]*\]` index, so this diff introduced the gap. The arm's comment says a piece not in the list is not checked; that discloses the limit but does not cover the new construct. One overstatement: spec section 5 says the pattern runs only for a role agent's PowerShell calls, not for every PowerShell call. The effect is limited to a missed later regression, and it should not stop the push. Fix: at 5,000 repeats, the unclosed `$a[xxx` piece and the `[$b[0]]` piece both ran past a 5 s limit on the mutant and took 0.4 and 1.2 ms on the shipped pattern, so they turn the arm red. The `[x]` and `."k"` pieces do not catch this mutant but do no harm. The proposed time limit is needed, because the mutant hangs instead of printing a time. All three bracket depths share ASSIGN_INNER, so these pieces cover the index construct as a class. | sound | - | gate:scratch-guard self-test |
