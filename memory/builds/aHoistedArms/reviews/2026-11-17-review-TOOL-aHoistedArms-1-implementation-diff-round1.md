**Serves:** diff-review TOOL-aHoistedArms-1 TOOL-aHoistedArms-2 TOOL-aHoistedArms-3
**Caused-by:** TOOL-aHoistedArms-1

# Implementation diff review, round 1: build aHoistedArms

Node `a` · 2026-11-17 · Tier-2 · on `branch/hungry-bassi-25c45f` · adversarial fan through `tier2-review.js` (5 finder lenses, then 3 skeptic batches, then this synthesis). The subjects are three units. TOOL-aHoistedArms-1 adds `tools/unattended/check-driver-populations.sh`, its sibling suite and its bar leg, and deletes the driver suite's three text-comparison copies. TOOL-aHoistedArms-2 adds `KEEPALIVE_INTERVAL=""` to the driver's init block. TOOL-aHoistedArms-3 adds `record-round` and `wake` to the hostile-value matrix.

**Reviewed range:** `a13fb796f864a31b57d288596d4447c4c9468d9c...76d287f9e8f2006856446f783fd533c4585b6938`. **ROUND 1.**

## Verdict: CLEAN WITH FIXES

No confirmed finding is a blocker or HIGH. The checker's reads are correct on today's inputs, and nothing in the range can make the bar pass falsely today. Two of the checker's seven liveness refusals have no arm, so a regression in either would go unseen and leave the bar certifying parity it did not check (M1). The parity read rejects a verb row placed last in `PARITY_ROWS`, which gives a latent false red (M2). Unit 3's new matrix arms are not counted in the shrink-only floors (M3). One whitespace edit falls outside unit 3's scope (L1).

## Review shape

- Intensity full. Raw 6, confirmed 6, refuted 0, merged 0, unverified 0 (0 uncertain). Precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| verification | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |

- Adjudicated tally by item: 0 BLOCKER, 0 HIGH, 3 MEDIUM, 1 LOW, which is 4 items.
- Adjudicated tally by raw confirmed finding: 0 BLOCKER, 0 HIGH, 5 MEDIUM (ids 1, 2, 3, 4, 5), 1 LOW (id 6), which is 6 findings.
- I made one merge at write time. Ids 1, 4 and 5 describe one defect, the two unarmed refusals, from three lenses, all at MEDIUM. They form item M1, and each id keeps its binding grade. I re-grade nothing.
- No refuted finding was shown, so no twin is flagged.
- The seams lens returned zero findings. All five lenses returned, so that zero is a real result for this run.
- Intent input: 3 spec documents supplied as `specs`, beside the range's commit messages.

## Run integrity

- Lenses 5/5 returned, 0 DIED. Skeptic batches 3/3 returned, 0 DIED.
- 0 contradictory verdicts demoted to unverified. 0 orphaned duplicate refutations demoted to unverified. 0 duplicate refutations counted as merged confirmations. 0 spurious verdicts discarded. 0 duplicates.
- Fixes on confirmed findings: 3 judged sound (ids 2, 3, 6), 3 judged UNSOUND (ids 1, 4, 5), 0 INSTANCE-ONLY, 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 0 RE-GRADED by the skeptic.
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Roles: finders gov-diff-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer.
- Checklist: 70 items, acquired by the harness from `--for-diff a13fb796f864a31b57d288596d4447c4c9468d9c..HEAD`, 14 per lens across 5 lenses.
- By design: the caller's byDesign, plus 1 invariant from the checklist's by-design block.
- Refuted findings shown: 0. Same-address pairs shown: 0.
- Dispositions: unclassed refuse. 70 class slugs handed. 176 leg names read from `tools/gate-legs.json`.
- Every count above is zero where it must be, so this run is complete.

## MEDIUM

### M1. Two of the checker's liveness refusals have no arm (ids 1, 4, 5)

Grades: id 1 MEDIUM, id 4 MEDIUM, id 5 MEDIUM, all binding.

- **Where:** `tools/unattended/check-driver-populations.sh@803e3ab3:51-52`, the refusal for a missing or empty `VERBS_SLUG=`/`VERBS_INLINE=` line. `tools/unattended/check-driver-populations.sh@803e3ab3:62`, the refusal for a `PARITY_ROWS` block with no closing line (awk exit 4). The suite's arms are at `tools/unattended/check-driver-populations.test.sh@6ef3cc94:67-76`.
- **What is wrong:** The sibling suite's `check_refusal` stages five edits: the `PARITY_ROWS` opening renamed, the `--attest` usage line deleted, the example truncated, `_rf_matrix` renamed and the `MEMORY_ROOT` opening renamed. None stages a renamed or empty verb line, and none stages an unclosed `PARITY_ROWS` block. Both refusals are new in this diff. The checker header's "EACH INPUT IS A PROBE" list, the suite header ("each liveness refusal"), spec S4 ("Observed by AC5") and spec S10 all claim the two refusals are observed. AC5's five edits omit them.
- **Consequence:** Either refusal can be deleted with every arm still green. Without the verb-line guard, a renamed `VERBS_SLUG=` line makes the parity loop run over zero verbs, and the checker prints its clean line with `parity 0 verb(s) rowed` and exits 0. Without the exit-4 case, the awk reads to EOF, so `rows` holds the rest of the suite and `| <verb> ` matches almost any verb. In both cases the bar leg certifies parity it did not check. A skeptic ran the verb-line probe on a scratch copy and got the REFUSED line with rc=2, so the refusal works today. The defect is the missing regression guard, so the effect is contained.
- **Fix (the skeptics judged the finders' fix UNSOUND; this is their corrected fix):** Add two `check_refusal` arms.
  1. On `unattended.sh`, apply `s/^VERBS_SLUG=/VERBS_SLUGX=/`. Expect `driver-populations: REFUSED — parity: no VERBS_SLUG= or VERBS_INLINE= line`.
  2. On `unattended.test.sh`, apply `/^PARITY_ROWS="/q`, which cuts the file off after the opening line. A skeptic observed rc=2 and `the PARITY_ROWS block has no closing line` from this edit. The id-1 skeptic's alternative, `/^a malformed SPEC_FOLD_CUTOFF, rc 2 /,$d`, deletes from the last row to EOF and serves equally.

  Do not strip the closing quote from the last row. A skeptic ran that edit and the checker printed its clean line with rc=0, because the awk runs on to the next line that ends in a quote. Raise the sibling suite's `FLOOR_ASSERTIONS` from 22 to 26. Move the selftest-budgets estimate basis from ten runs to twelve. Revise AC5 so it lists seven edits. Observe each arm red against a scratch checker with its refusal removed, then green.
- **Left-shift gate:** Teach the `harness arms (fail branches armed or pinned)` leg to read this checker. Every `REFUSED —` message it emits should need a matching literal in `check-driver-populations.test.sh`. Then a refusal added without an arm reds on the bar.

### M2. The parity read misses a verb row that closes the `PARITY_ROWS` block (id 2)

Grade: id 2 MEDIUM, binding.

- **Where:** `tools/unattended/check-driver-populations.sh@803e3ab3:57`, the awk that reads the block, and `:92`, the member test.
- **What is wrong:** The awk prints the closing line with its `"` kept. A last row ending `| --overlaps"` therefore normalises to `| --overlaps" `. The member test at `:92` looks for `| --overlaps ` and misses it. The deleted suite arm grepped the shell value with `\| *<verb>( |$)`, where the quote is already gone and `$` accepts a verb at the end of the value. So the new checker disagrees with the rule it replaced.
- **Consequence:** This produces a false red on the merge bar. A finder moved the `overlaps | : | --overlaps` row to the end of the block on a scratch copy. The suite still ran that row, but the checker exited 1 with `parity: the verb --overlaps has no row in PARITY_ROWS — add one`. The message tells the author to add a row that already exists. Today's last row has no verb (`a malformed SPEC_FOLD_CUTOFF`), so the defect is latent. It fires when a new verb's row is appended at the end of the table, which is the natural place to add one. It can never produce a false pass.
- **Fix (the skeptic judged it SOUND):** On the closing line, strip the unescaped closing quote before normalising. For example, place `if ($0 ~ /"$/ && $0 !~ /\\"$/) { sub(/"$/, "", line); c = 1 }` ahead of the gsub and print, then exit after printing. Add an arm to `check-driver-populations.test.sh` that seeds a copy whose last `PARITY_ROWS` line is a verb row ending in `"` and asserts exit 0. Observe that arm red against the current checker first. Raise the suite's floor by the arm's count, on top of M1's raise.
- **Left-shift gate:** Add a checklist entry: a reader of a quoted shell block must treat the closing line's delimiter as outside the value. Back it with the arm above, which pins the last-row case.

### M3. Unit 3's new hostile-value arms are not counted in the floors (id 3)

Grade: id 3 MEDIUM, binding.

- **Where:** `tools/unattended/unattended.test.sh@73f5ec3f:20075` (`FLOOR_ASSERTIONS`) and `tools/unattended/unattended.test.sh@73f5ec3f:20272` (`FLOOR_SHARD_2`).
- **What is wrong:** Commit e9a69d940 (TOOL-aHoistedArms-3) adds `record-round` and `wake` to `_rf_matrix` and `run_hostile_verb`. It also adds a per-form `record-round` `same` arm, a second `_rf_exempt` member that the exemption loops iterate, and an unconditional `hit` after `bcopen`. That is about 25 executed assertions in region two. The commit leaves every `FLOOR_*` line alone, and spec 3 never mentions a floor. The only floor edits in the range are TOOL-aHoistedArms-1's LOWERED lines (3406->3351, 737->700, 229->211), which subtract the deleted arms. The LOWERED comment says the figure was "counted off the checker's own clean line; no suite ran", so it was never checked against an executed count.
- **Consequence:** Unit 3's block can be stranded by an early `continue`, a case that skips the two verbs, or a block moved past an exit, and the suite still meets 3351/211. This is the failure the `FLOOR_ASSERTIONS` header says the pin exists to catch. The effect is limited to future regression detection.
- **Fix (the skeptic judged it SOUND):** Count TOOL-aHoistedArms-3's executed assertions from the loop at `:4598-4660`, the exemption loops and the S5 hit. Raise `FLOOR_ASSERTIONS` and `FLOOR_SHARD_2` by that count, with a RAISED line naming TOOL-aHoistedArms-3. Confirm the figure with the main loop's region-two shard run at the close. As a probe, drop `record-round` and `wake` from `_rf_matrix` on a frozen clone and confirm shard 2 reds on the floor.
- **Left-shift gate:** Add a bar check that a commit adding assertion calls to `unattended.test.sh` also carries a RAISED floor line, or names a LOWERED line whose count was taken from an executed run. Until that exists, keep this in the project's checklist under budget-row-not-remeasured-after-added-arms.

## LOW

### L1. A whitespace edit to the `rescope)` row falls outside unit 3's scope (id 6)

Grade: id 6 LOW, binding.

- **Where:** `tools/unattended/unattended.test.sh@73f5ec3f:4572`.
- **What is wrong:** e9a69d940 removed one space from the padding of the untouched `rescope)` row in `run_hostile_verb`. Its neighbours (`record-round`, `wake`, `close`) keep the wider padding. Spec 3's S1-S5 do not ask for this edit.
- **Consequence:** None at runtime. The row no longer lines up with its neighbours, and the diff carries a line no scope item asked for.
- **Fix (the skeptic judged it SOUND):** Restore the original padding: `    rescope)      run --rescope tRun ...`.
- **Left-shift gate:** Run a whitespace-only-hunk check at self-review (`git diff -w` against `git diff`) before a unit's commit, so a hunk that changes only whitespace and sits outside the spec's scope is seen before review.

review-shape kind=diff-review round=1 intensity=full at=synth raw=6 confirmed=6 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=5 low=1 agents=9 out-tokens=73851
review-round round=1 limit=- prior=- count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/unattended/check-driver-populations.sh@803e3ab3:52 | medium | medium | confirmed | In tools/unattended/check-driver-populations.test.sh@6ef3cc94:61-76, check_refusal stages exactly five edits: the PARITY_ROWS opening, the --attest usage line, the example floor, the _rf_matrix line and the MEMORY_ROOT opening. No arm stages an empty or renamed VERBS_SLUG=/VERBS_INLINE= line (the refusal at checker :51-52), and none stages a PARITY_ROWS block with no closing line (the case-* branch at :62). Both refusals are new in this diff. Either could be deleted with every arm still green, and the header's 'EACH INPUT IS A PROBE' list names both. The effect is contained: the refusals themselves are present and correct today, and only their regression guard is missing. | unsound | refusal-branch-with-no-arm | class:refusal-branch-with-no-arm |
| 2 | correctness | tools/unattended/check-driver-populations.sh@803e3ab3:57 | medium | medium | confirmed | At checker :57 the awk prints the closing line with its quote kept, so a last row ending '\| --overlaps"' normalises to '\| --overlaps" '. The member test at :92 needs '\| --overlaps ' and so misses it. The verbs on VERBS_SLUG/VERBS_INLINE (tools/unattended/unattended.sh@b6431ebf:117,120) are '--x' tokens, so the claim holds as stated. The base suite's arm grepped the shell value with '\\| *$_pt_v( \|$)', where the quote is already gone, so the new checker does disagree with the rule it replaced. Today the last row is the 'a malformed SPEC_FOLD_CUTOFF' row, which has no verb, so the defect is latent. It is reachable when a verb row is appended at the end of the table, and it gives a false red that asks for a row that already exists. It can never produce a false pass, so the effect is contained. | sound | - | new:closing-delimiter-read-as-part-of-the-last-row |
| 3 | verification | tools/unattended/unattended.test.sh@38d29292:20075 | medium | medium | confirmed | e9a69d940 (TOOL-aHoistedArms-3) adds record-round and wake to _rf_matrix and to run_hostile_verb. It also adds a per-form record-round `same` arm, a second _rf_exempt member that the exemption loops iterate, and an unconditional `hit` after `bcopen`. All of this is in region two. The commit leaves every FLOOR_* line alone, and spec -3 never mentions a floor. The diff's only floor edits are TOOL-aHoistedArms-1's LOWERED lines: 3406->3351, 737->700 and 229->211. These subtract the deleted arms and do not add back unit 3's arms. Every other arm in this file carries a RAISED line, and the floors sit near the counted figure (spec -1 line 147: 'the floor carries no headroom'). So unit 3's block can be stranded and the suite stays at or above 3351/211. This is the exact failure the FLOOR_ASSERTIONS header says the pin exists to catch. The effect is contained to future regression detection, so it is medium. | sound | budget-row-not-remeasured-after-added-arms | class:budget-row-not-remeasured-after-added-arms |
| 4 | verification | tools/unattended/check-driver-populations.test.sh@6ef3cc94:75 | medium | medium | confirmed | check-driver-populations.sh has refusals at :52 (the VERBS_SLUG/VERBS_INLINE read) and :62 (awk exit 4, no closing line). The sibling suite's five check_refusal arms (:67-76) cover neither. The suite header (:9, 'each liveness refusal') and spec S10 ('stages each break and each liveness refusal') both claim full coverage, and the spec's own probe table lists the VERBS row. AC5's five edits simply omit that row. I re-ran the VERBS probe on a scratch copy with `s/^VERBS_SLUG=/VERBS_SLUGX=/`. It printed the REFUSED line with rc=2, so the branch works today, but nothing pins it. The checker still works, so the effect is contained: medium. The fix is unsound because of its second edit. I ran `/^a malformed SPEC_FOLD_CUTOFF, rc 2 /s/"$//` on a scratch copy and the checker printed its clean line with rc=0. The awk just runs on to the next line that ends in a quote, so the proposed arm would fail. | unsound | - | class:refusal-branch-with-no-arm |
| 5 | intent | tools/unattended/check-driver-populations.sh@803e3ab3:51 | medium | medium | confirmed | Confirmed. Spec S4 (spec-TOOL-aHoistedArms-1.md:54-56) says every input has a liveness refusal and that AC5 observes it. The §4 Output table (lines 190-198) lists five probes, and two of them are the missing VERBS_SLUG=/VERBS_INLINE= line and the PARITY_ROWS block with no closing line. The suite's five check_refusal arms (check-driver-populations.test.sh) only rename PARITY_ROWS, delete the --attest line, truncate the example to 20 lines, rename _rf_matrix and rename MEMORY_ROOT. Two of those (the truncation and the MEMORY_ROOT rename) hit the init-block row. So the refusal at tools/unattended/check-driver-populations.sh@803e3ab3:51-52 and the exit-4 branch at :62, both added in this diff, never run red. The effect is contained: the refusals are simple code and the other probes are covered. That makes it medium. | unsound | - | class:refusal-branch-with-no-arm |
| 6 | intent | tools/unattended/unattended.test.sh@38d29292:4572 | low | low | confirmed | Confirmed. The range diff of tools/unattended/unattended.test.sh shows the untouched rescope row of run_hostile_verb changed from `    rescope)      run --rescope` to `    rescope)     run --rescope`, one space fewer. Its neighbours (record-round, wake, close) keep the wider padding. Spec 3's scope did not ask for this edit. It is whitespace only and changes no behaviour. | sound | - | new:edit-outside-the-unit-scope |
