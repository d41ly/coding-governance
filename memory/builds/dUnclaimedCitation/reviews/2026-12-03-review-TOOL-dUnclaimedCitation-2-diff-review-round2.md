**Serves:** diff-review TOOL-dUnclaimedCitation-2 TOOL-dUnclaimedCitation-1
**Caused-by:** TOOL-dUnclaimedCitation-2

# Tier-2 diff review, round 2 — the `claims` row filter in `read_own_slug_homes` has no arm

Provenance: written by the gov-synthesizer role. The findings come from five gov-reviewer lenses and the verdicts from four gov-skeptic batches.

Range reviewed: ec543e4b98538699daedb0317640b0f529cf1ee3...5a6d5e0284408cb3be52d3b3b344d84b2fe93b51 (round 2)

## Verdict: CLEAN WITH FIXES

There is 1 item, and it holds 1 raw confirmed finding: 0 blockers, 0 highs, 1 medium and 0 lows. No finding blocks the merge. The one medium is a filter term that no persistent arm exercises.

## Review shape

Intensity full: raw 4, confirmed 1, refuted 3, merged 0, unverified 0 (0 uncertain), precision 0.25. Counted by item, the tally is 1 item (MEDIUM 1). Counted by raw confirmed finding, it is 1 finding (medium 1).

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| correctness | yes | 1 | 0 | 1 | 0 | 0 | 0 | 0.00 |
| seams | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| verification | yes | 2 | 1 | 1 | 0 | 0 | 0 | 0.50 |
| intent | yes | 1 | 0 | 1 | 0 | 0 | 0 | 0.00 |

### Run integrity

- Lenses: 5/5 returned and 0 died. Skeptic batches: 4/4 returned and 0 died.
- Verdict hygiene: 0 contradictory verdicts and 0 orphaned duplicate refutations were demoted to unverified. 0 duplicate refutations were counted as merged confirmations. 0 spurious verdicts were discarded, and there were 0 duplicates.
- Fixes on confirmed findings: 1 judged sound, 0 judged UNSOUND, 0 judged INSTANCE-ONLY and 0 with no fix proposed. 0 were NOT JUDGED (an unjudged fix is the finder's proposal and nothing more).
- Severity on confirmed findings: 0 left UNGRADED by the skeptic (an ungraded finding is bound at the finder's grade), and 0 RE-GRADED.
- Unverified findings: 0 answered UNCERTAIN and 0 with no usable verdict.
- Lens notes: none were supplied, so every lens ran on the kit's generic brief.
- Roles: the finders were gov-reviewer, the skeptic batches gov-skeptic, and the synthesis gov-synthesizer.
- Intent: neither `specs` nor `context` was supplied. The lenses had only the range's commit messages to go on.
- Checklist: the harness acquired 33 items from `--for-diff ec543e4b9853..HEAD` and assigned each to exactly one of the 5 lenses: security 7, correctness 7, seams 7, verification 6, intent 6.
- By design: none was supplied. There was no caller byDesign, and the block held 0 entries.
- Shown to the synthesis: 3 refuted findings and 0 same-address pairs.
- Dispositions: unclassed values are refused. 33 class slugs were handed, and 234 leg names were read from tools/gate-legs.json.

All counters are zero and every lens and batch returned, so the run is complete.

## Items

### MEDIUM 1 — no arm exercises the `CLAIMS_KINDS` name test in `read_own_slug_homes` (finding 3)

- **Where:** tools/memory-tree/record_kinds.py@0c56370f:421
- **What is wrong:** This diff added the `r.get("name") in CLAIMS_KINDS` term to `read_own_slug_homes`. That term is how TOOL-dUnclaimedCitation-2 S1 keeps a misdeclared row from changing check 13 while the registry is red. No persistent arm reaches it:
  - The `claims-on-spec` plant (tools/memory-tree/record_kinds.py@0c56370f:2259 and 2523) only greps `check_row`'s red text.
  - The fixture `--check` never calls `read_own_slug_homes` or check 13.
  - The corpus-ids selftest writes `claims = "own-slug"` only on the `log` row (tools/memory-tree/corpus_ids.py@f197d2d4:1492).
  - The new `--offenders` arm writes an unparseable registry, so it never reaches the filter.
  - AC6 runs on the real tree, where only the `log` row carries `claims`.

  AC1's one-off probe checks the term, but a probe is not an arm. §7 "What these do not check" does not mention the gap.
- **Consequence:** If the name test were reverted, every suite would stay green. A `claims` line on the `spec` row would then exempt foreign-slug anchors in specs from check 13's collision check until the record-kinds red is fixed. The effect is contained, because `check_row` still reds the misdeclared row through the record-kinds leg, so the tree cannot reach green while the filter is wrong. The exposure is limited to that window.
- **Grade:** medium. This is the binding grade, and the skeptic graded it medium too.
- **Fix (a skeptic judged it SOUND):** Add an arm to `cmd_selftest` in corpus_ids.py next to the AC6 arms. The arm writes a registry whose `spec` row (home `memory/builds/*/spec/*.md`) carries `claims = "own-slug"`, plus a spec that cites `ARCH-tOne-1` under tTwo, and requires that the `ARCH-tOne-1` collision is still reported. The alternative is a unit assertion in record_kinds' `run_selftest` that `read_own_slug_homes([{name: 'spec', home: ..., claims: 'own-slug'}]) == []`. Whichever is chosen, watch it go red with the name test dropped, then restore the term.
- **Left-shift gate:** this is the class "a selector term with no fixture that reaches it". It needs a check that every selector term added to a row filter has an arm feeding it a row that the term alone excludes. Until such a gate exists, add this class to the bug-class checklist as `filter-term-no-fixture-reaches`. Record the arm's seen-red under the `corpus-ids selftest` leg, or the `record-kinds` leg if the unit assertion is chosen.
- **Disposition:** new:filter-term-no-fixture-reaches
- **Twins:** none. All three refuted findings (1, 2 and 4) are about the probe-reading seen-red lines in the TOOL-dUnclaimedCitation-1 ledger, which is a different defect.

review-shape kind=diff-review round=2 intensity=full at=synth raw=4 confirmed=1 refuted=3 merged=0 unverified=0 blocker=0 high=0 medium=1 low=0 agents=10 out-tokens=57972 trigger=- shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=- count=0 state=-

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | correctness | memory/builds/dUnclaimedCitation/build/2026-12-03-build-TOOL-dUnclaimedCitation-1-1-acceptance-ledger.md:58 | high | - | refuted | The consequence the finding claims is pre-existing, not introduced by this diff. I re-ran `seen_red.py --build dUnclaimedCitation --base 0db9b58a` and it exits 0, printing `corpus-ids selftest · d44a3aa4` and `record-kinds · d44a3aa4`. Both hits come from lines that already exist at the base. In `git show ec543e4b9:` of the TOOL-1 ledger, lines 49 and 54 are seen-red lines with red `d44a3aa46`. The three lines the diff adds all carry red `ec543e4b9`, so none of them is the hit, and `run_build` takes the first matching record. Deleting those three lines leaves the output byte-identical, so the diff did not make the certification reachable. Cross-unit joining is also pre-existing. `read_seen_red_records` drops `_unit`, and `derive_owed_gates` deduplicates on the leg tuple. seen_red.py is unchanged in this range, and its docstring says the join is one record per gate (leg), not per arm. TOOL-2's `New arm:` lines resolve to the same `corpus-ids selftest` and `record-kinds` legs that TOOL-1's base spec already owed at lines 364-368, so they add no new owed gate. The 'S2 forbids it' claim does not hold either. S2 binds 'This unit's acceptance ledger', meaning TOOL-2's. §3 of the same spec makes editing TOOL-1's ledger a non-goal, and the three lines were committed in 0db9b58ac, before that spec existed. What remains is a pre-existing filing convention: probe readings written in seen-red grammar. The base ledger already did this with six lines, under a paragraph saying the suites did not run. | instance | - | - |
| 2 | verification | memory/builds/dUnclaimedCitation/build/2026-12-03-build-TOOL-dUnclaimedCitation-1-1-acceptance-ledger.md:58 | high | low | refuted | This is pre-existing, and the three added lines do not cause the result the finding describes. seen_red.py is byte-identical at base ec543e4b9 and at head. derive_owed_gates builds one gate per leg tuple, and run_build accepts any seen-red line for that leg anywhere in the build folder. At base, the -1 spec already has five `New arm:` lines that resolve to the same two legs, `corpus-ids selftest` and `record-kinds`. The base -1 ledger already has five `corpus-ids selftest` seen-red lines and the `record-kinds` line, all with red `d44a3aa46`/`70cd73525`. The -2 spec's eight arms add no new leg tuple. So `--build dUnclaimedCitation` already exits 0 at base, and the finder's own output cites the base line with sha d44a3aa4, not one of the three added ec543e4b9 lines. Deleting lines 58-60 would not change the exit code. Lines 53-54 are base context, not part of this diff. The S2 claim is also wrong. Spec S2 and §7 say "This unit's acceptance ledger", meaning the -2 ledger, files a `corpus-ids selftest` seen-red only from a suite run. The -2 ledger files none under that leg and marks every arm OWED. The -1 ledger lines came from commit 0db9b58ac, before the -2 spec existed, and its text calls each one a probe P1 reading. The real problem is that the join only checks that some line exists for the leg, not which arm it observed. That lives in seen_red.py and was already true at the base. | instance | - | - |
| 3 | verification | tools/memory-tree/record_kinds.py@0c56370f:421 | medium | medium | confirmed | This diff added the `r.get("name") in CLAIMS_KINDS` term to `read_own_slug_homes` (tools/memory-tree/record_kinds.py@0c56370f:421). No arm exercises it, which I checked by reading every arm involved. The `claims-on-spec` plant (tools/memory-tree/record_kinds.py@0c56370f:2259 and 2523) only greps `check_row`'s red text for 'row spec' and 'admitted only', and the fixture `--check` never calls `read_own_slug_homes`. The only `claims` line the corpus_ids selftest writes is on the `log` row (tools/memory-tree/corpus_ids.py@f197d2d4:1492). The new `--offenders` arm writes an unparseable registry ('[[record-kind\n'), so it never reaches the filter. AC6 runs on the real tree, where only the `log` row carries `claims`. Dropping the name test would therefore leave every arm green. The spec's section 7 'What these do not check' says nothing about this gap. The effect is contained: `check_row` still reds a misdeclared row through the record-kinds leg, so the tree cannot reach green while the filter is wrong. The consequence is the window the finder describes, and that is medium. | sound | - | new:filter-term-no-fixture-reaches |
| 4 | intent | memory/builds/dUnclaimedCitation/build/2026-12-03-build-TOOL-dUnclaimedCitation-1-1-acceptance-ledger.md:58 | medium | - | refuted | Pre-existing, and this diff does not make it reachable. Commit 0db9b58ac adds ledger lines 58-60 to the TOOL-1 ledger. At the base, that ledger already filed the probe-only P1 readings at lines 52-56 under `corpus-ids selftest`, with red and green both `70cd73525`. The base prose said these were taken 'through probe P1', and the finder concedes those lines already satisfy the leg. `seen_red.run_build` (tools/memory-tree/seen_red.py@c7a4db60:237-243) takes the first seen-red record for the leg in the build folder and stops there. So `--build dUnclaimedCitation` reads this leg as discharged at the base exactly as it does at the head. The three added lines change no output and add no new reachable consequence. The rule the finder says they break does not cover them. S2 of TOOL-2's spec (spec lines 32-36) is scoped to 'This unit's acceptance ledger', meaning TOOL-2's own. TOOL-2's non-goals (spec line 50) forbid any edit of TOOL-1's acceptance ledger, and TOOL-2's ledger (lines 40-47) does follow S2: it files no probe reading as a `corpus-ids selftest` seen-red. The amended TOOL-1 prose (ledger lines 45-50) also says each line is a probe reading and that every arm's own red stays owed. The defect the finder names is the base's pattern: a probe filed in seen-red grammar, which seen_red.py cannot tell apart because its docstring at lines 30-31 says it never checks an observation. | unsound | - | - |
