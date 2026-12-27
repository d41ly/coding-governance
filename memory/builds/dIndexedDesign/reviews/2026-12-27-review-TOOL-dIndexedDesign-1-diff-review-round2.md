**Serves:** diff-review TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53
**Caused-by:** TOOL-dIndexedDesign-1

# dIndexedDesign: Tier-2 closing diff review, round 2

*2026-12-27. Adversarial pass over the cumulative diff landing on main: five finder lenses (gov-reviewer), four skeptic batches told to refute each finding (gov-skeptic), and one synthesis (gov-synthesizer). The range holds the fix pass that answered round 1. Each `<path>@<sha8>:<line>` below pins the file's blob at the reviewed tip. PINNED at that tip.*

Reviewed range: ca70ced9af1aa662e6cb16ea093094dba0c3cd2a...dd2d4fd10ade0c10ce82868e0d732242ed0397db. ROUND: 2.

## Verdict: CLEAN WITH FIXES

No blocker. One high and three medium items stand, covering eight confirmed findings.

- Three of the four items come from one repair, round 1's M5 fix. It made a BLOCKED spec audit hold only the units its blockers name.
- H1 is that repair failing open. A `**Specs:**` line the reader cannot understand releases the unit the audit blocked.
- M1 is the same function failing closed. A merged blocker holds every unit the audit pinned, so M5's stall is still open.
- Fix H1 and M1 in one edit of `read_blocked_units`, because each changes the test the other relies on.
- Fix M2 after them, since it routes a second reader through the same function.
- M3 is separate: round 1's M14 fix reached one budget row of the several it named.

## Review shape

Intensity full, raw 11, confirmed 8, refuted 2, merged 1, unverified 0 (0 uncertain), precision 0.82.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 3 | 2 | 1 | 0 | 0 | 0 | 0.67 |
| seams | yes | 3 | 2 | 1 | 0 | 0 | 0 | 0.67 |
| verification | yes | 2 | 1 | 0 | 1 | 0 | 0 | 1.00 |
| intent | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 0 blocker, 1 high, 3 medium, 0 low (4 items).

Tally by raw confirmed finding: 0 blocker, 2 high (ids 1, 8), 6 medium (ids 2, 3, 5, 7, 10, 11), 0 low, 8 in total.

Every binding grade is kept. Id 2 was graded high by its finder and medium by its skeptic, and medium binds.

## Run integrity

- Lenses: 5/5 returned, 0 died. Skeptic batches: 4/4 returned, 0 died.
- 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 1 duplicate refutation counted as a merged confirmation (id 9, a duplicate of id 7), 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 6 judged sound (ids 1, 3, 5, 7, 10, 11), 1 judged UNSOUND (id 2), 1 judged INSTANCE-ONLY (id 8), curing the cited instance and leaving its class standing, 0 with none proposed, 0 not judged. The unsound fix is replaced below by the skeptic's corrected one, and the instance-only fix by the skeptic's class-level one.
- Severity on confirmed findings: 0 ungraded by the skeptic, 1 re-graded by the skeptic (id 2).
- Unverified findings: none. 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: supplied for security, correctness, seams, verification and intent.
- Intent: 6 spec documents supplied as `specs`.
- Checklist: 103 items, acquired by the harness from `--for-diff ca70ced9af1aa662e6cb16ea093094dba0c3cd2a..dd2d4fd10ade0c10ce82868e0d732242ed0397db`, each assigned to exactly one of 5 lenses: security 21, correctness 21, seams 21, verification 20, intent 20.
- By design: 1 invariant from the checklist's by-design block.
- Refuted findings shown: 2. Same-address pairs shown: 0. No twin is flagged. Id 4 concerns another function. Id 6 concerns the hold a BLOCKED `coverage-lens` record places on its units, which spec 16 S9 states outright. M1 and M2 concern `spec-audit` records.
- Dispositions: unclassed `refuse`. 103 class slugs were handed, and 261 leg names were read from tools/gate-legs.json.
- Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer.

No lens, batch or verdict was lost, so the finding set is whole. The one non-zero integrity counter is the merged duplicate, and it removes nothing.

## High

### H1. A blocker's `**Specs:**` line that cannot be read releases the unit it was meant to hold (ids 1, 8)

**Where:** `tools/memory-tree/gen_build_index.py@bd3f5b12:4410` (id 1) and `tools/memory-tree/gen_build_index.py@bd3f5b12:4409` (id 8), both in `read_blocked_units`. The effect is at line 4443, in `read_lens_readings`.

**What is wrong:** the function promises None, which means "hold every unit this audit pins", wherever the blocked units cannot be told apart. It does not keep that promise. It counts any `**Specs:**` line under a blocker heading as resolved, and it takes every space-separated token as a unit id. Nothing compares a token with the id grammar or with the audit's pins. Four shapes get through:

- A foreign token. `A-x-1@rev-2`, `A-x-1.`, `**T-a-1**` and `none` each came back as a set holding that text, which matches no unit.
- A good id beside a bad one. `T-a-1; T-a-2` gave `T-a-1;` and `T-a-2`.
- A wrapped line. `T-a-1,` with `T-a-2` on the next line gave `T-a-1` alone.
- Two lines under one blocker and none under a second. The count is one tally for the whole record, so the bare second blocker passes unseen.

**Consequence:** `unit in named` is false for the contradicted unit, so its revision is recorded as covered. `--design-exit` prints no `blocked` line for it, and the Design exit and `--dispatch` then accept a spec that a BLOCKED audit found contradictory. The failure is silent. At the base the same record held every pinned unit, and spec 16 S9 requires that wherever the named units cannot be told. The path is narrow, because the synthesis prompt fixes the exact form of the line. The harness checks the returned `specs` array, but nothing checks the report line this reader parses.

**Fix (id 1's proposal, judged SOUND, with the skeptic's class-level fix for id 8):**

- Pass in the record's pinned ids and the build's known unit ids.
- Join a `**Specs:**` line's continuation lines up to the next blank line.
- Strip backticks and commas, then require every token to be a known unit id. Return None if any token is not.
- Return None if a blocker's line names no pinned unit.
- Count at most one line per blocker item heading, and return None if any blocker item has no resolved line.
- Keep a completeness check against the shape line's blocker count, in the form M1 gives.

Id 8's finder proposed counting a line once it names one known id. That cures the cited instance alone, since the unit behind an unreadable second token would still be released.

One point needs a choice. The class-level fix also strips `@rev-<N>` and trailing punctuation, yet both findings' arms expect `<id>@rev-1` to hold every pinned unit. Those two cannot both hold. Leaving such a token unnormalised satisfies the arms and is the stricter reading.

**Left-shift gate:** arms in `build-index selftest`, beside the M5 arms of `test_coverage_region`, each expecting every pinned unit to be blocked. Plant `ARCH-dAlpha-1@rev-1`, `none`, `ARCH-dAlpha-1;`, one good id beside one unknown token, a wrapped line, and two lines under one blocker with a second blocker bare. See each one red on the present code first.

## Medium

### M1. A blocker item that merges findings holds every unit the audit pinned (ids 2, 5, 10)

**Where:** `tools/memory-tree/gen_build_index.py@bd3f5b12:4411`, the return of `read_blocked_units`.

**What is wrong:** the function compares two counts in different units. It counts `**Specs:**` lines, and the synthesis writes one of those per report item. It compares them with the shape line's `blocker=`, which `tier2-review.template.js` tallies over raw confirmed findings. When one item covers two blocker findings, one line is fewer than two blockers. The function then answers None although the item names its units.

**Consequence:** every unit the audit pinned reads `blocked` at the Design exit. The audited hand-out in `unattended-build.template.js` works from the dispositions instead, so it orders a revision bump only for the units the blockers name. It then orders the dispatch of the rest, which the driver refuses under `design.coverage refuse`. That is the stall round 1's M5 was filed for.

- Merging is common. Of 10 committed spec audits with two or more blockers, 9 have fewer blocker items than that count. (PINNED at the review.)
- The effect is contained. It refuses loudly and certifies nothing wrong, and this repository's `coverage = "warn"` masks it today.
- The present arm with a tally of 2 beside one line is described as "a blocker that names no unit". It therefore asserts the wrong answer for a merged item.

**Fix (the skeptic's correction for id 2, whose own proposal was REJECTED):** compare items with items, and keep the fail-closed cases.

- Count the item headings directly under the outermost BLOCKER heading, and not deeper sub-headings.
- Return None when there is no such item.
- Return None when any item has no well-formed `**Specs:**` line of its own.
- Return None when the shape line's blocker count is unreadable, or smaller than the number of blocker items.
- Where the item headings list raw ids, return None if they total fewer than the raw blocker count.
- Otherwise return the union of the named ids.

The fixes of ids 5 and 10 were judged SOUND, and they agree with this. Id 5's is sound in its second form, one `**Specs:**` line required per blocker item. Id 10 adds a backstop: where the record cannot be told apart, the hand-out names every pinned unit the reader would hold.

**Left-shift gate:** three arms in `build-index selftest`. One merged item with `blocker=2` must hold only the unit it names, and it is red on the present code. Two items with one lacking its line must hold every pinned unit. A BLOCKED record with no blocker item must hold every pinned unit. The class needs an entry of its own, `counts-compared-across-two-units`: a completeness test must count its two sides over one population.

### M2. `--design-exit` and `--audit-pins` disagree on which units a BLOCKED audit holds (ids 3, 7)

**Where:** `tools/memory-tree/gen_build_index.py@bd3f5b12:4525`, in `cmd_audit_pins` (id 3), and `tools/workflows/unattended-build.template.js@ea3b3634:3976`, the hand-out's bump order (id 7). The rendered `unattended-build.js` carries the same lines.

**What is wrong:** this diff narrowed `read_lens_readings` to the units the blockers name. `cmd_audit_pins` still marks a unit `blocked` from the record's `## Verdict:` alone, whichever unit the blocker names. At the base the two readers agreed. Spec 38 S26 states the record-wide rule, and spec 16 S8 and S9 do not reconcile the two.

**Consequence:** one Design exit asks both. Take a Tier-2 unit that shares a BLOCKED audit with the unit its blocker names. The coverage read clears it. Under `design.handoff = ready-plus-audit`, `check_handoff_unit` then refuses it and asks for a revision and a second audit. The hand-out gives that unit no bump, so it orders a dispatch the driver refuses. The only way out is a needless revision of an unaffected spec. The reach is limited: one shipped preset sets that value, this repository and the catalogue default use `derived-ready`, and the result is a loud refusal and never a wrong pass.

**Fix (judged SOUND by the skeptic, both findings):**

- Have `cmd_audit_pins` call `read_blocked_units` for a record whose verdict is BLOCKED. Mark a unit `blocked` only where the answer is None or contains it.
- Pass a record with no readable shape line as an unknown count. The function answers that with None, so older audits still hold every pinned unit.
- Update the docstring and amend spec 38 S26 to match.
- If the wider hold is wanted under `ready-plus-audit`, keep it, and have the hand-out name those units and order their revision and re-audit.

**Left-shift gate:** one arm in `build-index selftest` that hands both readers the same BLOCKED audit, pinning two units and naming one, and requires the same answer from each. `--audit-pins` must print `blocked` for the named unit and `current` for the other.

A third finding, id 9, named this same defect at `tools/memory-tree/gen_build_index.py@bd3f5b12:4443`. Its skeptic judged it a duplicate of id 7, and the harness counts it as merged. It takes no grade and no disposition here.

### M3. Round 1's budget fix reached one suite, and this range grows the others again (id 11)

**Where:** `tools/run-gates/selftest-budgets.txt@b502fa1b:159` (`spec-tokens self-test`). The same holds for lines 104 (`memory-hygiene self-test`), 164 (`tier2-review self-test`), 193 (`unattended playbook selftest`) and 194 (`unattended-build self-test`), and for the driver shard rows from line 169.

**What is wrong:** round 1's M14 fix said to time or scale each grown suite and re-declare its row, starting with `build-index selftest`. This range moved that row and `loop position fixtures`, and no other. The same range raises the assertion floors of the suites left behind: 350 to 352 in check-spec-tokens, 121 to 133 in check-playbook, and 5033 to 5040 in the driver suite. The fix brief's item 9 narrowed the work to `build-index selftest`, and no deviation record says the other rows are owed. (PINNED at the review.)

**Consequence:** each stale row's evidence describes a smaller suite than the one that runs. The `spec-tokens self-test` row still reads 130 from an 80s reading, while its new arm copies three kits and builds a cold tag index. A budget can be breached with no regression behind it. The skeptic did not time the arms, so a breach is possible and not shown. (PINNED at the review.)

**Fix (judged SOUND by the skeptic):** re-declare each of those rows and the driver shard rows. Use one timed run at the close, or a PINNED proxy from the arms' own timings, as the `build-index selftest` row did. Name TOOL-dIndexedDesign-16 and TOOL-dIndexedDesign-46 as the units that added the arms. If the narrowing stands, write a deviation record against M14 that names the rows still owed.

**Left-shift gate:** extend `every held leg is budgeted, every budget row resolves` to print each budget row whose suite's assertion floor rose since the row last moved. Round 1 suggested a check of this kind for M14, and the class has now recurred in the pass that answered it.

review-shape kind=diff-review round=2 intensity=full at=synth raw=11 confirmed=8 refuted=2 merged=1 unverified=0 blocker=0 high=2 medium=6 low=0 agents=10 out-tokens=102969 trigger=owed shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=- count=2 state=-

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/memory-tree/gen_build_index.py@bd3f5b12:4410 | high | high | confirmed | I re-ran the probe with count 1. `T-a-1@rev-1`, `none` and `**T-a-1**` each came back as a one-token set that matches no unit. `T-a-1; T-a-2` gave {'T-a-1;','T-a-2'}. A line wrapped after `T-a-1,` gave {'T-a-1'} only. Lines 4408-4411 count any matched line towards `held` and never check a token against the id grammar or the pins. Line 4443 then records a unit missing from that set as False, and `cmd_design_exit` (line 4484) reads False as covered and prints no line. The function is new in this diff; the base held every pinned unit of a BLOCKED audit. Spec 16 S9 requires holding every pinned unit where the named ones cannot be told. The harness checks the returned `specs` array with PIN_ID, but nothing checks the report line this reader parses. The path is narrow, because the prompt fixes the exact line form, but it fails open and silently. The fix covers foreign tokens, wrapped lines and lines naming no pinned unit, and prose running on from the line fails closed. | sound | ledger-token-wrapped-across-a-line-joins-nothing | class:parser-drops-rows-it-cannot-place |
| 2 | correctness | tools/memory-tree/gen_build_index.py@bd3f5b12:4411 | high | medium | confirmed | In `tier2-review.template.js`, lines 4068-4073 tally `verifiedCounts.blocker` over raw confirmed findings, and line 4143 renders the shape line from it. The synthesis prompt allows several findings in one item and asks for one `**Specs:**` line per item. My probe of one BLOCKER item headed (ids 1, 2) with one Specs line returned None for count 2 and {'T-x-1'} for count 1. A fully addressed merged blocker therefore holds every pinned unit. The aPrunedIndex 2026-11-26 round 1 spec audit shows such merging, with ids 8 and 12 in one HIGH item. The new hand-out's `held` list names only the units the dispositions address, so it orders a dispatch of a sibling unit that the driver refuses. The effect is over-holding, so it fails closed and is contained: medium, not high. The fix as worded returns None only when a blocker item lacks its line. That drops the existing guard for a report where no blocker item is found, so such a BLOCKED audit would return an empty set and cover every unit. | unsound | - | new:counts-compared-across-two-units |
| 3 | correctness | tools/memory-tree/gen_build_index.py@bd3f5b12:4525 | medium | medium | confirmed | `cmd_audit_pins` (lines 4520-4527) marks a unit `blocked` from the record's verdict alone. `read_lens_readings`, narrowed by this diff, blocks only the units the blockers name. At the base both blocked every pinned unit, so this diff introduced the disagreement, although the `--audit-pins` refusal itself is unchanged. In `unattended.sh`, `check_handoff_units` reads `--audit-pins` under `ready-plus-audit`, and `check_handoff_unit` refuses `blocked` with 'revise and re-audit'. A Tier-2 unit that no blocker names is therefore cleared by the coverage read and refused by the hand-off. The new `bumpOrder` leaves that unit out, so the hand-out orders a dispatch the driver refuses. Reach is limited: the catalogue default and this repo's own policy are `derived-ready`, one preset sets `ready-plus-audit`, and the result is a refusal, not a wrong pass. The fix routes the second reader through the same function. A record with no readable shape line has to be passed as an unknown count, which that function answers with None, so older audits still hold every pinned unit. | sound | - | class:two-guards-one-question-two-answers |
| 4 | correctness | tools/memory-tree/tree_lib.py@b0b4656e:1418 | medium | - | refuted | Pre-existing, so out of scope. I ran check_symbol_defined from the base blob (ca70ced9) and from head on the shell probes under .sh, .bash and an extensionless shebang path, and on the exports.foo and obj.foo probes under .js, .mjs and .ts. Every cited form returns False at both. The diff only widened recognition: plain `F=1` in a .sh file went from False to True. No probed form regressed and none became newly reachable. check_reuse_scout would already have reported `defines it nowhere` for these forms at the base. The base docstring's not-checked list did not name them either. | sound | - | - |
| 5 | seams | tools/memory-tree/gen_build_index.py@bd3f5b12:4411 | medium | medium | confirmed | Reproduced. A record with one BLOCKER item merging ids 3 and 7 and one Specs line gives None from read_blocked_units for count 2, and {'TOOL-a-1'} for count 1. tier2-review writes one `**Specs:**` line per item, but tallies blockers as perRaw.BLOCKER over raw confirmed ids, and its prompt says it counts raw findings and never items. So `held >= int(count)` compares items with findings. On None, read_lens_readings holds every unit the audit pins. This function and the audited hand-out branch are both new in the diff. The hand-out orders bumps only for units in the disposition's specs, then dispatch of the rest, which --design-exit reports as blocked and exits 1 under refuse. The only arm with a tally of 2 describes it as a blocker that names no unit, so the merged case is untested. The effect is contained: it fails closed and stalls the run, and certifies nothing wrong. The fix is sound in its second form, one Specs line per item under the blocker heading, because that no longer compares against the raw tally. | sound | - | new:counts-compared-across-two-units |
| 6 | seams | tools/workflows/unattended-build.template.js@ea3b3634:3948 | high | - | refuted | Pre-existing and stated as design. At the base, read_lens_readings already set blocked for every unit a BLOCKED coverage-lens record pins, and a later CLEAN reading at the same revision did not clear it. The coverageReading hand-out already carried the same `Fold each contradiction it confirms into the spec it names` text followed by `Then:` the dispatch. The diff changed that branch only in its condition (report to !clean) and narrowed only spec-audit records. Spec 16 S9 states the behaviour outright: a coverage-lens record whose verdict is BLOCKED blocks every unit it pins. The stall is real in principle, but this diff neither introduced it nor made it reachable. On the fix: its first option reuses read_blocked_units, which compares item lines with a raw-finding tally, so a merged blocker would still hold every pinned unit. | instance | - | - |
| 7 | seams | tools/workflows/unattended-build.template.js@ea3b3634:3976 | medium | medium | confirmed | I read both readers. `read_lens_readings` sets a unit blocked only where `named is None or unit in named`. `cmd_audit_pins` sets `held[path]` from `## Verdict:` alone, so every unit pinned at the header revision reads `blocked`. `check_handoff_unit` refuses a Tier-2 READY unit reading `blocked` under `ready-plus-audit`, and presets.toml sets that value in one preset. The new `held`/`bumpOrder` code in the template orders a bump only for units the taken blockers name. Its comment relies on `--audit-pins` for those units, but it gives an unnamed, unmoved unit no order. The base already refused B's dispatch, but the split between the two readers and the partial bump order come from this diff. Unit 38 S26 states the record-wide rule, and nothing in unit 16 S8/S9 reconciles the two. The refusal is loud and needs a non-default policy value, so the effect is contained. The fix is sound: one function answers for both readers, falls back to holding every pinned unit, and a joint arm holds them together. | sound | - | class:two-guards-one-question-two-answers |
| 8 | verification | tools/memory-tree/gen_build_index.py@bd3f5b12:4409 | high | high | confirmed | I imported the function read-only and called it with count 1. `A-x-1@rev-2` returned {'A-x-1@rev-2'}, `A-x-1.` returned {'A-x-1.'} and `none` returned {'none'}; none of these is None. The code increments `held` for any matching line under a BLOCKER heading and never compares tokens with the pins, so `unit in named` is False for every pinned unit. The reading is then recorded unblocked and `--design-exit` admits the unit. `held` is also one global tally, so two lines under one blocker cover for a bare second blocker. The base held every pinned unit, so this diff introduced the defect. The M5 arms plant only one well-formed id and a tally that is too high. The path is narrow: the synthesis prompt orders exact bare ids, and the records I listed under memory/ follow that form. The proposed fix still counts a line that names one known id beside a token it cannot join, so the unit behind that second token is still released. | instance | - | class:parser-drops-rows-it-cannot-place |
| 9 | verification | tools/memory-tree/gen_build_index.py@bd3f5b12:4443 | medium | - | refuted | duplicate of id=7. It names the same defect: `cmd_audit_pins` holds the whole record while `read_lens_readings` is unit-scoped, so the hand-out's bump order leaves the unnamed unit refused by `check_handoff_unit` under `ready-plus-audit`. I verified the behaviour in the code under id 7. The proposed fix is the same and is sound. | sound | - | - |
| 10 | intent | tools/memory-tree/gen_build_index.py@bd3f5b12:4411 | medium | medium | confirmed | I read `read_blocked_units` (tools/memory-tree/gen_build_index.py@bd3f5b12:4396-4415). It returns the named set only when `held >= int(count)`, where `held` counts one `**Specs:**` line per report item. `count` is the shape line's `blocker=`, which tier2-review.template.js fills from `verifiedCounts`, the raw confirmed findings by grade (lines 4068-4072, rendered at 4143). The synthesis prompt orders one item per defect and one Specs line under each BLOCKER or HIGH item, so any merge gives held < count. I called the function on one BLOCKER item `(ids 3, 9)` with `**Specs:** A-x-1`: count 2 returned None, count 1 returned {'A-x-1'}. `read_lens_readings` turns None into `blocked` for every pinned unit. The hand-out builds `held` from `dispositions[].specs` and orders bumps only for named units, so an unaffected unit is held and never named. That is the stall round 1's M5 fix was meant to remove ('an unaffected unit at an unchanged revision reads as covered'). Merging is common: committed audits with blocker=2, 3, 4, 5, 7 and 8 show 1, 1, 1, 2, 5 and 4 blocker items. Holding every unit is a documented fallback for 'cannot be told', but a merged item names its units, so it can be told. The function and its count test are new in this diff. The refusal is loud and this repo's `coverage = warn` masks it, so the effect is contained. The fix is sound: a per-item test matches how the report is written, still holds every unit when an item lacks its line, and the two proposed arms separate the cases. | sound | - | new:counts-compared-across-two-units |
| 11 | intent | tools/run-gates/selftest-budgets.txt@b502fa1b:159 | medium | medium | confirmed | The range diff of selftest-budgets.txt changes two rows only, `build-index selftest` and `loop position fixtures`. Rows 104, 159, 164, 193 and 194 and the driver shard rows are untouched. `spec-tokens self-test` still reads 130 from 'worst of 6 readings 80s'. The same range raises the assertion floors of these suites: check-spec-tokens 350 to 352, check-playbook 121 to 133, unattended.test.sh 5033 to 5040 with shard 3 at 619 to 626, and others 1202 to 1232, 686 to 695 and 1326 to 1354. The new spec-tokens arm copies three kits, creates a repository and builds a cold tag index. The new playbook arm runs four rounds of driver writes, each with a set check. Round 1's M14 fix says to time or scale 'each grown suite' and names these rows. The fix brief's item 9 narrows it to `build-index selftest` alone, and the builder's log records only that row. I found no deviation record or run row saying the others are owed. I did not time the arms, so a breach is possible but not shown. The proven defect is stale budget evidence and an unrecorded narrowing of an accepted fix, both contained to a cost verdict. The fix is sound: it covers every named row and the driver shards by a method the file already uses, or records what is still owed. | sound | budget-row-not-remeasured-after-added-arms | class:budget-row-not-remeasured-after-added-arms (PINNED at the review.) |
