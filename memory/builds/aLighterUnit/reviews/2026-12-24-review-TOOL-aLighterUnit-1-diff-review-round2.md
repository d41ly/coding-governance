**Serves:** diff-review TOOL-aLighterUnit-1 TOOL-aLighterUnit-2 TOOL-aLighterUnit-3 TOOL-aLighterUnit-4
**Caused-by:** TOOL-aLighterUnit-1

# Diff review, round 2: the fix pass of aLighterUnit

Tier-2 · 2026-12-24 · adversarial fan through `tier2-review.js`: 5 finder lenses (`gov-reviewer`), 4 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`).

The range holds the pass that repaired round 1's findings, its records commit, and one later red fix. Round 1 is `2026-12-23-review-TOOL-aLighterUnit-1-diff-review-round1.md`, beside this file. The code is already merged into local `main` and waits for a push.

Line refs are pinned to blobs at the reviewed sha `110d0aad`. Item numbers such as H1 and M2 are this report's own, and round 1's are written `round 1 H1`.

**Reviewed range:** `a3a472d27499097788fd9fe549b0b2507c3343a4...110d0aad55980eae76adb2ce08914d3a2861c60e`. **ROUND 2.**

## Verdict: CLEAN WITH FIXES

**One item should stop the push: H1.** The repair of round 1 M3 lets a builder's own words retire a unit that exists to close a review blocker. The guide that orders it forbids exactly that 50 lines further down. (PINNED 2026-12-24)

No confirmed finding is a blocker. The other eight items do not need to stop the push:

- M3 is the one worth fixing in the same pass as H1. A deferred unit still stops an attended build, loudly and with a way round it.
- M1 and M2 cost a wasted audit, and only in builds that declare a spec audit.
- M4, M5, M6 and L2 are missing tests over behaviour that is right today.
- L1 is a gap in wording.

## Is each round 1 item closed?

"No finding" means that no confirmed finding of this round is against the repair. It is not a separate check of that item.

| round 1 item | state after the fix pass |
|---|---|
| H1, a deferred unit holds back later units | partly closed: attended mode still stops on the deferred unit (M3), and the new argument's refusals are untested (L2) |
| M1, the builder role's claim about the hook | no finding |
| M2, the order to call the harness again | partly closed: nothing covers the case where no unit is due (M1), and the round can clash with another order (M2) |
| M3, an untyped builder's drop stops the run | closed for an ordinary unit; the repair opened H1 here, and its routing texts are unpinned (M4) |
| M4, two orders that cannot both be obeyed | text repaired, no test (M5) |
| M5, texts with the old closing rule | no finding; the sites other sessions own are in the ask `TOOL-aLighterUnit-5` |
| M6, the build Skill never closes the last unit | text repaired, no test (M6) |
| M7, M8, L1, L2, L3, L4 | no finding |

No confirmed finding is against the later red fix, `110d0aad55`.

## Review shape

Intensity **full** · raw **16** · confirmed **13** · refuted **2** · merged **1** · unverified **0** (0 uncertain) · precision **0.88**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 3 | 2 | 0 | 1 | 0 | 0 | 1.00 |
| seams | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 4 | 2 | 2 | 0 | 0 | 0 | 0.50 |

The 13 confirmed findings form **9 items**. Ids 1, 5 and 15 are one defect, as are ids 2 and 6, and ids 4 and 7.

Adjudicated, by item: **0 BLOCKER · 1 HIGH · 6 MEDIUM · 2 LOW** (9 items).
Adjudicated, by raw confirmed finding: **0 BLOCKER · 2 HIGH · 9 MEDIUM · 2 LOW** (13 findings).

Every finding keeps its binding grade.

### Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 4/4 returned, 0 DIED.
- Verdict hygiene: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 1 duplicate refutation counted as a merged confirmation (id 3, a duplicate of id 2), 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 11 judged sound, 1 judged UNSOUND (id 13), 1 judged INSTANCE-ONLY, curing the cited instance and leaving its class standing (id 4), 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 3 RE-GRADED by the skeptic (id 5 medium to high, id 12 low to medium, id 13 high to medium).
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: 5 spec documents supplied as `specs`, beside the range's commit messages.
- Checklist: 75 items, acquired by the harness from `--for-diff` over the range, each assigned to exactly one of 5 lenses: security 15, correctness 15, seams 15, verification 15, intent 15.
- By design: the caller's byDesign.
- Shown to synthesis: 2 refuted findings (ids 14 and 16) and 0 same-address pairs. Neither describes the same defect as a confirmed finding, so no twin is flagged.
- Dispositions: unclassed is `refuse`. 75 class slugs were handed, and 258 leg names were read from `tools/gate-legs.json`.

No lens or batch died, and no verdict was demoted or discarded.

## HIGH

### H1. A builder's own words can retire a unit that closes a review blocker (ids 1, 5, 15)

**Should stop the push.**

- **Where:** `tools/unattended/VERBS.template.md@11f5fe59:1570`. Two other texts carry the same route: step 6 of the build Skill at `tools/roles/SKILL.template.md@e0b37a0a:169`, and the untyped builder's prompt at `tools/workflows/instructions.toml@17b23cad:4636`.
- **What is wrong:** when a builder commits nothing and its `why` opens `WONTDO:`, the guide now orders the main loop to set the spec to WONTDO, record `--rescope --act retire`, go on, and never dispatch the unit again. It makes no exception. The same guide, at `:1621`, says a promoted finding is never RETIRED, because a promoted unit set to WONTDO `would satisfy both the promotion count and build-complete`.
- **How it is reached:** the prompt offers `WONTDO:` to every untyped builder, whatever its unit is for. Builders are untyped where the roles kit is not installed. Before this fix pass, such a return stopped the loop.
- **Consequence, a promoted unit:** a unit added to close a review BLOCKER is dropped on its builder's word, and the build can close with the blocker unrepaired. The `retire` arm in `tools/unattended/unattended.sh@ad830ba9` checks only that the id is in the roster or is a filed `unit` ask. The one backstop, at `tools/unattended/check-unattended.sh@1ae19700:1333`, calls itself a LOWER BOUND under the shipped default: one surviving id per review subject, and not one per blocker. With two promoted blockers and one dropped, it can stay green.
- **Consequence, a unit reopened for a fix pass:** the unit is marked WONTDO while its code stays in the tree and the review's findings stay unrepaired. No count covers that case.
- **Grades:** ids 1 and 5 are high, because the consequence is a confirmed finding silently dropped, on a narrow path. Id 15 keeps its medium: its skeptic weighed that the retire row is shown to the owner at wrap-up, and judged that it need not stop the push alone. This report follows ids 1 and 5 on the push.
- **Fix** (judged SOUND for each id; id 1's is the widest and is the one to apply):
  1. In the guide's bullet, limit the route to a unit that is neither promoted from a review finding, nor added for a closing-review BLOCKER, nor reopened for a fix pass. For those, `WONTDO:` falls under `Any other committed:false stops the loop`.
  2. Put the same exclusion in step 6 of the build Skill, where the return goes to the owner.
  3. Put it in the `close-untyped` text of `instructions.toml`, then render all three.
  4. Optional: have `--rescope --act retire` refuse a unit that this run's own `rescope · item add` row added after a review exit. See it red on a fixture with two promoted blockers and one retired.
- **Left-shift gate:** extend the `LU4 M3` arm of `unattended-build self-test` to want the exception beside the `WONTDO:` opening in each text. If step 4 is built, its fixture is the stronger gate.

## MEDIUM

### M1. When no held unit is due, the ordered call audits the whole roster again (ids 2, 6)

Does not stop the push.

- **Where:** `tools/workflows/unattended-build.template.js@bcc1c5c8:1418` (`laterAction`) and `:2220`, where an empty list is read. The same order stands in `tools/unattended/VERBS.template.md@11f5fe59:1483`, `help/parallel-passes.md@e1876e8e:97` and `tools/workflows/README.md@0af09f72:376`.
- **What is wrong:** under a declared spec audit, the text orders a fresh call each time a unit is dispatched or becomes terminal, with `auditIds` naming the held units that are now due. It does not say what to do when none is due. The list is then empty, and the harness reads an empty `auditIds` as no scope at all.
- **Example:** three units are ordered 1, 2, 3, and unit 2 has its spec. When unit 1 closes, unit 3 still waits for unit 2, so nothing is due. The caller obeys and passes a new round with `auditIds: []`. Id 6 ran the harness's own function on such a roster and saw that nothing was due.
- **Consequence:** every specced unit is audited again, closed ones included. This is the wasted audit round 1 M2 described. It is now silent, because the new round number removes the driver refusal that used to expose it. In a declared chain it also spends a round of the chain's ceiling. No wrong code ships.
- **Fix** (judged SOUND for both ids):
  1. In all four texts, order the call only when at least one unit of `later` has become due, and never with an empty `auditIds`. Then render.
  2. Have the harness refuse, by name and before any agent, a call with `specAudit`, a `round` above 1, no `subjectRound`, no `subjects`, and an absent or empty `auditIds`. This is id 6's rule. Id 2's, a refusal of any present but empty list, does not catch the absent one.
- **Left-shift gate:** an LU2 row in `unattended-build self-test` that passes `"round":2,"auditIds":[]` with `specAudit` and expects the refusal. It is red on today's file.

### M2. Two orders in one hand-out can send two audits to the same round (ids 4, 7)

Does not stop the push.

- **Where:** `tools/workflows/unattended-build.template.js@bcc1c5c8:1422` (`laterAction`), against `:3753` (the audit of promoted units) and `:3175` (`renderChainRoute`, the CONTINUE order).
- **What is wrong:** the new text for held units says to take the next round no call of this build has used. The other two orders still print a fixed `roundNo + 1`. An audit's subject is named from its round, so two calls that take one round share one subject. Round 1's fix asked for a round after the promoted units' round, and that half was left out.
- **Example:** an audit at round 1 promotes unit 4 while unit 3 is held. The hand-out says to audit unit 4 at round 2 and lets other units be dispatched first. One is dispatched, so the call for unit 3 takes round 2. The call for unit 4 then goes to round 2 as well.
- **Consequence:** a whole audit runs, then the driver refuses the finished subject and the harness throws. The message at `:2754` prescribes what the caller already did and never says to pick a higher round. If the shared subject is still open, the count is recorded as the next round of an unrelated subject. The run can recover.
- **Fix** (id 4's proposal was judged INSTANCE-ONLY, and this is the skeptic's class-level fix):
  1. Give every order that opens a fresh audit subject one rule: the next round no call of this build has used, at least `roundNo + 1`. Apply it to the promoted-units action, the CONTINUE order in `renderChainRoute`, and `laterAction`.
  2. Where `promotedIds` is not empty, have `laterAction` say that the held units' call comes after the promoted units' call.
  3. State the rule in the verbs guide at the `--chain-verdict` CONTINUE text (`:526`), the DUE paragraph, and the `re-invoke the harness at round N+1` text. State it in `help/spec-audit.md@bf4edefb:163` too, then render.
  4. Leave the CONVERGING fold re-invoke (`:2926`) as it is, because it keeps its own `subjectRound`.
- **From id 7** (judged SOUND): also have the throw at `:2754` say that the round itself may be taken, and that a higher unused one is the remedy. Update the suite rows that pin the literal `round: 2`.
- **What id 4's own proposal covers:** the promoted sentence and one guide text. It cures the cited instance alone, because it leaves out the CONTINUE order.
- **Left-shift gate:** LU2 rows in `unattended-build self-test` with a held unit beside a promoted one, under `promote-all` and under `by-nature`.

### M3. In attended mode, a deferred unit still stops the build or is handed out (id 13)

Does not have to stop the push. Fix it in the same pass as H1 if one is made.

- **Where:** `tools/workflows/unattended-build.template.js@bcc1c5c8:3627`, the attended grading loop.
- **What is wrong:** round 1 H1 is repaired only in the function that decides which units are held. The attended loop and both roster renders never read `deferred`. The build Skill tells attended callers to pass it, and says at `tools/roles/SKILL.template.md@e0b37a0a:134` that such units `hold back no unit whose parents come from order`. In attended mode that is false.
- **Seen:** the finder and the skeptic each ran the harness, attended, with unit 1 done, unit 2 deferred and unit 3 with no spec. With unit 2 graded FORKED or THIN, the spec agents ran and then the harness threw `attended mode refuses A-tBFix-2`. With unit 2 READY, the roster came back as units 2 and 3, with an order to dispatch both.
- **Consequence:** an open fork is an ordinary reason to defer a unit, and that unit still blocks every later one. The stop is loud and an owner is present. Leaving the deferred unit out of `units` gets past it.
- **Grade:** medium. The finder said high. The skeptic lowered it because no wrong result ships and the hosted loop picks its units through `next.py`, which documents deferred units as set aside.
- **Fix** (the finder's proposal was REJECTED, and this is the skeptic's corrected fix):
  1. Leave `deferred` ids out of `buildUnits`, as `skippedDone` is, before the attended loop and both roster renders. Return them as `setAside` on every exit. Keep them in `allUnits` for the placement check.
  2. In the empty-roster return, make the log, the note, the `chainRecord` stop clause and the comment about `later` depend on `setAside` and `later`. Say that every unit is terminal only when both are empty. Otherwise name the units set aside and the units held.
  3. Render the harness.
- **Left-shift gate:** LU2 rows in `unattended-build self-test`, attended, with unit 2 deferred at FORKED, THIN and READY. Each wants no throw and a roster of unit 3 alone. One more row, with every other unit done, wants a note that names the deferred unit.

### M4. No test reads the texts that act on `WONTDO:` (id 9)

Does not stop the push.

- **Where:** `tools/workflows/unattended-build.test.sh@7b1c2229:3652`.
- **What is wrong:** the one new row reads the builder's prompt for the opening. Its comment says the verbs guide and the build Skill route on that opening, but no test reads either of them. They are `tools/unattended/VERBS.template.md@11f5fe59:1570` and `tools/roles/SKILL.template.md@e0b37a0a:169`.
- **Consequence:** if either routing sentence is deleted or its token changes, every suite stays green. A dropped unit then stops the run again, which is round 1 M3. The three texts agree today.
- **Fix** (judged SOUND): beside this row, add one row per consumer that wants the literal `WONTDO:` in the guide's template and in the Skill's template. The row `FF2 AC6` at `:3561` already reads the rendered Skill this way. Raise `FLOOR_ASSERTIONS` by two. See each red with its sentence deleted from a scratch copy.
- **Left-shift gate:** those two rows, in the leg `unattended-build self-test`. H1's fix edits the same sentences, so its rows can sit beside these.

### M5. No test holds the repaired status-word sentence of the untyped prompt (id 10)

Does not stop the push.

- **Where:** `tools/workflows/unattended-build.test.sh@7b1c2229:3646`. The sentence is at `tools/workflows/instructions.toml@17b23cad:4636`.
- **What is wrong:** the prompt now bans only the status word and adds `A rev bump for a divergence is still yours`. No row reads either phrase, and the retired wording passes every `LU4 AC5` row. Round 1 M4 asked for this row, and deviation 19 does not record leaving it out.
- **Consequence:** the old wording could return with the suite green. The prompt would again order a rev bump and forbid touching the header that holds the rev. A builder that obeys the ban changes a spec without moving its rev. The text is right today.
- **Fix** (judged SOUND): for `childU` and `childA`, add a `has` row for `A rev bump for a divergence is still yours` and a `hasnt_` row for `Leave this unit's status header alone`. Raise `FLOOR_ASSERTIONS` by four. See them red with the `close-untyped` text of `a3a472d274`.
- **Left-shift gate:** those four rows, in the leg `unattended-build self-test`.

### M6. No test holds the build Skill's order to close a unit (id 12)

Does not stop the push.

- **Where:** `tools/roles/SKILL.template.md@e0b37a0a:161` (step 5) and `:182` (after a fix pass).
- **What is wrong:** both sentences are new, and no test reads either. The roles suite compares the rendered Skill with its template, so both can lose the order together. Round 1 M6 asked for this row.
- **Consequence:** a later edit can drop the order with every leg green. The last unit of an attended build, or a unit reopened by a fix pass, then stays INPROGRESS and the build stays listed as live. Both sentences are right today.
- **Grade:** medium. The finder said low. The skeptic raised it to match ids 9 and 10, which are the same kind of gap.
- **Fix** (judged SOUND): in `tools/roles/adopt-roles.test.sh`, over the Skill it renders into its fixture, assert two things. Step 5 of `Hosted build` holds `set the returned unit's spec to CLOSED`, and `Hosted closing review and bar` holds `close that unit again`. See each red with its sentence removed from the fixture's template.
- **Left-shift gate:** those two assertions, in the leg `roles adopter self-test`.

## LOW

### L1. No text says which commit carries a direct spawn's framed prompt (id 8)

Does not stop the push.

- **Where:** `tools/unattended/VERBS.template.md@11f5fe59:1582` and `tools/roles/SKILL.template.md@e0b37a0a:143`.
- **What is wrong:** both texts put the next unit's prompt files in the records commit. Both then say that a direct spawn's framed prompt is cut after that commit. Neither says which commit takes it.
- **Consequence:** the prompt file stays untracked while its agent runs. `pass-tree.sh --merge` refuses a tree with untracked files (`tools/unattended/pass-tree.sh@9db328f6:258`), so a main loop can meet a refusal the guide does not explain. The refusal is loud and says how to clear it.
- **Fix** (judged SOUND): in both templates, change the list to `prompt files, a direct spawn's framed prompt aside`. Add that the framed prompt goes in the next records commit, or in a `Pass: none` commit of its own before the next `pass-tree.sh --merge`. Render both copies.
- **Left-shift gate:** none proposed by a finder or a skeptic. A row in `unattended-build self-test` that wants the exception in both templates would hold the wording.

### L2. The refusals of the new `deferred` argument are untested (id 11)

Does not stop the push.

- **Where:** `tools/workflows/unattended-build.test.sh@7b1c2229:4548`. The check is at `tools/workflows/unattended-build.template.js@bcc1c5c8:1378`.
- **What is wrong:** the harness refuses a `deferred` that is not a list, or that names an id the roster lacks. The suite passes `deferred` twice, both times as a valid list, so neither refusal is triggered.
- **Consequence:** if `deferred` were dropped from that check, the suite would stay green. A string would then match by substring, so `"A-tBFix-12"` would also set aside `A-tBFix-1` and release a unit whose parent has not started. A mistyped id would be ignored. The refusal works today.
- **Fix** (judged SOUND): add two rows beside the `inFlight` pair. `"deferred":"A-tBFix-1"` expects `must be an array of unit ids`, and `"deferred":["A-tBFix-9"]` expects `names A-tBFix-9, which units does not carry`, each in the exact text the loop prints. Raise `FLOOR_ASSERTIONS` to match. See them red with the entry removed.
- **Left-shift gate:** those two rows, in the leg `unattended-build self-test`.

review-shape kind=diff-review round=2 intensity=full at=synth raw=16 confirmed=13 refuted=2 merged=1 unverified=0 blocker=0 high=2 medium=9 low=2 agents=10 out-tokens=99816 trigger=opt-in shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=- count=2 state=-

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/unattended/VERBS.template.md:1570 | high | high | confirmed | Read at 110d0aad. The bullet at VERBS.template.md:1570-1573 is new in this diff and has no exception. It orders WONTDO, `--rescope --act retire`, go on, and never dispatch again. Lines 1621-1624 of the same guide say a promoted finding is never RETIRED, because a WONTDO flip would satisfy the promotion count and build-complete. The build Skill's step 6 has the same unqualified route, and `close-untyped` offers the `WONTDO:` opening to every untyped builder, fix passes included. In unattended.sh the retire arm checks only that the id is in the roster or is a filed `unit` ask. The `--dispatch` edge check (line 20990) skips a CLOSED or WONTDO producer. At the base this return fell under 'any other committed:false stops the loop', so the diff opened the path. The backstop is only partial. check-unattended.sh counts non-WONTDO new ids and, where DISPOSITION_CUTOFF grades the record, demands one per blocker. The shipped default and conf example leave that cutoff blank, which gives the one-per-subject LOWER BOUND the finding quotes. That count also says nothing about a built unit reopened for a fix pass, whose repairs below a blocker would be dropped. I grade it high and not blocker: it needs an untyped builder that returns WONTDO on a promoted or reopened unit, which is narrow. The consequence there is a confirmed finding silently dropped, so it should be fixed before the push. The fix puts the exclusion in all three texts that carry the route. | sound | - | class:amendment-leaves-its-other-half-standing |
| 2 | security | tools/workflows/unattended-build.template.js@bcc1c5c8:1422 | medium | medium | confirmed | `laterAction` (template 1418-1423) orders a fresh call 'each time a unit is dispatched or becomes terminal', with `auditIds` set to the due units of `later`, and gives no condition for when none is due. With orders 1, 2, 3 and unit 2 already specced, unit 1 becoming terminal leaves only unit 3, still waiting for unit 2, so the obedient list is empty. The TYPED row at 916 accepts any array. The checks at 1064 and 1407 pass on an empty list. Line 2220 then falls back to all of `ordered`, which still holds DONE units because only `later` ids are removed. The new unused round gives a fresh subject, so the driver's terminal refusal does not fire. The base text named no round or auditIds, so this silent form comes from the diff. VERBS, help/parallel-passes.md and the workflows README carry the same unconditional order. The effect is contained: a wasted audit that may dispose against finished specs, with no wrong code shipped. It need not stop the push. The fix is sound: it corrects all four texts and refuses the empty list. The CONVERGING return does carry an `auditIds` field that can be `[]`, but its `nextAction` names that argument only when it is non-empty, so a caller following the order is not refused. | sound | - | class:vacuous-any-over-an-empty-input |
| 3 | correctness | tools/workflows/unattended-build.template.js@bcc1c5c8:1418 | medium | - | refuted | duplicate of id=2. It names the same `laterAction` order, the same empty `auditIds` falling back to the whole roster at line 2220, the same three-unit scenario and the same fix. The defect itself is real, as observed under id 2. | sound | amendment-leaves-its-other-half-standing | - |
| 4 | correctness | tools/workflows/unattended-build.template.js@bcc1c5c8:1422 | medium | medium | confirmed | The promoted-units `nextAction` (template 3751-3755) fixes `round: roundNo + 1` and lets every other roster unit be dispatched. `laterAction` is then appended to it at line 3940 and says to use 'the next round no call of this build has used'. Until the promoted call is made, that is also `roundNo + 1`. The text requires the promoted audit only before a promoted unit is dispatched, so another unit can be dispatched first and the held unit's call can take that round. Both calls omit `subjectRound`, so both key the subject `<slug>-spec-set-r<N>`. The second one runs its audit and then hits the `terminalSubject` throw at 2752. Round 1's M2 fix asked for a round that 'comes after the promoted units' round where `promotedIds` is not empty', and `laterAction` leaves that out. The base text named no round, so the collision is new in this diff. The effect is contained: the throw is loud and the run can recover, at the cost of one wasted audit. It need not stop the push. The proposed fix covers the promoted sentence and the verbs guide's N+1 text. It does not name `renderChainRoute`, whose CONTINUE order also hard-codes `roundNo + 1` and collides the same way once held-unit calls have used later rounds. | instance | - | class:two-answers-to-one-question |
| 5 | correctness | tools/unattended/VERBS.template.md:1570 | medium | high | confirmed | The new sentence at VERBS.template.md:1570-1573 is new in this diff. It orders status WONTDO plus `--rescope --act retire` for any `WONTDO:` return, with no exception. The same guide at :1621-1623 says a promoted finding is never RETIRED, because a promoted unit flipped to WONTDO satisfies both the promotion count and `build-complete`. I read `verb_rescope`: its retire arm checks only that the id is in the units region or is a filed `unit` ask, so nothing refuses a promoted unit. The return is reachable: `close-untyped` (tools/workflows/instructions.toml@17b23cad:4636) tells every untyped builder to open `why` with `WONTDO:`, whatever kind of unit it builds. At the base the same return fell under `Any other committed:false stops the loop`. The path is narrow (no roles kit, and a builder that judges a promoted unit should be dropped), but the consequence is a BLOCKER left unrepaired under a passing `build-complete`, which the rubric grades high. This sentence should be settled before the push. The fix restores the stop for exactly the units the guide protects, in both texts that carry the route. | sound | amendment-leaves-its-other-half-standing | class:amendment-leaves-its-other-half-standing |
| 6 | seams | tools/workflows/unattended-build.template.js@bcc1c5c8:1418 | medium | medium | confirmed | I ran `deriveLaterUnits` cut from the template at 110d0aad with U1 and U2 specced and U1 started. It returned U3 waiting for U2, and U4 waiting for U2 and U3, so nothing is due at U1's terminal event. `laterAction` (:1418-1423) still orders a fresh call `each time a unit is dispatched or becomes terminal`, with `auditIds` the units that are due, which is an empty list here. The TYPED row accepts any array, and `auditUnits` is `auditIds.length ? filter : ordered`, so an empty list audits the whole specced roster, terminal units included. No refusal covers `round` above 1 with an empty `auditIds`. The fresh round gives a fresh subject, so the driver no longer refuses either. The verbs guide and help/parallel-passes.md give the same unconditional order. The effect is a wasted audit in builds that declare one, and no wrong code ships, so it need not stop the push. The proposed refusal breaks no caller I found: the promoted and chain routes name ids, fold re-invokes carry `subjectRound`, and the suite's audited calls above round 1 carry `auditIds`, `subjectRound` or `subjects`. | sound | - | class:vacuous-any-over-an-empty-input |
| 7 | seams | tools/workflows/unattended-build.template.js@bcc1c5c8:1422 | medium | medium | confirmed | The subject is `slug + '-spec-set-r' + subjectRound`, and `subjectRound` defaults to `roundNo` (:948-949). The diff made `laterAction` take `the next round no call of this build has used`, while the promoted-units action (:3753) and `renderChainRoute` (:3175) still print the literal `roundNo + 1`. Both orders can stand in one hand-out, because `laterAction` is appended to `nextAction` at :3940. A later-unit call made after a non-promoted unit is dispatched can therefore take round 2 before the promoted audit, which is also told `round: 2`. The second call then lands on a used subject. If that subject is terminal, the throw at :2752-2760 prescribes `auditIds` with no `subjectRound`, which the caller already passed, and never mentions a higher round. The effect is one wasted audit and a misleading remedy, or a count recorded on another subject. It is contained and need not stop the push. The `roundNo + 1` at :2926 is correct as it stands, because a fold re-invoke keeps its own `subjectRound`, so the fix covers every order that opens a fresh subject. | sound | - | class:two-answers-to-one-question |
| 8 | seams | tools/unattended/VERBS.template.md:1582 | low | low | confirmed | VERBS.template.md lists the next unit's `prompt files` in the records commit. The sentence this diff added says a direct spawn's framed prompt is cut after that commit, `never before it`. SKILL.template.md step 1 carries the same pair. No text in either file says which commit carries the framed prompt. The prompt lives under the build's `prompts/`, `git check-ignore` reports no ignore rule for it, and `cmd_merge_tree` in pass-tree.sh refuses a tree with untracked files. The effect is small: the guide already orders the next records commit before the next `--merge`, and the refusal itself says to commit or remove what git status lists. It is a wording gap with a loud, self-explaining recovery, and no reason to stop the push. The fix names the exception and the commit in both templates. | sound | - | class:amendment-leaves-its-other-half-standing |
| 9 | verification | tools/workflows/unattended-build.test.sh@7b1c2229:3652 | medium | medium | confirmed | I re-ran the grep at 110d0aad55. In the test files `WONTDO:` appears only at tools/workflows/unattended-build.test.sh@7b1c2229:3652 and in an unrelated comment at tools/unattended/unattended.test.sh@2d27fe17:16362. Row 3652 reads only `$childU`, the untyped builder's prompt. Its comment calls the opening the one `the verbs guide and the build Skill route on`, but neither consumer is read. The consumers are VERBS.template.md:1570 and tools/roles/SKILL.template.md:169. In both, the next branch stops on any other committed:false, so losing the token restores the halt M3 described. Round 1's M3 gate asked for a pin so that the prompt and the routing texts cannot drift apart. The three texts agree today, so only the check is missing. This should not stop the push. The fix covers both consumers, and the suite already reads the verbs template (line 832) and the build Skill (line 3561). | sound | a-grep-for-a-word-is-a-presence-probe | class:comment-claims-a-check-the-case-does-not-run |
| 10 | verification | tools/workflows/unattended-build.test.sh@7b1c2229:3646 | medium | medium | confirmed | `A rev bump for a divergence` appears only in tools/workflows/instructions.toml@17b23cad:4636 and its render at tools/workflows/unattended-unit.js@d0a249c9:202, and no test reads it. The LU4 AC5 rows want `the main loop sets it to CLOSED` and refuse three other phrases. The base text, `Leave this unit's status header alone: the main loop sets it to CLOSED in its next records commit...`, satisfies all of them. The M3 row wants only the WONTDO clause, so it would not catch the status-header wording coming back alone. Round 1's M4 gate named exactly this row, and deviation 19 does not record leaving it out. The prompt is right today, so this should not stop the push. childU and childA are the two untyped modes, and both take the close-untyped branch, so the four proposed rows cover the class and go red on the old text. | sound | - | class:rule-stated-with-no-check-that-fails |
| 11 | verification | tools/workflows/unattended-build.test.sh@7b1c2229:4548 | low | low | confirmed | The suite passes `deferred` as an argument at lines 4520 and 4522 only, both times as a valid list. The check_refused_lu2 rows cover inFlight, parents, cycles and auditIds. In the template, the validation loop lists `deferred` as its own entry. Without that entry the value goes straight to `setAside.indexOf(id) === -1`, which matches substrings on a string and ignores a stray id. No row would go red. The effect is small, because the loop body is shared and the inFlight rows exercise it, so only the list entry is unchecked. The refusal works today, so this should not stop the push. The two proposed rows match the messages the loop builds. | sound | - | class:filter-term-no-fixture-reaches |
| 12 | verification | tools/roles/SKILL.template.md:161 | low | medium | confirmed | SKILL.template.md:161 holds `set the returned unit's spec to CLOSED` and line 182 holds `close that unit again as step 5 of the build says`. A grep for CLOSED over the .py, .sh and .js files of tools/roles returns nothing. Neither sentence appears in any test in the tree. The adopt-roles arms that read the rendered Skill check harness citations, placeholders and the ATTENDED bullet, not this order. Round 1's M6 gate asked for this row in the roles render self-test, and it was not added. Dropping either sentence from the template and re-rendering would stay green and bring M6 back. Both sentences are correct today, so this should not stop the push. I grade it medium, like ids 9 and 10, because it is the same kind of gap: an order to agents that nothing pins. Each proposed literal sits on one line of the template, so the greps work, and arm 18 already uses this pattern. | sound | - | class:rule-stated-with-no-check-that-fails |
| 13 | intent | tools/workflows/unattended-build.template.js@bcc1c5c8:3627:3627 | high | medium | confirmed | I ran the rendered harness at 110d0aad55 under my own stub: attended, `deferred` [unit 2], unit 1 DONE, unit 3 MISSING. With unit 2 FORKED or THIN, the spec writer ran and then it threw `attended mode refuses A-tBFix-2`. With unit 2 READY, the roster came back as units 2 and 3. In the source, `deferred` is read only by the argument check and `deriveLaterUnits`; `buildUnits`, the attended loop and both roster renders ignore it. The base render throws the same way, so the refusal itself is old. This diff added the `deferred` input and the Skill sentence that such units `hold back no unit whose parents come from order`, and in attended mode that is false, so this is a defect in the H1 repair and not a re-raise. I grade it medium. The stop is loud, an owner is present, and the same call with the unit left out of `units` returned a roster of unit 3 alone. The READY half is weaker still, because the hosted build loop picks units through next.py, whose position engine documents DEFERRED units as set aside. It is worth fixing before the push, but no wrong result ships. The proposed fix is unsound as written. When only deferred units remain, `buildUnits` becomes empty and the early return reports `every unit is already terminal`, which would be false. It could also return with `later` non-empty where a unit names the deferred one in `parents`, against that branch's own comment. | unsound | - | class:invariant-held-on-one-admission-path |
| 14 | intent | tools/unattended/VERBS.template.md@11f5fe59:1646:1646 | medium | - | refuted | Pre-existing, so out of this round's scope. The sentence `Set that unit back to INPROGRESS and dispatch it with a brief naming each finding` stands word for word at the base a3a472d274 (VERBS.template.md:1636-1637), as does the `A unit takes two commits, fix passes aside` bullet (:1568). The diff's hunks in VERBS.template.md and BUILD-METHOD.template.md touch neither that passage nor the FIX PASS paragraph. The builder's order not to set CLOSED also predates this diff: the base text of close-untyped already says the main loop sets it. Round 1's M6 names only the build Skill as its site, and its prescribed fix covers the Skill alone, which this diff applied in step 5 and in the fix-pass clause. So the repair neither introduced this gap nor made it reachable. The gap in the unattended text is real and could be filed as an ask. | sound | - | - |
| 15 | intent | tools/unattended/VERBS.template.md@11f5fe59:1570:1570 | medium | medium | confirmed | The diff adds the VERBS paragraph at :1570-1573 that orders, for any `why` opening `WONTDO:`, status WONTDO, `--rescope --act retire` and going on to the next unit. It makes no exception for a promoted unit. The same file at :1621-1623 says a promoted finding is never RETIRED, because a promoted unit flipped to WONTDO `would satisfy both the promotion count and build-complete`. `doc.build-method#m4-the-spec-audit-owed-only-where-the-build-or-its-project-declares-it` also says none is retired. Skill step 6 carries the same unqualified order. At the base, an untyped builder's return of this kind fell under `Any other committed:false stops the loop`, so this repair opened the path. It needs an install without the roles kit and a builder that wants to drop a promoted unit. The retire row is shown to the owner at wrap-up, so the effect is contained. It need not stop the push alone, but the two texts contradict each other and the fix is one clause. The proposed exception covers both texts that carry the route. | sound | - | class:amendment-leaves-its-other-half-standing |
| 16 | intent | memory/builds/aLighterUnit/BACKLOG.md:4 | low | - | refuted | Pre-existing, so out of this round's scope. The comment at tools/unattended/unattended.sh@ad830ba9:20401 reads the same at the base, and the diff does not touch that file. The ask line TOOL-aLighterUnit-5 is also already in BACKLOG.md at a3a472d274 with the same wording, and the M5 site list with :13040, :20014 and :20203 is already in the review record there. The diff adds only the KEEP disposition row to the backlog. The omission is true: the comment still says every unit spec is CLOSED in its own build commit. But this diff neither introduced it nor made it reachable, and it is a comment with no effect at run time. | sound | - | - |
