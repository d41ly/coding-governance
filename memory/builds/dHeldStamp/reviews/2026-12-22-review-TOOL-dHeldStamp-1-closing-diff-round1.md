**Serves:** diff-review TOOL-dHeldStamp-1
**Caused-by:** TOOL-dHeldStamp-1

# Closing diff review, round 1: TOOL-dHeldStamp-1, a re-render keeps the base's stamp on a row a merge dropped

Tier-2 · 2026-12-22 · on `branch/heuristic-mccarthy-5d62e1` · adversarial fan through `tier2-review.js`: 5 finder lenses (`gov-reviewer`), 3 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). The diff 743781bd..eec3edf5 spans 19 files, +1276/−6. `positional.write_list` now gives a key the working list lacks the count and values that the rows at `coverage_join.resolve_compare_base`'s sha hold for it. Only a key that base lacks takes HEAD's sha and `seeded`. A new `held` plant in `tools/playbook/code_enrich.py` reproduces the dropped-row merge. Every line ref below is pinned to the blob at the reviewed sha `eec3edf5`.

**Reviewed range:** `743781bdbfaffc60927c2d522bcbbff459826f26...eec3edf56fd59e54c91d64772522df639a12ddbd`. **ROUND 1.**

## Verdict: CLEAN WITH FIXES

No confirmed finding is a blocker or a high. One item is MEDIUM: the `held` plant cannot tell a carried count or disposition from the HEAD fallback's. Two items are LOW: a README sentence and a spec scope line each claim more than the code or its arms deliver. The shipped `write_list` carry is judged correct in all three items.

## Review shape

Intensity **full** · raw **3** · confirmed **3** · refuted **0** · merged **0** · unverified **0** (0 uncertain) · precision **1.00**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| correctness | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| verification | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |

No two confirmed findings describe one defect, so the 3 confirmed findings form **3 items**. Ids 2 and 3 both concern what the `held` plant observes, but they are separate defects. Id 2 is an arm that cannot see two of the three carried fields. Id 3 is a scope line that claims arms the spec's own section 4 disowns.

Adjudicated, by item: **0 BLOCKER · 0 HIGH · 1 MEDIUM · 2 LOW** (3 items).
Adjudicated, by raw confirmed finding: **0 BLOCKER · 0 HIGH · 1 MEDIUM · 2 LOW** (3 findings).

Every id keeps its bracketed binding grade. I re-grade none.

No twin flag is raised, because no refuted finding was shown.

## Run integrity

- Lenses **5/5** returned, **0 DIED**.
- Skeptic batches **3/3** returned, **0 DIED**.
- **0** contradictory verdicts were demoted to unverified.
- **0** orphaned duplicate refutations were demoted to unverified.
- **0** duplicate refutations were counted as merged confirmations.
- **0** spurious verdicts were discarded, and **0** duplicates were found.
- Fixes on confirmed findings: **3** judged sound (ids 1, 2, 3), **0** judged UNSOUND, **0** judged INSTANCE-ONLY, **0** none proposed, **0** NOT JUDGED.
- Severity on confirmed findings: **0** UNGRADED by the skeptic, **0** RE-GRADED by the skeptic.
- Unverified findings: **0** answered UNCERTAIN by a skeptic, **0** with no usable verdict.
- Lens notes: none were supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: 1 spec document was supplied as `specs`, beside the range's commit messages.
- Checklist: 32 items, acquired by the harness from `--for-diff 743781bdbf..HEAD`. Each was assigned to exactly one of 5 lenses: security 7, correctness 7, seams 6, verification 6, intent 6.
- By design: the caller's byDesign.
- Refuted findings shown: 0. Same-address pairs shown: 0.
- Dispositions: unclassed values are refused. 32 class slugs were handed, and 258 leg names were read from `tools/gate-legs.json`.

Every integrity count is zero where it must be, so the run is complete. The zero yield of the security and seams lenses is evidence for those lenses' shares only.

## MEDIUM

### M1 — the `held` plant cannot see a carried count or disposition (id 2)

- **Where:** `tools/playbook/code_enrich.py@eec3edf5:609`, the expected tuples of `check_held` (lines 563-616). The carry under test is `tools/playbook/positional.py@eec3edf5:198`, `base[k][:2]`.
- **What is wrong:** Spec S1 promises that a key the working list lacks takes the base row's count, sha and disposition, and says AC1, AC2, AC3 and AC5 observe it. Every expected tuple in the plant (`at_c0`, `at_m1`, `at_c3`) is `("1", <sha>, "seeded")`. The one base row the plant carries, `a.py::h`, was itself written as count 1 and `seeded`. Those are the values the HEAD fallback writes, so the "main's row" arm tells base from fallback by sha alone. The mutant `(1, (base[k][1][0], "seeded"))` in place of `base[k][:2]` passes all five arms.
- **Consequence:** The shipped carry is correct, so no wrong result ships today. A future regression that keeps the sha but drops the count or disposition goes unnoticed. The callers that inherit `write_list` hold many non-`seeded` rows: `memory/project/positional-refs.txt` has 35834 `seeded` rows and hundreds of `widened:<record>` rows, and `unpinned-facts.txt` has the same mix. Under the mutant, a `widened:` row that a `merge=ours` merge dropped comes back as `seeded`. The seed-laundering leg reads that as a re-seeded row, which is the false red this unit exists to prevent. The callers' fixtures have no remote and read no base, so nothing else catches it.
- **Fix (judged SOUND by the skeptic):** In step 2 or 4 of `check_held`, give the committed base row of `a.py::h` a count other than 1 and a disposition other than `seeded`. For example, rewrite h's row at C2 to `2<TAB><m1><TAB>widened:x` before the commit. Then assert that the "main's row" arm reads exactly that tuple. As the staged break the build must observe, replace `base[k][:2]` with `(1, (base[k][1][0], "seeded"))` and confirm that the arm goes red.
- **Left-shift gate:** The leg that runs `--fixture --plant held` (`govkit selfcheck`, per the red-fix commit `5eca406d`) carries the strengthened arm. For the class, add a checklist entry: a fixture row that must be told apart from a fallback holds values that differ from the fallback in every field the carry promises.

## LOW

### L1 — the kit README says a merge re-dates no row, without the in-progress-merge limit (id 1)

- **Where:** `tools/playbook/README.md@eec3edf5:543`.
- **What is wrong:** The sentence added by this diff reads "so a merge or `push-main.sh --prepare` re-dates no row nobody changed", with no qualifier. `coverage_join.resolve_compare_base` (lines 136-169) computes `merge-base HEAD <remote>/<branch>` and never reads `MERGE_HEAD`. During an uncommitted merge, HEAD is still the branch tip, so the base is the old fork point. A row main added after the fork, which `merge=ours` just dropped, is absent from that base and takes HEAD's sha and `seeded`. That is the re-dating this unit removes. The spec records this limit in section 4, "What this does not check", bullet 2. Once the merge is committed, the merge base is main's tip and the claim holds, and `--prepare` commits its merge before it renders.
- **Consequence:** Code behaviour is unaffected. A reader of the kit README will take a `run-gates.sh --regen` run mid-merge, for example while resolving a conflict, as safe when it still re-dates main's rows.
- **Fix (judged SOUND by the skeptic):** Narrow the README sentence to match the spec: "so a committed merge, or `push-main.sh --prepare`, which commits its merge before it renders, re-dates no row nobody changed; a render while a merge is still in progress reads the fork point as its base and still stamps HEAD's sha on a row main added after it". The alternative is to close the gap in `read_base_list`. When `git rev-parse -q --verify MERGE_HEAD` resolves, read the base rows at `MERGE_HEAD`, or at the merge base of the tip and `MERGE_HEAD`. Add a plant step that runs `run_population_write` with `MERGE_HEAD` set to C2 and HEAD at the pre-merge branch tip, and assert that h reads M1.
- **Left-shift gate:** If the code route is taken, the plant step above lands in the `held` plant. Otherwise no leg reads this prose. The class is on the checklist already, as `a-merge-of-the-default-branch-read-as-additions`, and this instance can be added to its record.

### L2 — spec S2 says AC4 observes four fallbacks; its arms stage two (id 3)

- **Where:** `memory/builds/dHeldStamp/spec/2026-12-22-spec-TOOL-dHeldStamp-1.md@eec3edf5:36`. The unexercised branches are the `except ValueError` at `tools/playbook/positional.py@eec3edf5:169` and the unparsable-base path of `read_base_list` (from line 161).
- **What is wrong:** S2 lists four fallbacks (no base, no home at the base, a base home that does not parse, a failing rename read) and says all four are "Observed by AC4". AC4 names only the no-base and no-home arms. `check_held` returns the rows no base, main's row, held row and no home. None of them stages a malformed base list or a failing rename read. Deleting the `try/except` in `read_base_list` leaves `--fixture --plant held` green on every row. Section 4 of the same spec, line 166, admits the gap: "no plant stages them".
- **Consequence:** The code behaves as designed, so this is a documentation inconsistency. A reader of the scope list is told those two fallbacks are covered. If they regress, a rename collision or a failing `git diff -M` would make every `write_list` caller (`code_enrich`, `gov_tag`, `writing_practice`, `positional`) exit 2. That breaks S2's "refuses nothing new", and no arm would notice.
- **Fix (judged SOUND by the skeptic):** Take one of two routes. (a) Reword S2: "Observed by AC4 for no base and no home; the unparsable-base and rename-failure fallbacks are unobserved (§4)". (b) Add a plant row that points `fx/main` at a commit whose pending list holds a malformed row, and assert exit 0 with HEAD's sha. The build then stages the break (remove the `except ValueError`, or make `read_base_list` refuse on None) and watches that row go red.
- **Left-shift gate:** Under route (b), the `held` plant carries the row. The class is on the checklist already, as `observed-by-claim-no-arm-discharges`, and this instance can be added to its record.

review-shape kind=diff-review round=1 intensity=full at=synth raw=3 confirmed=3 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=1 low=2 agents=9 out-tokens=55742 trigger=owed shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | correctness | tools/playbook/README.md:543 | low | low | confirmed | This diff added the sentence at tools/playbook/README.md (eec3edf5, lines ~541-543): 'so a merge or `push-main.sh --prepare` re-dates no row nobody changed'. It is unqualified. coverage_join.resolve_compare_base (lines 136-169) computes `merge-base HEAD <remote>/<branch>` and never reads MERGE_HEAD. During an uncommitted merge HEAD is still the branch tip, so the base is the fork point, and a row main added after the fork still takes HEAD's sha. The unit's own spec says so in 'What this does not check', bullet 2: 'A render run while a merge is in progress ... still takes HEAD's sha. `--prepare` commits its merge before it renders'. Once the merge is committed, the merge-base is main's tip and the claim holds. The overstatement is therefore only in the docs: the README states the rule without the limit its spec records. Code behaviour is unaffected, so the grade is low. | sound | a-merge-of-the-default-branch-read-as-additions | class:a-merge-of-the-default-branch-read-as-additions |
| 2 | verification | tools/playbook/code_enrich.py@eec3edf5:609 | medium | medium | confirmed | Read check_held at code_enrich.py@eec3edf5:563-616. The expected tuples are at_c0, at_m1 and at_c3, all ('1', <sha>, 'seeded'). The only base row the plant carries is a.py::h, and the earlier run_population_write wrote it as count 1 and seeded before c2 committed it. So the 'main's row' arm compares base values that are the same as the HEAD fallback's count and disposition. The fallback differs only in sha, and that is the one field the arm tells apart. In positional.py write_list, a mutant `base[k][:2]` -> `(1, (base[k][1][0], 'seeded'))` would still give ('1', m1, 'seeded') for a.py::h and pass all five arms. Spec S1 promises a carry of count, sha and disposition, and says AC1/AC2/AC3/AC5 observe it, so the plant does not check what the spec says it checks. The shipped write_list code is correct: it uses base[k][:2], so no wrong result ships today. The defect is a verification gap that would let a future regression on non-seeded rows (widened:...) pass. That makes it a contained, real defect. | sound | - | new:fixture-value-equals-the-fallback-it-must-tell-apart |
| 3 | intent | memory/builds/dHeldStamp/spec/2026-12-22-spec-TOOL-dHeldStamp-1.md:36 | low | low | confirmed | At eec3edf56f, spec lines 36-37 say S2 covers four fallbacks (no base, no home, a base home that does not parse, a failing rename read) and that all four are 'Observed by AC4'. AC4 (spec ~243-246) only names the 'no base' and 'no home' arms. Its red-when case is a refusal on None, and nothing in it raises ValueError. check_held in tools/playbook/code_enrich.py returns four rows: no base, main's row, held row and no home. None of them stages a malformed base list or a failing rename read, so the `except ValueError: return {}` at tools/playbook/positional.py@7e1d417e:167-170 and the unparsable-base path are never exercised. Spec section 4, 'What this does not check' (line 166), admits this: 'no plant stages them'. So S2's coverage claim contradicts the spec's own section 4. The code behaves as designed and only the scope line misstates its coverage, which makes this a documentation inconsistency: low. | sound | observed-by-claim-no-arm-discharges | class:observed-by-claim-no-arm-discharges |
