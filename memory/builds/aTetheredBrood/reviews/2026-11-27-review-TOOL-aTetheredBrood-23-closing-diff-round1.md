**Serves:** diff-review TOOL-aTetheredBrood-22 TOOL-aTetheredBrood-23
**Caused-by:** TOOL-aTetheredBrood-22

# Tier-2 diff review: TOOL-aTetheredBrood-22 and TOOL-aTetheredBrood-23, closing review, round 1

The closing review of TOOL-aTetheredBrood-22 and TOOL-aTetheredBrood-23 together. Unit 21 was reviewed alone in reviews/2026-11-27-review-TOOL-aTetheredBrood-21-diff-round1.md, which CONVERGED. Unit 22 closes that review's two items. Unit 23 adds the re-take to Fixture.check_verdicts in tools/process-monitor/leak_shapes.py and the pure arm check_handoffs. Finders were gov-diff-reviewer, skeptic batches were gov-skeptic, and synthesis was gov-synthesizer.

Range: d4c1658337a5c14fb94dacb01c7a5d3f515943b7...ee93396541c2c3fcedeceae2a876e75bf7d008fd (round 1)

## Verdict: CLEAN WITH FIXES

No blocker and no high. Four items hold the six confirmed findings: three medium items and one low item. One item is a behaviour defect: an alive check handed no member can now pass on a process that appears afterwards. The other three are gaps in check_handoffs, where a guard or filter of the re-take can regress with the arm staying green. No finding shows the re-take judging an owner, a helper or a skipped call today. No finding shows anything here ending a process (C1).

## Review shape

Intensity full, raw 6, confirmed 6, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| correctness | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 4 items, 0 blocker, 0 high, 3 medium, 1 low.

Adjudicated tally by raw confirmed finding: 6 findings, 0 blocker, 0 high, 5 medium, 1 low.

## Run integrity

This run is complete.

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 3/3 returned, 0 DIED.
- Demotions: 0 contradictory verdicts and 0 orphaned duplicate refutations were demoted to unverified.
- Merges and discards: 0 duplicate refutations were counted as merged confirmations, 0 spurious verdicts were discarded, and there were 0 duplicates.
- Fixes on confirmed findings: 4 judged sound, 0 judged UNSOUND, 2 judged INSTANCE-ONLY (each cures the cited instance and leaves its class standing), 0 none proposed, 0 NOT JUDGED. An unjudged fix is only the finder's proposal.
- Severity on confirmed findings: 0 UNGRADED by the skeptic (an ungraded finding is bound at the finder's grade), and 0 RE-GRADED by the skeptic.
- Unverified findings: 0 answered UNCERTAIN by a skeptic, 0 with no usable verdict.
- Lens notes: none were supplied, so every lens ran on the kit's generic brief.
- Intent: 5 spec documents were supplied as `specs`, beside the range's commit messages.
- Checklist: 38 items, acquired by the harness from --for-diff d4c1658337a5..ee9339654. Each was assigned to exactly one of the 5 lenses: security 8, correctness 8, seams 8, verification 7, intent 7.
- By design: the caller's byDesign.
- Shown: 0 refuted findings and 0 same-address pairs.
- Dispositions: unclassed values are refused, 38 class slugs were handed, and 227 leg names were read from tools/gate-legs.json.

## Items

### 1. MEDIUM: an alive check handed no member skips to the re-take and passes on a process that appears afterwards (id 1)

- **Where:** tools/process-monitor/leak_shapes.py@0a8e39a2:915, the guard `if any(p in verdicts for p in members): break` inside the loop at :914-922. The callers that can hand in an empty list are the kill-owner alive check at leak_shapes.py@0a8e39a2:1096 and the kill-launcher alive check at :1113. Both call `fix.check_verdicts(shape.alive, fix.read_members())` with no emptiness guard.
- **What is wrong:** When `members` is `{}`, `any(...)` over it is vacuously False, so the loop never breaks on the guard. It goes on to `self.read_members()`. The start filter `members.get(p, (None,))[0] != got[0]` then admits every listed pid, because no pid is in `members`. check_verdicts prints "every member ended during the read" and judges whatever is listed. At the base (d4c1658337a5:906-923) an empty member list always raised "no member". Spec 23 S1 says the no-member case stays red "as now", and the Non-goals frame the re-take as being for members that ended. Here none were handed in.
- **Consequence:** If a process appears in the row's list between the caller's read and the re-take, an alive check that should be red "no member" passes on a process that was not live when it was checked. The log line also claims a member ended, which is false. The skeptic's probe stubbed `check_verdicts(fix, KEPT, {})` with `read_members` returning `{8: (2, 'late.exe')}` and a KEPT read. It printed "every member ended during the read; judging 8 late.exe", then "verdict KEPT 1 over 1 member(s)", and passed. The harm is contained because Fixture.read_members still leaves out owners, helpers and skip, so the judged process is still the row's own.
- **Grades:**
  - id 1: medium, its binding grade.
- **Fix:** A skeptic judged the fix SOUND. Run the re-take only when members were handed in. Either change the guard to `if not members or any(p in verdicts for p in members): break`, or wrap the loop in `if members:`. Then add a check_handoffs row whose input is `{}` and whose stub lists `{8: (2, 'sleep.exe')}`. It must red "no member". See that row go red against the current code before landing the fix.
- **Twins:** none.
- **Left-shift gate suggestion:** Home this as a new class, vacuous-any-over-an-empty-input. A guard of the form `any(... for p in xs)` that stands for "something in xs was judged" is False on an empty xs, so the code below it runs on input it was never meant for. A checklist entry fits better than a gate: every `any()`/`all()` guard added to a gate harness must have a staged row with an empty input, seen red over the unguarded code.

### 2. MEDIUM: no check_handoffs row reaches the guard that keeps a judged member's verdict (ids 2, 3)

- **Where:** tools/process-monitor/leak_shapes.py@0a8e39a2:915, the `any(p in verdicts for p in members)` break. The arm is check_handoffs at leak_shapes.py@0a8e39a2:1576-1604. The spec's gap list is at memory/builds/aTetheredBrood/spec/2026-11-27-spec-TOOL-aTetheredBrood-23.md@7379504d:150-157.
- **What is wrong:** All three staged rows call `check_verdicts(fix, KEPT, {7: (1, 'nohup.exe')})`. The stub read judges only the pids the stub lists, and no row lists 7. So 7 never has a verdict and the guard can never fire in the arm. The finders' probes deleted the guard (one replaced it with `if False:`) and re-ran check_handoffs(). All three rows stayed ok. The spec's "What the arm does not check" list does not name this gap, so the arm reads as covering S1's re-take when it misses the condition that stops it.
- **Consequence:** The live code is correct today. A later change that weakens or drops the guard would let check_verdicts throw away a judged member's verdict and judge a newcomer instead. Take member 7 judged LEFTOVER, a real leak against want KEPT, while the job also lists a newer process 8. Without the guard, 7 drops out on the equal-start filter, `members` becomes `{8}`, and the row passes on 8 alone. That is the wrong process judged, the main defect this review hunts, and the leak-shapes leg would stay green. Only AC5's three load runs reach the live path, and they are evidence, not proof.
- **Grades:**
  - id 2: medium, its binding grade.
  - id 3: medium, its binding grade.
- **Fix:** A skeptic judged the fix SOUND on both findings. The two proposals stage the same case and either one closes the item:
  - id 2: add a fourth row where the stub lists 7 at start 1 with verdict KEPT, and a new pid 8 with verdict LEFTOVER. The row must pass, because 7 is judged and 8 is never taken. See it red over a copy that drops the `any(...)` break, using the spec's `broken` script with a third cut named, for example, `greedy`.
  - id 3: add a fourth row where the stub lists `{7: (1, 'nohup.exe'), 8: (2, 'sleep.exe')}` and judges 7 LEFTOVER and 8 KEPT. It must red naming "7 nohup.exe". See it red over a copy with the guard removed.

  The stub's `read` needs a per-pid verdict for either row. The alternative, if no row is added, is to name this gap under the spec's "What the arm does not check". The take-all cut (dropping the start filter) needs no row of its own here: with the guard in place, a pid listed at its own start goes through read_settled and gets a verdict, so the filter matters only behind the guard.
- **Twins:** none.
- **Left-shift gate suggestion:** Home this under observed-by-claim-no-arm-discharges. The harness arms leg (fail branches armed or pinned) is the place for it: each guard in check_verdicts' re-take should be carried as an armed mutation, with a check_handoffs row seen to go red when it is cut out.

### 3. MEDIUM: the check_handoffs stub returns one list for both read_members and oracle.read_members, so a re-take judging owners or skipped calls stays green (ids 4, 6)

- **Where:** tools/process-monitor/leak_shapes.py@0a8e39a2:1590-1592, where the stub fixture gets the same `dict(listed)` for `read_members` and `oracle.read_members`. The re-take lists through `self.read_members()` at leak_shapes.py@0a8e39a2:917. The real Fixture.read_members, which drops owners, the `skip` set and the watchers it adds as helpers, is at leak_shapes.py@0a8e39a2:854-862. Spec 23 rejects the oracle variant at @7379504d:165 and leaves the gap out of its list at @7379504d:150-157.
- **What is wrong:** Because both stub lists are identical, no row can tell the shipped re-take from the variant spec 23 rejects ("Judging `self.oracle.read_members()`. It holds the owners and the watchers."). The finders' probes swapped `self.read_members()` for `self.oracle.read_members()` on the handed line, and all three rows still read ok. The arm also never runs the real Fixture.read_members, so dropping its owners and skip filter would go unseen too.
- **Consequence:** Today's code lists through the right method. A later edit that swaps in the oracle's list, or weakens Fixture.read_members, would let the leak-shapes leg judge an owner, a watcher or an older live call in skip as the row's successor, with the arm green. That is a process the row never started, the first defect class this review names. The effect is contained because the arm makes no claim to cover it, but the spec's gap list does not say so either, so a reader would think it does.
- **Grades:**
  - id 4: medium, its binding grade.
  - id 6: medium, its binding grade.
- **Fix:** A skeptic judged id 4's fix SOUND and id 6's fix INSTANCE-ONLY. The class-level fix, which covers both:
  - Make the stub's `oracle.read_members` list more than its `read_members`, for example an owner pid 9 judged LEFTOVER (the stub's read needs a per-pid verdict). The "judged" row must still pass. See it red over a copy that lists through the oracle.
  - Stage Fixture.read_members itself: a row that calls the real method over a stub oracle with `owners`, `skip` and a helper set, and wants them all left out.
  - Or record both gaps in spec 23's "What the arm does not check".

  The finder's proposal for id 6 cures the cited instance alone: a fourth row `owner-not-judged` where the stub oracle lists `{8: (2, 'sleep.exe'), 9: (3, 'python.exe')}`, the stub read_members lists `{}`, the stub read judges 9 KEPT, and the row wants a RowRed holding "no member", shown red over the oracle-swap copy. It leaves Fixture.read_members' own filter unstaged.
- **Twins:** none.
- **Left-shift gate suggestion:** Home this under fixture-lacks-a-gate-the-consumer-has. Add a checklist entry: a stub that stands in for two methods with different filters must return different values from them, so that the arm can tell which one the code calls. The harness arms leg could carry the oracle swap as an armed mutation.

### 4. LOW: the re-take's start filter and its REREADS bound have no failing check (id 5)

- **Where:** tools/process-monitor/leak_shapes.py@0a8e39a2:917, the filter `if members.get(p, (None,))[0] != got[0]`, and the `range(REREADS)` bound of the loop at leak_shapes.py@0a8e39a2:914. The arm is check_handoffs at :1576-1604. Spec 23's gap list at memory/builds/aTetheredBrood/spec/2026-11-27-spec-TOOL-aTetheredBrood-23.md@7379504d:150-157 names only the "successor ended too" case.
- **What is wrong:** Every staged row lists only `{}` or `{8}`, so 7 is never listed and the filter keeps or drops nothing a row can see. Every row also settles on the first pass of the loop. The finder's probes removed the filter in one scratch copy and set `range(REREADS)` to `range(1)` in another, and all three rows stayed ok.
- **Consequence:** Contained. If the filter regresses, an already-read member can be taken as its own successor and read again. If the loop count changes, nothing shows it. Per item 2's analysis, the filter matters only when 7 is still listed at its own start with no verdict.
- **Grades:**
  - id 5: low, its binding grade.
- **Fix:** A skeptic judged the fix INSTANCE-ONLY. The class-level fix is to stage both parts:
  - a row where the stub lists 7 at its own start next to 8, with a read that gives 7 no verdict, and that wants only 8 judged;
  - a row whose successor has also ended on every take, counting the list takes to REREADS.

  Or record both gaps in spec 23's "What the arm does not check". The finder's proposal cures the cited instance alone: stage a row where the stub lists 7 at its original start alongside 8 and check that only 8 is judged, or add both gaps to the spec's list. It leaves the REREADS bound unstaged.
- **Twins:** none.
- **Left-shift gate suggestion:** Home this under fixture-lacks-a-gate-the-consumer-has, with item 3's checklist entry. A bounded retry loop in a gate harness needs a row that runs it to its bound and counts the passes. The harness arms leg could pin `REREADS` as an armed value.

review-shape kind=diff-review round=1 intensity=full at=synth raw=6 confirmed=6 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=5 low=1 agents=9 out-tokens=44459 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | correctness | tools/process-monitor/leak_shapes.py@0a8e39a2:915 | medium | medium | confirmed | leak_shapes.py@0a8e39a2:914-922: when members is {}, `any(p in verdicts for p in members)` is False, so the loop reaches `self.read_members()`. The filter `members.get(p,(None,))[0] != got[0]` then admits every listed pid. It prints 'every member ended during the read' and judges those pids. At the base (d4c1658337a5:906-923) an empty member list always raised 'no member'. Two callers can hand in {}: the kill-owner check at :1096 and the kill-launcher check at :1113, both `fix.check_verdicts(shape.alive, fix.read_members())`. A member born between that read and the re-take turns a red 'no member' alive check into a pass. Spec S1 says the no-member case stays red 'as now', and the Non-goals frame the re-take as being for members that ended, but none were handed in here. Fixture.read_members still leaves out owners, helpers and skip, so the judged process is the row's own. That keeps the harm contained: an alive check passes on a process that was not live when it was checked, and the log line is false. Medium. | sound | - | new:vacuous-any-over-an-empty-input |
| 2 | seams | tools/process-monitor/leak_shapes.py@0a8e39a2:915 | medium | medium | confirmed | leak_shapes.py@0a8e39a2:1577-1594: all three check_handoffs rows call check_verdicts(fix, KEPT, {7: (1,'nohup.exe')}). In every row the stub read judges only what the stub lists, and no row lists 7. So 7 never has a verdict, and the `any(...)` break at :915 can never fire in the arm. Dropping that break changes no row's result. The spec's 'What the arm does not check' list (spec section S2) does not name this. The live code is correct today. The gap is that a later change weakening the guard would let a judged member's verdict be thrown away and a newcomer judged, and the leg would stay green. The proposed fourth row fails against a copy without the break: 7 listed at start 1 reads KEPT, the re-take takes only 8, and 8 reads LEFTOVER, so the row is red. The take-all cut needs no row of its own. With the break in place, a pid listed at its own start goes through read_settled and gets a verdict (UNJUDGED at worst), so the re-take never reaches it, and the filter only matters behind the guard. | sound | observed-by-claim-no-arm-discharges | class:observed-by-claim-no-arm-discharges |
| 3 | verification | tools/process-monitor/leak_shapes.py@0a8e39a2:915 | medium | medium | confirmed | I read leak_shapes.py@0a8e39a2:908-936 and check_handoffs at 1576-1603. The stub `read` returns verdicts only for the pids in `listed`, and every row's `listed` is {8:...} or {}. Member 7 is in no row's list, so `verdicts` never holds 7 and the guard `if any(p in verdicts for p in members): break` never fires in any row. If that guard is removed, a run where 7 was judged and is still listed with its original start gives handed = the other listed pids, because 7 drops out on the equal-start filter. members then becomes {8}, 7's verdict is discarded, and the row is judged on 8 alone. The gate's behaviour today is correct, so the effect is limited to a self-check that cannot catch this regression: medium. | sound | fixture-lacks-a-gate-the-consumer-has | class:observed-by-claim-no-arm-discharges |
| 4 | verification | tools/process-monitor/leak_shapes.py@0a8e39a2:917 | medium | medium | confirmed | In check_handoffs at lines 1590-1592, the stub's read_members and oracle.read_members both return dict(listed). Swapping self.read_members() for self.oracle.read_members() at line 917 therefore changes nothing in any row. The production Fixture.read_members at lines 854-862 is the one that drops owners, the `skip` set and the watchers it adds as helpers. The spec's 'What the arm does not check' list at lines 150-157 does not name this gap. A regression to the raw oracle would judge an owner or a skipped older call while the arm stays green. This is a test gap with no defect in today's code: medium. The proposed fix makes the oracle list an extra owner pid judged LEFTOVER (the stub's read needs a per-pid verdict for that) and checks the row goes red over the swapped copy, which cures the class. | sound | fixture-lacks-a-gate-the-consumer-has | class:fixture-lacks-a-gate-the-consumer-has |
| 5 | verification | tools/process-monitor/leak_shapes.py@0a8e39a2:917 | low | low | confirmed | I read check_verdicts (leak_shapes.py@0a8e39a2:908-936) and check_handoffs (1576-1604). In every staged row the stub list holds only {} or {8}. Pid 7 is never listed, so the filter `members.get(p,(None,))[0] != got[0]` keeps or drops nothing a row can see, and removing it changes no outcome. Every row also settles on the first pass of `range(REREADS)` (pass, break on empty, or verdict found), so `range(1)` stays green as well. Spec 23's 'What the arm does not check' (lines 150-157) names only the case where the successor ends too. Neither the filter nor the bound is listed there. The effect is contained: the filter only matters when 7 is still listed at its own start with no verdict. | instance | fixture-lacks-a-gate-the-consumer-has | class:fixture-lacks-a-gate-the-consumer-has |
| 6 | intent | tools/process-monitor/leak_shapes.py@0a8e39a2:1592 | medium | medium | confirmed | check_handoffs builds its stub with the same `dict(listed)` for both `read_members` and `oracle.read_members`. So swapping line 917's `self.read_members()` for `self.oracle.read_members()` gives every row identical inputs and leaves all three green. Fixture.read_members (854-862) is the only thing that drops owners and skip. Spec 23 rejects the oracle variant (line 165) and states that the job less owners and watchers is the row's (152-153), but its gap list never says the arm cannot tell the two lists apart. The swap regression goes unseen, but the arm makes no claim to cover it, so the effect is contained. | instance | staged-break-substitutes-a-synthetic-value | class:fixture-lacks-a-gate-the-consumer-has |
