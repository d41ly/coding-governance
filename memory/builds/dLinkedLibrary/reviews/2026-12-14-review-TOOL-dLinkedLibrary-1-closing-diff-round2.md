**Serves:** diff-review TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-26 TOOL-dLinkedLibrary-27 TOOL-dLinkedLibrary-28 TOOL-dLinkedLibrary-29 TOOL-dLinkedLibrary-30 TOOL-dLinkedLibrary-31 TOOL-dLinkedLibrary-32 TOOL-dLinkedLibrary-33 TOOL-dLinkedLibrary-34 TOOL-dLinkedLibrary-35 TOOL-dLinkedLibrary-36 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-103 TOOL-dLinkedLibrary-104 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-108 TOOL-dLinkedLibrary-109 TOOL-dLinkedLibrary-110 TOOL-dLinkedLibrary-111
**Caused-by:** TOOL-dLinkedLibrary-1

# Closing diff review, round 2: build dLinkedLibrary's fold since round 1's tip, four inline red fixes

Tier-2 · 2026-12-14 · adversarial fan: 5 finder lenses (gov-reviewer), 3 skeptic batches (gov-skeptic), then this synthesis (gov-synthesizer). The subject is the fold since round 1's tip. Round 1 had no blocker, so this fold fixes none. It carries four inline red fixes:
- e9af0bdd0 rewords three comments for the annotations leg.
- 14ce5fa00 makes the library_views, research_returns and decision_rubric fixtures pass on a locale-codec host, and brings the rubric's pointer row back inside 300 characters.
- a28c8c611 makes the codebase-map gate compare annotations.json through one map_lib renderer.
- e6373e5db makes tag_index register an extractor module in sys.modules before running it.

**Reviewed range:** `fe6968f6f04c7fbfe4f2084f0aa0125a24333411...f4d5ea2353c169f8b88d6a356045193c5a0e35de`. **ROUND 2.**

## Verdict: BLOCKED

One defect, reported by three findings, blocks the fold. Red fix a28c8c611 added the annotations.json row to the repo's own codebase-map gate but not to the template that adopters receive. The two files are no longer byte-identical. The codebase-map kit selftest leg, which the red fix claims to fix, still fails its byte-identity arm. The red-fix record certifies the fix from three arms run by hand, not from the leg. The fix is one line plus a full rerun of the leg, and the skeptic judged it sound.

## Review shape

Intensity **full** · raw **3** · confirmed **3** · refuted **0** · merged **0** · unverified **0** (0 uncertain) · precision **1.00**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| correctness | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| seams | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated, by item: **1 BLOCKER · 0 HIGH · 0 MEDIUM · 0 LOW** (1 item).
Adjudicated, by raw confirmed finding: **1 BLOCKER · 2 HIGH · 0 MEDIUM · 0 LOW** (3 findings).
Ids 1, 2 and 3 describe one defect, so they form one item. Each id keeps its binding grade: ids 1 and 2 are high and id 3 is blocker. The item takes the highest of the three, BLOCKER. No grade is changed here.

No finding was refuted, so no twin is flagged.

## Run integrity

- Lenses **5/5** returned, **0 DIED**.
- Skeptic batches **3/3** returned, **0 DIED**.
- **0** contradictory verdicts demoted to unverified, **0** orphaned duplicate refutations demoted to unverified, **0** duplicate refutations counted as merged confirmations, **0** spurious verdicts discarded, **0** duplicates.
- Fixes on confirmed findings: **3** judged sound, **0** judged UNSOUND, **0** judged INSTANCE-ONLY, **0** none proposed, **0** NOT JUDGED.
- Severity on confirmed findings: **0** UNGRADED by the skeptic, **0** RE-GRADED by the skeptic.
- Unverified findings: **0** answered UNCERTAIN by a skeptic, **0** with no usable verdict.
- Lens notes: none were supplied, so every lens ran on the kit's generic brief.
- Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer.
- Intent: no spec was supplied. `context` was the caller's statement, read beside the range's commit messages.
- Checklist: 53 items, acquired by the harness from `--for-diff fe6968f6f04c7fbfe4f2084f0aa0125a24333411..f4d5ea235`. Each is assigned to exactly one of 5 lenses: security 11, correctness 11, seams 11, verification 10, intent 10.
- By design: none was supplied. There was no caller byDesign, and the block held 0 invariants.
- Refuted findings shown: 0. Same-address pairs shown: 0.
- Dispositions: unclassed values are refused. 53 class slugs were handed, and 242 leg names were read from tools/gate-legs.json.

Every stage returned and every counter that could mark a hole is zero, so this run is complete. The zeros from the security and correctness lenses are evidence of absence, not a gap.

## BLOCKER

### B1 — the annotations.json row reached the installed gate but not its template, and the leg the red fix claims to fix is still red (ids 1, 2, 3)

**Where:**
- `tools/codebase-map/test_codebase_map.py@f4d5ea23:292` (blob 64c9f798) gains `gen_dir / "annotations.json": m.render_annotation_index(),`.
- `tools/codebase-map/test_codebase_map.template.py@f4d5ea23:291` (blob 67991f05, unchanged since base) stops at the CARDS.md row.
- The arm that fails is `tools/codebase-map/selftest.py:2136`, `test_the_gate_and_its_template_are_byte_identical`, registered at selftest.py:1914.
- The red-fix record is `memory/builds/dLinkedLibrary/build/2026-12-14-build-TOOL-dLinkedLibrary-4-red-fix-22.md`, committed in 5e9ecd693.

**What is wrong:** At base fe6968f6 the gate and its template were the same blob, 67991f05, and `cmp` exited 0. Red fix a28c8c611 ("the installed gate compares annotations.json") added the annotations.json row only to test_codebase_map.py. At f4d5ea23, `cmp` reports `differ: char 16485, line 292`, and `diff` shows only that one added line. The red-fix record's Rerun line lists test_codebase_map.py, check_gate_coverage and "the three gate-coverage arms called directly", not the leg. Its Files line leaves out the template.

**Consequence:**
- The `codebase-map kit selftest` leg, which a28c8c611 names as its red fix, now fails on another arm. AC5, the byte-identity arm, asserts `a == b`.
- The record presents that leg as fixed on a rerun that never ran AC5. It certifies what it did not check (id 3, blocker), and it misleads the next change (ids 1 and 2, high).
- adopt-codebase-map.sh:381 copies the template into every adopter. A fresh install therefore gets a gate that never compares annotations.json, although gen_map.py:218 writes it. The adopter's check_gate_coverage then fails with an `uncompared` error. Its remedy, at check_gate_coverage.py:118-120, tells the adopter to copy the tier from the template, which does not have it, so following the remedy cannot clear the error.
- Both copies already left annotations.json out at base. This diff introduced the divergence between them and the red leg.

**Grades:**
- Ids 1 and 2 keep their binding high. A red leg is caught by the bar, not shipped, but the record misleads the next change.
- Id 3 keeps its binding blocker. The red-fix record is a check that certifies a leg green that it never ran.

**Fix (the skeptic judged it SOUND for all three findings):**
1. Add the same `gen_dir / "annotations.json": m.render_annotation_index(),` line to tools/codebase-map/test_codebase_map.template.py after the CARDS.md row, so that the template is byte-identical to the gate again.
2. Add the template to the red-fix record's Files line.
3. Rerun the whole codebase-map kit selftest leg, not individual arms, and write that leg's result as the record's Rerun line. The rerun is a gate, so the main loop runs it at M6.
4. As the probe, `cmp` the two files, then confirm that `test_the_gate_and_its_template_are_byte_identical` passes.

**Left-shift gate:**
- In the `codebase-map kit selftest` leg, add an arm that runs check_gate_coverage against the template alone. A template that leaves out an artifact the engine writes then reds on its own, whatever the installed gate holds.
- As a project checklist entry: a red-fix record's Rerun line names the leg it fixes, run whole. Arms called by hand cannot discharge it.

review-shape kind=diff-review round=2 intensity=full at=synth raw=3 confirmed=3 refuted=0 merged=0 unverified=0 blocker=1 high=2 medium=0 low=0 agents=9 out-tokens=41065 trigger=owed shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=- count=3 state=-

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | seams | tools/codebase-map/test_codebase_map.template.py:291 | high | high | confirmed | The diff introduced this. At base fe6968f6 the gate and the template were byte-identical (cmp of the two `git show` outputs matched). The range changes only tools/codebase-map/test_codebase_map.py, which gains line 292 `gen_dir / "annotations.json": m.render_annotation_index()`. test_codebase_map.template.py stops at the CARDS.md row (line 291), and cmp now reports the files differ at line 292. selftest.py:2136 test_the_gate_and_its_template_are_byte_identical asserts a == b and is registered at selftest.py:1914, so the codebase-map selftest leg that this red fix claims to make green still fails. adopt-codebase-map.sh:381 copies the template, so new adopters get a gate that does not compare annotations.json while gen_map.py:218 writes it. That part is not new: at base, both copies already left annotations.json out while gen_map wrote it. What this diff introduces is the divergence and the red leg. I grade it high rather than blocker: a red gate is caught, not shipped, but the red-fix record misleads by calling the leg fixed, and the template is now out of step with the remedy that check_gate_coverage.py:118-120 points adopters to. | sound | - | gate:codebase-map kit selftest |
| 2 | verification | tools/codebase-map/test_codebase_map.py:292 | high | high | confirmed | I re-ran the evidence. At fe6968f6f the gate and its template have the same blob, 67991f05, and cmp exits 0. At HEAD, cmp reports 'differ: char 16485, line 292' and the template's blob is still 67991f05. Red-fix a28c8c611 added the `gen_dir / "annotations.json": m.render_annotation_index()` row only to test_codebase_map.py; it changed nothing under the template. So this diff introduced the divergence. selftest.py:2136 test_the_gate_and_its_template_are_byte_identical asserts a == b, so the arm fails and the kit selftest leg stays red. The Rerun line of red-fix record 5e9ecd693 says only 'the three gate-coverage arms called directly pass', so it never exercised this arm, yet the record presents the leg as fixed. adopt-codebase-map.sh:381 copies the template, which still lacks the annotations.json comparison. The gate bar would catch the red leg, so this is not shipped silently. Still, the record certifies a fix it never verified, which misleads the next change, so I grade it high. | sound | - | class:hand-named-gate-list-green-while-the-bar-reds |
| 3 | intent | tools/codebase-map/test_codebase_map.py:292 | blocker | blocker | confirmed | I checked this against the trees. At base fe6968f6, tools/codebase-map/test_codebase_map.py and test_codebase_map.template.py are the same blob, 67991f05. At HEAD the gate is blob 64c9f798 and the template is still 67991f05. `cmp` reports 'differ: char 16485, line 292', and `diff` shows only the added `gen_dir / "annotations.json": m.render_annotation_index(),` line. The selftest's test_the_gate_and_its_template_are_byte_identical (selftest.py:2136) requires read_bytes equality, and it is registered in the leg at line 1914. So the codebase-map kit selftest leg that a28c8c611 says it fixed now fails AC5. Adopters still get a template with no annotations.json row, while gen_map writes that artifact. Their freshness gate therefore passes over an annotations.json it never compares, and their check_gate_coverage fails. The red-fix-22 record's Rerun line lists only test_codebase_map.py, check_gate_coverage and 'the three gate-coverage arms called directly', not the leg. Its Files line leaves out the template. This defect comes from this diff. | sound | criterion-asserts-what-its-own-command-cannot-show | class:criterion-asserts-what-its-own-command-cannot-show |
