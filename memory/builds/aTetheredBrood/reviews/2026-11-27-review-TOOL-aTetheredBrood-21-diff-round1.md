**Serves:** diff-review TOOL-aTetheredBrood-21
**Caused-by:** TOOL-aTetheredBrood-21

# Tier-2 diff review: TOOL-aTetheredBrood-21, round 1

The adversarial review of TOOL-aTetheredBrood-21 alone. The unit fixes the identity reader in tools/process-monitor/owner.py, whose verdicts decide what tether.py ends, and the leak shapes leg's read_settled. Finders were gov-diff-reviewer, skeptic batches were gov-skeptic, and synthesis was gov-synthesizer.

Range: 88d2bde1d43d5dc52c7c92bed5592cf24e2c70ce...d4c1658337a5c14fb94dacb01c7a5d3f515943b7 (round 1)

## Verdict: CLEAN WITH FIXES

No blocker and no high. Two items hold the five confirmed findings: one medium item (ids 4, 7, 8) and one low item (ids 3, 6). Neither defect can cause a wrong kill. The medium item is a false "Observed by" claim on the pid-reuse half of the security model. The low item is prose that states the Windows behaviour as if it held on both platforms.

## Review shape

Intensity full, raw 8, confirmed 5, refuted 3, merged 0, unverified 0 (0 uncertain), precision 0.63.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 0 | 1 | 0 | 0 | 0 | 0.00 |
| correctness | yes | 2 | 1 | 1 | 0 | 0 | 0 | 0.50 |
| seams | yes | 3 | 2 | 1 | 0 | 0 | 0 | 0.67 |
| verification | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 2 items, 0 blocker, 0 high, 1 medium, 1 low.

Adjudicated tally by raw confirmed finding: 5 findings, 0 blocker, 0 high, 3 medium, 2 low.

## Run integrity

This run is complete.

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 4/4 returned, 0 DIED.
- Demotions: 0 contradictory verdicts and 0 orphaned duplicate refutations were demoted to unverified.
- Merges and discards: 0 duplicate refutations were counted as merged confirmations, 0 spurious verdicts were discarded, and there were 0 duplicates.
- Fixes on confirmed findings: 4 judged sound, 0 judged UNSOUND, 1 judged INSTANCE-ONLY (it cures the cited instance and leaves its class standing), 0 none proposed, 0 NOT JUDGED. An unjudged fix is only the finder's proposal.
- Severity on confirmed findings: 0 UNGRADED by the skeptic (an ungraded finding is bound at the finder's grade), and 1 RE-GRADED by the skeptic (id 8, low to medium).
- Unverified findings: 0 answered UNCERTAIN by a skeptic, 0 with no usable verdict.
- Lens notes: none were supplied, so every lens ran on the kit's generic brief.
- Intent: 4 spec documents were supplied as `specs`, beside the range's commit messages.
- Checklist: 41 items, acquired by the harness from --for-diff 88d2bde1d43d5dc52c7c92bed5592cf24e2c70ce..d4c165833. Each was assigned to exactly one of the 5 lenses: security 9, correctness 8, seams 8, verification 8, intent 8.
- By design: the caller's byDesign.
- Shown: 3 refuted findings and 6 same-address pairs.
- Dispositions: unclassed values are refused, 41 class slugs were handed, and 227 leg names were read from tools/gate-legs.json.

## Items

### 1. MEDIUM: S1's moved-start and refused-start clauses are claimed "Observed by AC1", but no arm stages either one (ids 4, 7, 8)

- **Where:** tools/process-monitor/owner.py@7e5722c2:705 (the drop clause `row["start"] is not None and later[pid] != row["start"]`) and owner.py@7e5722c2:708-710 (the keep-unread branch for a refused start that now reads). The claim is at memory/builds/aTetheredBrood/spec/2026-11-27-spec-TOOL-aTetheredBrood-21.md@e559e581:34-37. The arm is in tools/process-monitor/selftest.py@961a028f:2023-2036.
- **What is wrong:** S1 has three outcomes in read_identities:
  - the pid is gone from the second table, and the row is dropped;
  - its known start moved, meaning the pid was reused, and the row is dropped;
  - its first start was refused and the second read gives one, and the row stays unread.

  The spec says AC1 observes all of S1. AC1's probe and the live half of test_an_ended_row_has_no_verdict only kill a sleeper before the read, so they reach only `pid not in later`. The pure half hands derive_ownership a dict with the identity already removed, so it never runs read_identities' branch. The only replacements of owner.read_process_table in the suite (selftest.py around lines 2590 and 2647) make the second read raise, for the tether arms. None returns a moved start, or a start for a row whose first start was None.
- **Consequence:** Three edits each leave every arm and both ACs green:
  - removing the `is not None` guard drops a live refused-start row's verdict, which S1 says must stay unread;
  - removing the moved-start disjunct sends a reused pid back to an unread identity;
  - swapping the two branches keeps an unread identity on a reused pid.

  The effect is contained, because a dropped row is still judged as unread first, and an unread row is UNSURE, so no edit ends anything. These clauses are the pid-reuse half of the security model, though, and S1's "Observed by" claim on them is false.
- **Grades:**
  - id 4: medium, its binding grade.
  - id 7: medium, its binding grade.
  - id 8: medium. The finder graded it low and the skeptic re-graded it medium. I keep medium, because it is the same contained defect as ids 4 and 7.
- **Fix:** A skeptic judged the fix SOUND on all three findings. Add a pure arm to test_an_ended_row_has_no_verdict that stubs owner.read_process_table for the second read, and stubs read_windows_identity and read_msys_identities. Stage three rows:
  - (a) a known start, say 5, that the second table shows as 6. It must have no identity in `idents`.
  - (b) a start of None at the first read that the second table shows as 6. It must be present with source 'unread'.
  - (c) a start of None at both reads. It must take the normal read.

  Observe each row red over a copy of owner.py with the matching clause removed: the `row["start"] is not None` guard, and then the moved-start disjunct. Then point S1's "Observed by" line at that arm instead of AC1. If the arm is not built, correct S1's "Observed by" line to say the moved-start and refused-start branches were observed by hand only, or not at all.
- **Twins:** Refuted ids 1 and 2 cite the same address (owner.py@7e5722c2:705). They are not twins of this item. They claim that the predicate wrongly drops a live row whose second start reads None. This item is about branches that are never exercised. Those are two different defects at one address, so neither gets a flag.
- **Left-shift gate suggestion:** Home this under the class observed-by-claim-no-arm-discharges. For every clause of a spec behaviour that has more than one branch, its "Observed by" target must be an arm that is seen to go red with that clause mutated out. A gate fits this better than a checklist entry: the harness arms leg (fail branches armed or pinned) could carry each S-clause's mutation as an armed fail branch.

### 2. LOW: the "an ended row is left out" rule is stated for both platforms but holds only on Windows (ids 3, 6)

- **Where:** tools/process-monitor/owner.py@7e5722c2:24 (the new module docstring paragraph at lines 24-26). The POSIX reader that contradicts it is at tools/process-monitor/owner.py@7e5722c2:653. The same claim appears in leak_shapes' new LIMITS sentence ("a member that ended ... is left out").
- **What is wrong:** The docstring reads "AN ENDED ROW IS LEFT OUT. A row that ended during the read has no identity and no verdict", and names no platform. read_identities sends non-nt hosts to read_posix_identities, which this diff did not touch. At owner.py@7e5722c2:653-655 that function still sets `out[pid] = build_identity()` when stat is None or the start moved, so derive_ownership gives the row the unread default and a verdict (UNSURE 8a). read_settled (leak_shapes.py@5b7d4fc7:1513-1519) marks a member lacked only when a later read omits it. The POSIX read never omits one, so on POSIX an ended member keeps UNSURE and reds the leg. The spec lists POSIX as a non-goal (spec:69-70), so the split is deliberate. The prose hides the split.
- **Consequence:** No behaviour changes and nothing is ended wrongly, because UNSURE ends nothing. The next person to change the POSIX half, derive_ownership, or a leak-shape reader on POSIX would rely on a guarantee that does not hold there.
- **Grades:**
  - id 3: low, its binding grade.
  - id 6: low, its binding grade.
- **Fix:** A skeptic judged id 3's fix INSTANCE-ONLY. The class-level fix is one of these two changes:
  - In read_posix_identities, delete `out[pid]` when stat is None or the start differs. Keep build_identity() when `row['start']` is None and the stat now reads. This makes both docstrings true on POSIX.
  - Scope both the owner.py module docstring and leak_shapes' LIMITS sentence to the Windows read.

  The finder's proposal for id 3 cures the cited instance alone. It limits the owner.py sentence to the Windows read, for example "On Windows, a row that ended ...; the POSIX read keeps today's unread identity", or brings read_posix_identities in line.

  A skeptic judged id 6's fix SOUND: qualify the docstring as "On Windows, an ended row is left out; read_posix_identities, which has no second table read, keeps it unread." That fix covers the owner.py half only. The class-level fix above also covers the LIMITS sentence in leak_shapes.
- **Twins:** none.
- **Left-shift gate suggestion:** No gate fits prose that claims one platform's behaviour for both. Add this as a project bug-class checklist entry under amendment-leaves-its-other-half-standing: when a change rewrites one platform's half of a split reader, every new rule stated in a docstring or LIMITS sentence must either name its platform or be true of the half the change left alone.

review-shape kind=diff-review round=1 intensity=full at=synth raw=8 confirmed=5 refuted=3 merged=0 unverified=0 blocker=0 high=0 medium=3 low=2 agents=10 out-tokens=66461 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/process-monitor/owner.py@7e5722c2:705 | medium | - | refuted | The predicate does what the finder says: owner.py@7e5722c2:705 drops a row whose first start was known and whose second start is None, because None != row['start']. It is also exactly the code the spec writes in Item 1 (spec lines 104-110), so it is intended. A second start of None only means OpenProcess(QUERY_LIMITED) or GetProcessTimes failed for a pid that was still in the ToolHelp snapshot (read_process_table, owner.py@7e5722c2:243-253). That same open succeeded seconds earlier. A process's protection level and access do not change at runtime, so the realistic cause is the process ending between the snapshot and the open, which is the 'ended mid-read' the unit means. I could not establish that a live process which answered the first open then refuses the second can actually happen, and the finding offers only a synthetic predicate probe. The finder also concedes this is no kill path: derive_ownership still judges the row as unread before it is dropped, so it still protects its tree, and tether's run_end reads a missing verdict as 'changed'. A medium finding that cannot be established is refuted. | unsound | - | - |
| 2 | correctness | tools/process-monitor/owner.py@7e5722c2:705 | low | - | refuted | This is the same predicate as id=1, owner.py@7e5722c2:705. The spec specifies it word for word: Item 1's arm `row["start"] is not None and later[pid] != row["start"]`, with S1 saying 'the second read shows another one'. A second start of None on a pid still in the snapshot means the open or GetProcessTimes failed after it had succeeded on the first read. On Windows the realistic cause is that the process ended in the window between the snapshot and the open, and the finding does not show a live, transient failure can actually occur. Its own impact text says no other row's verdict moves. The leak_shapes UNJUDGED consequence follows only if that unshown live case occurs. Low and not established, so refuted. | unsound | - | - |
| 3 | correctness | tools/process-monitor/owner.py@7e5722c2:24 | low | low | confirmed | This diff added the module docstring at owner.py@7e5722c2:24-26: 'AN ENDED ROW IS LEFT OUT ... has no identity and no verdict'. It names no platform. read_identities sends non-nt hosts to read_posix_identities, which this diff did not touch. At owner.py@7e5722c2:653-655 that function still sets `out[pid] = build_identity()` when stat is None or the start moved. derive_ownership then gives that row the unread default and a verdict (UNSURE). leak_shapes' LIMITS sentence ('a member that ended ... is left out') was also added here. It fails on POSIX for the same reason: read_settled (leak_shapes.py@5b7d4fc7:1513-1519) only marks a member lacked when a later read omits it, and the POSIX read never omits one. So the ended member stays UNSURE and reds the leg. Nothing is ended wrongly, because UNSURE ends nothing. The defect is only in the prose, so the grade is low. | instance | - | class:amendment-leaves-its-other-half-standing |
| 4 | seams | tools/process-monitor/owner.py@7e5722c2:705 | medium | medium | confirmed | The spec (lines 34-37) claims S1, including the moved-start and refused-start clauses, is 'Observed by AC1'. The AC1 probe (spec around line 410) kills a sleeper, so its pid is simply gone from `later`. The live half of test_an_ended_row_has_no_verdict does the same. Its pure half calls derive_ownership with the identity already removed, so read_identities' branch at owner.py@7e5722c2:705-710 never runs. I searched selftest.py for a replaced owner.read_process_table. The only ones (lines 2590 and 2647) make the second read raise, in the tether tests. None returns a moved start or a start for a row whose first start was None. So both clauses can be mutated and the suite stays green. Neither mutation causes a wrong kill. Without `is not None`, a refused-start row loses its verdict, and no verdict ends nothing. Without the moved-start disjunct, a reused pid falls to the unread identity and reads UNSURE, as at the base. The real defect is a false 'Observed by' claim on the pid-reuse half, and its effect is contained, so the grade is medium. | sound | observed-by-claim-no-arm-discharges | class:observed-by-claim-no-arm-discharges |
| 5 | seams | memory/builds/aTetheredBrood/spec/2026-11-27-spec-TOOL-aTetheredBrood-21.md:3 | medium | - | refuted | This is the kit's normal pass convention, not something this diff got wrong. The unit-18 build commit 83e01ea0b did the same thing: it flipped its spec to CLOSED and its Decided line says the index generator rewrote the build README and LIVE.md from the CLOSED header. That commit also dropped the LIVE.md row. So the README's CLOSED status and the missing LIVE row here are generated output that follows the unit's status, not a separate edit. The spec's Gates (brief line 67) say 'the census selftest and leak shapes at the close', and the bar the main loop runs at the close runs the suites that hold the AC2, AC5 and AC6 arms. The ledger names exactly these as owed to the main loop at the close. Nothing that decides what is still owed is lost: the close is driven by RUN.md and the bar, not by the LIVE row. The build itself was already CLOSED and landing before unit 21 reopened it (6958bba7e). | unsound | observed-by-claim-no-arm-discharges | - |
| 6 | seams | tools/process-monitor/owner.py@7e5722c2:24 | low | low | confirmed | The docstring paragraph at owner.py@7e5722c2:24-26 is new in this diff and has no qualifier. read_posix_identities still gives a row build_identity() (owner.py@7e5722c2:654), so an ended POSIX row reads unread and UNSURE instead of being left out. The spec's non-goal (spec:69-70) makes that behaviour deliberate. The defect is only that the module comment does not mention the split, so it can mislead a reader and changes no behaviour. | sound | - | class:amendment-leaves-its-other-half-standing |
| 7 | verification | tools/process-monitor/owner.py@7e5722c2:705 | medium | medium | confirmed | I checked owner.py read_identities at d4c165833. The drop is `pid not in later or (row["start"] is not None and later[pid] != row["start"])` and the keep-unread branch is `later[pid] != row["start"]`. Spec S1 (lines 34-37) says it is 'Observed by AC1'. AC1's probe (spec ~405-428) kills a sleeper before read_identities runs. The live half of test_an_ended_row_has_no_verdict (selftest.py ~2023-2036) does the same, and its pure half only removes identities to check derive_ownership. The only stubs of read_process_table (selftest ~2590, ~2647) raise OwnerRefused for tether arms, and none stages a moved or None start. So only the `pid not in later` branch is exercised. Removing the None guard, or the moved-start term, passes every check. The effect is contained: a dropped row is still judged as unread first, so it ends nothing. That makes it medium, not higher. | sound | criterion-asserts-what-its-own-command-cannot-show | class:observed-by-claim-no-arm-discharges |
| 8 | intent | tools/process-monitor/owner.py@7e5722c2:705 | low | medium | confirmed | duplicate of id=7. Same observation: the AC1 probe and the live half of test_an_ended_row_has_no_verdict only kill a sleeper, which takes the `pid not in later` branch. Nothing stages a moved start or a refused start that later reads, so S1's 'Observed by AC1' overstates what is checked. The effect is contained because the dropped row is judged as unread first. | sound | - | class:observed-by-claim-no-arm-discharges |
