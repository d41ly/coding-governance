**Serves:** diff-review TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11
**Caused-by:** TOOL-dRedeemedHarness-1

# Diff review, round 1: dRedeemedHarness, the held self-test suites turned green

Tier-2 · 2026-12-25 · on `branch/unattended-held-reds-cce4fe` · adversarial fan through `tier2-review.js`: 5 finder lenses (`gov-reviewer`), 5 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`).

The subject is the cumulative diff of eleven units. They turn the held self-test suites of `tools/unattended/` and the unattended-build self-test green. The base is the `origin/main` commit merged into the branch at `719f94720d`, so the diff holds this build's changes alone. Line refs in the items are pinned to their blobs at the reviewed sha.

**Reviewed range:** `0639f35227d4b73ccf257317ddffa299c9d5b0c5...710c050890cbc250eaf55a6443ae5648604412b3`. **ROUND 1.**

## Verdict: CLEAN WITH FIXES

No confirmed finding is a blocker or high.
M2 has to be fixed before the landing, because the kickoff-manifest leg will be red until it is.
M1 is the one place where a check was loosened so that a real defect now passes.

| item | what it is | stops the landing |
|---|---|---|
| M1 | check 2 accepts an owner's stop that the driver ignores, so a forged audit claim passes | no |
| M2 | the kickoff manifest's audit stamp was lost in the merge | **yes**, its leg fails |
| M3 | no test arm covers a stop row that cites a file git does not track | no |
| M4 | no test arm covers a round recorded before its review row | no |
| M5 | three of the five new `KIT_ROOT` fallbacks have no test arm | no |
| L1 | check 6's "exclusion UNAVAILABLE" line has no test arm | no |
| L2 | unit 7's spec does not hold its last three deviations | no |

## The central risk

The brief asked for two things: a check or arm loosened so that a real defect now passes, and an arm that can no longer fail.

- **Loosened check:** one, M1. It needs a hand edit of a chain record.
- **Arm that can no longer fail:** none was reported. M3, M4, M5 and L1 are a different gap: new code that no arm reaches. The skeptics read the shipped code in all four as correct today.

No self-test suite was run for this review, because the owner has not opted in. The findings rest on source reads and on probes of single functions.

## Review shape

Intensity **full** · raw **10** · confirmed **7** · refuted **3** · merged **0** · unverified **0** (0 uncertain) · precision **0.70**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 2 | 0 | 2 | 0 | 0 | 0 | 0.00 |
| seams | yes | 1 | 0 | 1 | 0 | 0 | 0 | 0.00 |
| verification | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |

- Adjudicated tally by item: 7 items, 0 BLOCKER, 0 HIGH, 5 MEDIUM, 2 LOW.
- Adjudicated tally by raw confirmed finding: 7 findings, 0 blocker, 0 high, 5 medium (ids 1, 5, 6, 7, 9), 2 low (ids 8, 10).
- Each item holds one finding, and every finding keeps its binding grade.

## Run integrity

- Lenses: 5/5 returned, 0 died. Skeptic batches: 5/5 returned, 0 died.
- 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 5 judged sound, 2 judged UNSOUND, 0 INSTANCE-ONLY, 0 none proposed, 0 NOT JUDGED.
- Severity on confirmed findings: 0 ungraded by the skeptic, 0 re-graded by the skeptic.
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Intent: 11 spec documents supplied.
- Checklist: 100 items from `--for-diff`, 20 to each of the 5 lenses.
- By design: the caller's list, plus 1 invariant from the checklist's by-design block.

## MEDIUM

### M1 — Check 2 accepts an owner's stop that the driver ignores

**Where:** `tools/unattended/check-unattended.sh@8906171c:1557` · finding 1 · MEDIUM

**What is wrong.** A chain record lists the rounds of a spec audit. Check 2 faults a round that claims to have audited a unit no spec-audit record names. This diff makes check 2 set that fault aside when the record's last line is `round <n> · owner-stop · record <path>`. The test accepts any round number and any path git tracks.

The driver is stricter in two ways:

- `derive_chain_verdict` honours a stop only for the highest round (`tools/unattended/unattended.sh@be7fe8df:20151`).
- `--record-round --owner-stop` writes only a path directly under the build's `prompts/` folder (`tools/unattended/unattended.sh@be7fe8df:19993`).

**Consequence.** Take a record with rounds 1 and 2, where round 2 claims a forged audit. Append `round 1 · owner-stop · record README.md` by hand. The append-only test allows the line.

- Check 2 now reports no fault, and says the owner stopped the chain so "no verdict reads them". That is false.
- The driver ignores the line, reads the forged ids and can answer `STOP · clean`.

At the base this record was red. The verb never writes such a row, so only a hand edit reaches it, which contains the effect.

**Fix (judged SOUND by the skeptic).** Capture the round number. Set `rv_stop` only when both hold:

- the number is greater than every other `round N` in the record;
- the path is a direct child of `$rv_dir/prompts/` and matches `CHAIN_PATH_CLASS`, as the verb requires.

Otherwise leave `rv_stop` empty, so the join runs. Add two arms beside the owner-stop arm in `check-unattended.test.sh`: a stop row carrying an earlier round number, and one citing a tracked file outside `prompts/`. Each must still print the `named by no tracked spec-audit record` fault.

**Left-shift.** Those two arms are the gate for this rule. The class is `two-answers-to-one-question`: the check and the driver each decide "is this chain stopped" with their own predicate. One shared reader in `lib-unattended.sh` would leave a single answer.

### M2 — The kickoff manifest's audit stamp was lost in the merge

**Where:** `memory/guides/SESSION-KICKOFF.md@4594581f:6` · finding 9 · MEDIUM

**What is wrong.** Unit 2 changed `skills/session-kickoff/manifest-check.sh`, a file the kickoff manifest watches. Its spec says the pass re-stamps the manifest's `last-audit` line, and commit `96b4f31baf` did. The later merge `719f94720d` kept main's stamp, `@ 5b43d7bfff`, together with the branch's changed file. Nothing re-stamped it afterwards.

**Consequence.** The manifest claims an audit at a commit that lacks this build's change. A replay of check C5's git reads shows the leg fails with `watched files changed since last-audit with no re-stamp at/after the change`. The lander's mint does not re-stamp the manifest, so the close or the landing stops there. The failure is loud, which contains it.

**Fix (judged SOUND by the skeptic).** Re-verify the section B claims against the merged `manifest-check.sh`. Then commit a fresh `last-audit: <ISO datetime> @ <sha>` on top of the merge, with the `manifest-audit: delta none` line in the commit message. Confirm with the manifest-check leg at the close.

**Left-shift.** The existing leg `kickoff-manifest ratchet` catches this. It is a pass leg, so running it straight after a merge of `origin/main` would show it before the close.

### M3 — No arm covers a stop row that cites an untracked file

**Where:** `tools/unattended/check-unattended.sh@8906171c:1559` · finding 6 · MEDIUM

**What is wrong.** Line 1559 lets an owner's stop set aside the audited-ids fault only when git tracks the record the stop cites. The one owner-stop arm (`tools/unattended/check-unattended.test.sh@6a7f702a:2000`) commits that record first. Unit 3's spec covers the untracked case only by a one-off probe. The line can be deleted with the suite green.

**Consequence.** The shipped code is correct. Without the line, a hand-written stop row naming a missing file would turn a red forged audit claim into an exit-0 announcement. The verb's own tracked-file check never sees a row added by hand.

**Fix (the finder's fix was REJECTED; this is the skeptic's corrected fix).** After the stopped-chain arm's two assertions:

1. `git rm` the cited `$CR_STOP` and commit.
2. Assert `hit "$(run)" "$CR_LOST"` and a `miss` on `set aside the audited ids`.
3. Write `$CR_STOP` back with the same text and commit it before `add_chain_row 2026-11-04 --subject S2`, so the S2 arm still runs over a tracked stop record.

Alternatively, put the untracked case in its own `write_round_fixture` after the S2 arm. Observe RED on a copy of the leg without the tracked-file line. Raise `FLOOR_SHARD_2` and `FLOOR_ASSERTIONS` by the assertions added.

**Left-shift.** The arm is the gate. The class `refusal-branch-with-no-arm` is already in the checklist.

M1's fix changes the same condition, so the two are cheapest in one pass.

### M4 — No arm covers a round recorded before its review row

**Where:** `tools/unattended/check-unattended.sh@8906171c:866` · finding 5 · MEDIUM

**What is wrong.** `scan_chain_rounds` compares each round with the newest terminal review row stamped at or before the round's commit. When every row is stamped later, the new fallback `if (k == 0) k = e` picks the earliest row. Every check 2 arm holds a row stamped at or before the round, so none reaches the fallback.

**Consequence.** The shipped code is correct. If the fallback were lost, a round recorded before its `--review` row and disposing none of the confirmed findings would pass check 2 silently. A probe confirmed it: one round, and one later row counting 2 blockers and 3 highs. The shipped code faults the round. With the line cut the function prints `0 0`, with no fault and no "attended" count.

**Fix (judged SOUND by the skeptic).** Add an arm in region 2 of `check-unattended.test.sh`:

- `write_round_fixture` with `CR_ROW1` restamped after the round's commit, for example `2026-11-20T01:00:00Z`;
- `--blockers 0 --highs 0`, and no earlier row planted later;
- assert `hit "$(run)" "$CR_COUNTS"`.

Observe RED on a copy with the `if (k == 0) k = e` line removed. Raise `FLOOR_SHARD_2` and `FLOOR_ASSERTIONS` by one.

**Left-shift.** The arm is the gate. The class is `refusal-branch-with-no-arm`.

### M5 — Three of the five new `KIT_ROOT` fallbacks have no arm

**Where:** `tools/unattended/unattended.sh@be7fe8df:15616`, also `:15509` and `:15558` · finding 7 · MEDIUM

**What is wrong.** Unit 10 fixed five readers of sibling kits that broke when the driver closed a repository other than its kit's. Each now falls back to `$KIT_ROOT/<kit>`. Three have no arm that can fail: `write_flake_releases` (15509), `write_held_asks` (15558) and `write_pin_ask` (15616).

- The held-reader arms replace `resolve_kit_dir` with a double that prints an absolute path, so the fallback never runs.
- No arm names `write_flake_releases` or `write_pin_ask`.
- The spec's AC2 only greps that the five lines exist.

**Consequence.** The shipped code is correct. These readers only announce, at an unchanged return code. If a fallback were dropped, the defect unit 10 fixed would return with the suite green: quarantined legs would stay unreleased, and a HELD pin would file no owner ask.

**Fix (the finder's fix was REJECTED; this is the skeptic's corrected fix).** Slice the three functions as the held-reader arms already do. Run each from a cwd outside a planted `KIT_ROOT`, with a `resolve_kit_dir` double that prints a path relative to `KIT_ROOT`. Put stub readers under that `KIT_ROOT` that record their argv and print a line the writer relays:

- a malformed `release  ` line for `verdict_flow.py select`;
- a `verdict: remote-ci · GREEN · ...` line for `verdict_backends.py read`;
- the existing held rows for `remote_verdict.py`.

Assert that each stub was called and that its relayed line was printed. Observe RED with each of the three fallback lines cut in turn.

**Left-shift.** The arms are the gate. The class is `refusal-branch-with-no-arm`.

## LOW

### L1 — Check 6's "exclusion UNAVAILABLE" line has no arm

**Where:** `tools/unattended/check-unattended.sh@8906171c:895` · finding 8 · LOW

**What is wrong.** `check_witness_sha` prints `check 6 exclusion UNAVAILABLE` when no advertised default-branch tip resolves. The string appears in no test file. The matching lines of checks 23 and 24 each have an arm. The `tDead` block covers only a remote that answers.

**Consequence.** The branch fails closed today, so nothing wrong passes. If return code 2 were ever treated as derived LANDED, check 6 would exclude every LANDING record with a dead witness whenever the remote does not answer. No arm would go red.

**Fix (judged SOUND by the skeptic).** Extend the `tDead` block with the unreachable-remote setup of the check 23 and 24 arms, which points the origin's symbolic HEAD at a missing ref. Over two such records, assert that check 6 still names `$c6_dead` as unresolved and that `check 6 exclusion UNAVAILABLE` prints once. Observe RED on a copy whose `_cw_dl` = 2 branch returns 0.

**Left-shift.** The arm is the gate. The class is `refusal-branch-with-no-arm`.

### L2 — Unit 7's spec does not hold its last three deviations

**Where:** `memory/builds/dRedeemedHarness/spec/2026-12-24-spec-TOOL-dRedeemedHarness-7.md@3c0e08dd:358` · finding 10 · LOW

**What is wrong.** Deviations 28, 29 and 30 each record `Follow-through: usage spec-revised`, but the spec is CLOSED at rev-2 and folds none of them.

- AC4 requires `read 0` on every host. The built arm ignores a failed open under MSYS and Cygwin.
- "Files touched" omits two ledgers the pass changed.

The other ten units each folded theirs.

**Consequence.** The closed spec states a stronger property than its arm proves. A reader would take the fetch stamp as proven readable on every host, although the held runner is Windows. Behaviour does not change. The loosening itself is already tracked for filing; this item is the spec text alone.

**Fix (judged SOUND by the skeptic).** Add a rev-3 to unit 7's spec that folds deviations 28, 29 and 30:

- state in AC4 and S4 that a failed open counts only outside MSYS and Cygwin;
- add `memory/project/spawn-idiom-sites.txt` and `memory/project/untouched-long-blocks.txt` to Files touched;
- add the revision-log entry.

**Left-shift.** A records check could refuse a CLOSED spec when a deviation of its unit says `spec-revised` and the revision log does not name that deviation. Until then the class `amendment-leaves-its-other-half-standing` covers it.

## Refuted findings and twins

The skeptics refuted findings 2, 3 and 4, and no item above counts them. None describes the same defect as a confirmed finding, so no twin is flagged.

review-shape kind=diff-review round=1 intensity=full at=synth raw=10 confirmed=7 refuted=3 merged=0 unverified=0 blocker=0 high=0 medium=5 low=2 agents=11 out-tokens=99622 trigger=owed shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/unattended/check-unattended.sh@8906171c:1557 | medium | medium | confirmed | Read tools/unattended/check-unattended.sh@8906171c:1555-1561. The regex takes any round number and any tracked path, and nothing compares the number with the record's other rounds. I ran that regex on a record with rounds 1 and 2 followed by `round 1 · owner-stop · record README.md`: it set stop=README.md, and `git ls-files` lists README.md, so rv_stop stays set. scan_chain_rounds then turns every lost audited id into `aside++` instead of a fault. derive_chain_verdict accepts the same row through pathre and stores ruled[1]. It answers owner-stop only on ruled[N] with N the highest round, here 2, so it goes on to read the audited ids and can answer STOP clean from them. This contradicts the diff's own rationale that the verdict answers STOP from that row before it reads the ids, and it makes the printed announcement false. The base loop (base lines 1401-1451) has no stop handling and faults such a record, so the diff introduced the gap. The verb always writes last+1 and a path directly under prompts/, so only a hand-appended row reaches it, which contains the effect. The fix restores agreement with ruled[N] and the verb's path rule, and leaves the join running in every other case. Rows the verb writes still pass it. | sound | - | class:two-answers-to-one-question |
| 2 | correctness | tools/unattended/check-unattended.sh@8906171c:4574 | medium | - | refuted | Pre-existing. The supersession arm's `id_in "$rs_now" "$rssucc" && continue` is byte-identical at the base (base line 4469). The described scenario was already silent there. The base ADD arm (4429-4434) did extract the title-only successor id, but `item supersede ... -> $rsid` excused it. The base RETIRE arm (4454-4462) excused the predecessor by its supersede row. So the same record (supersede A -> B, with B named only in A's title) passed check 24 before this diff, which neither introduced the miss nor made it newly reachable. The new comment `EACH ARM READS A ROW'S OWN ID ... in scan_rescope_gaps` describes the two arms inside that function, the ADD and RETIRE arms, not the separate supersession loop below it. The proposed own-id test would itself cure the arm. | sound | a-spelling-change-strands-its-readers | - |
| 3 | correctness | tools/unattended/unattended.sh@be7fe8df:9445 | medium | - | refuted | PRE-EXISTING. The code reads as described, but `id_in "$_cf_base" "$_cf_id" \|\| _cf_added=1` is byte-identical at base 0639f352 (tools/unattended/unattended.sh@be7fe8df:9447 there), and `id_in` itself is unchanged. The claimed harm is also the same at base: a unit added mid-run with no add row, named only by a baseline title, left `_cf_added=0`, so the spec-run test and the missing-row refusal were skipped and the unit was carried. What the diff adds is a disagreement between readers, and it makes the harm smaller. At base check 24's ADD arm passed the unit (`id_in "$rs_was"`) and `--rescope --act add` refused the row, so nothing caught it. Now check 24 demands the row, the verb accepts it, and condition 2 then takes the correct refusal through `_cf_addrow`. The library comment states the remaining split accurately. The residue is worth an ask, but it is not a defect this diff introduced or made reachable. Fix: it cures this site and breaks no caller, because bare ids still answer. It leaves the same title-mention membership test at tools/unattended/check-unattended.sh@8906171c:4574 and at tools/unattended/unattended.sh@be7fe8df:9344 in `check_spec_run`. | instance | a-spelling-change-strands-its-readers | - |
| 4 | seams | tools/unattended/check-unattended.sh@8906171c:4574 | medium | - | refuted | PRE-EXISTING. My probe of `id_in` on the quoted row returned 0, and `verb_rescope` checks only the shape of the successor, so the gap is real. But the arm is unchanged from base 0639f352 (tools/unattended/check-unattended.sh@8906171c:4467-4470 there), including `id_in "$rs_now" "$rssucc" && continue`. The claimed scenario passed silently at base too: the RETIRE arm accepted the supersede row, the ADD arm accepted B through the `supersede ... -> B` row, and this arm took the title mention as the landed successor. The diff neither introduced it nor made it reachable. The new comment 'EACH ARM READS A ROW'S OWN ID, on both sides, in `scan_rescope_gaps`' is limited to that function, which holds only the ADD and RETIRE arms. Spec unit 3 S4 likewise covers 'both of its arms' and does not promise the supersession arm. Fix: it cures this arm, but the same title-mention membership test stays at tools/unattended/unattended.sh@be7fe8df:9445 and tools/unattended/unattended.sh@be7fe8df:9344. | instance | - | - |
| 5 | verification | tools/unattended/check-unattended.sh@8906171c:866 | medium | medium | confirmed | I read every check 2 chain arm in check-unattended.test.sh. Rounds from write_round_fixture are committed at 2026-11-02T12:00Z beside a row stamped 01:00Z that day. write_second_run_round commits its round on 11-22 after rows of 11-02 and 11-21. The AC7 arm that restamps its row to 11-20 later plants a second row stamped 11-02T01:00Z. So k is always set before `if (k == 0) k = e` runs. I extracted scan_chain_rounds and ran it on a round dated 11-02 with one row stamped 11-03 counting 2 blockers and 3 highs. The shipped code faults the round. With the fallback line cut it prints only `0 0`, with no fault and no attended count. The diff added this fallback and the shipped code is correct, so the effect is limited to a missing regression arm. Fix: restamping CR_ROW1 after the round is a shape AC7 already uses, and AC1 shows the verb accepts zero counts beside that row. The proposed hit goes red when the fallback is cut. | sound | refusal-branch-with-no-arm | class:refusal-branch-with-no-arm |
| 6 | verification | tools/unattended/check-unattended.sh@8906171c:1559 | medium | medium | confirmed | The tracked-file test on rv_stop sits in the check 2 chain loop of check-unattended.sh. The only owner-stop arms in check-unattended.test.sh (lines 2000-2008) commit CR_STOP before adding the stop row, and no arm cites an untracked or missing record. Deleting the guard therefore changes no arm's result. I ran scan_chain_rounds with a non-empty stop: the audited-ids fault becomes a set-aside count, and with an empty stop the fault returns. So this guard is all that holds a hand-written stop row citing a missing file. The verb's own ls-files check never sees such a row. The shipped code is correct and only the arm is missing. The proposed fix is unsound because of its placement. With CR_STOP removed before the S2 round is appended, the untracked guard blanks rv_stop in the following arm too. That arm's stated failing case, a stop read from anywhere in the record, would then still produce CR_LOST, so the arm could no longer fail for it. | unsound | refusal-branch-with-no-arm | class:refusal-branch-with-no-arm |
| 7 | verification | tools/unattended/unattended.sh@be7fe8df:15616 | medium | medium | confirmed | Read in source: the five fallbacks are at unattended.sh 14517, 14544, 15509, 15558 and 15616. A grep of the test files finds no assertion on 'gates-green: releases', 'verdict slot', 'quarantined leg' or 'no pin is read', and write_flake_releases and write_pin_ask are named in no arm. Both write_held_asks doubles (unattended.test.sh 18779 and 18892) print the absolute $h9_kit or $h9b_kit, so the -f test is true and the fallback is skipped. The inherited-red fixture declares no HELD_CI_WORKFLOW, so write_held_asks returns DARK there before it resolves a kit. resolve_kit_dir prints a repo-relative path, so losing a fallback breaks the reader whenever cwd is another repository, and it is only announced, at return 0. AC2 of the unit 10 spec is a grep count, not a behavioural check. Fix judged unsound: in the inherited-red block the kit sits outside the fixture, so derive_manifest_rel returns the bare 'gate-legs.json', while the fixture's manifest is at $TOOL_REL/gate-legs.json. select therefore refuses and exits 2 even with the fallback intact, 'verdict_flow.py select at' is printed, and the proposed miss would red on correct code. The positive lines it asks for do not exist either: write_pin_ask is silent for any verdict other than remote-ci, and a select that releases nothing prints nothing. I read this from source and ran no suite. | unsound | refusal-branch-with-no-arm | class:refusal-branch-with-no-arm |
| 8 | verification | tools/unattended/check-unattended.sh@8906171c:895 | low | low | confirmed | The branch at check-unattended.sh 893-896 is new in this diff. 'check 6 exclusion UNAVAILABLE' appears in no test file; the only matches for the UNAVAILABLE line in check-unattended.test.sh are checks 23 and 24 (4424, 5441, 5454). The tDead block (6917-6925) runs only with a resolvable advertised tip, unpushed and then pushed, so check_derived_landed answers 1 and then 0 and never 2. The present code is correct, since it falls through to return 1 and the caller fails, so this is a coverage gap on a path that fails closed today. Fix judged sound: the check 23 and 24 arms already reach this state by pointing the origin's symbolic HEAD at a missing ref, committed LANDING records take check_derived_landed to return code 2, two records exercise the once-only guard, and the still-reds assertion fails if code 2 is treated as landed. | sound | refusal-branch-with-no-arm | class:refusal-branch-with-no-arm |
| 9 | intent | memory/guides/SESSION-KICKOFF.md:6 | medium | medium | confirmed | Replayed C5's git reads from source (skills/session-kickoff/manifest-check.sh@4206dc7c:4585-4612), without running the gate. At 710c050890 the stamp is `@ 5b43d7bfff`. `rev-list -1 5b43d7bfff..710c050890 -- <watch>` gives 719f94720d. Only 0639f35227 and 96b4f31baf touch the last-audit line in that range, and 719f94720d is an ancestor of neither, so C5 fails. 96b4f31baf did stamp `@ 6c3742bf65`, and the merge dropped that stamp. The diff changes four code lines of the watched manifest-check.sh, and unit 2's spec, lines 196-199, promises the re-stamp. push-main.sh's header says the mint does not re-stamp. The effect is a loud red leg at the close, so it is contained. The fix places a value-changing stamp commit after W with an ancestor sha, which is what C5 requires; it is the only manifest and the only dropped stamp. | sound | - | gate:kickoff-manifest ratchet |
| 10 | intent | memory/builds/dRedeemedHarness/spec/2026-12-24-spec-TOOL-dRedeemedHarness-7.md:358 | low | low | confirmed | The unit 7 spec is CLOSED at rev-2, and its revision log ends at rev-2 with no mention of deviations 28 to 30. All three records exist, depart from rev-2, and say `Follow-through: usage spec-revised`. AC4 (line 358) requires `read 0` with no host exception, while the built arm sets dt_o=0 under msys/cygwin and skips failed opens. Files touched (lines 303-309) lists five paths, yet commit 0239c82d9d also changed spawn-idiom-sites.txt and untouched-long-blocks.txt. The other ten specs each have a later revision entry that folds their departures. The tracked note covers the loosening and its ask, not the unfolded spec. This is record text only, with no behaviour change. The fix folds all three deviations, which is every unfolded instance in the build. | sound | amendment-leaves-its-other-half-standing | class:amendment-leaves-its-other-half-standing |
