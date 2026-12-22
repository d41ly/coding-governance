**Serves:** diff-review TOOL-dSummedRow-1 TOOL-dSummedRow-2
**Caused-by:** TOOL-dSummedRow-1

# Closing diff review, round 1: TOOL-dSummedRow-1 and TOOL-dSummedRow-2, merge-rows.py's direction-keyed reconcile rules and their --check grade

Tier-2 · 2026-12-22 · on `branch/nervous-volhard-d6db24` · adversarial fan through `tier2-review.js`: 5 finder lenses (`gov-reviewer`), 4 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). TOOL-dSummedRow-1 resolves a baseline ledger row that both sides of a merge changed by `RECONCILE_RULES`, keyed on the header's direction: `sum`, `lower` or conflict. TOOL-dSummedRow-2 has `merge-rows.py --check` grade those rules and every tracked `merge=rows` path. Line refs are pinned to blobs at the reviewed sha `b5d7aa4a`: `merge-rows.py@cd6ec8b2`, `merge-rows.test.sh@72292c3a`, the acceptance ledger `@b7fef604`.

**Reviewed range:** `847971ea97bd7f48a6eff166312e0600a79e91f5...b5d7aa4a2d8c821eee49efec702a31f2924eff83`. **ROUND 1.**

## Verdict: CLEAN WITH FIXES

No confirmed finding is a blocker or a high. One item is MEDIUM. M1: `sum` and `lower` copy the chosen side's sha and disposition whole, so a field edit the other side made is dropped at rc 0. Four items are LOW. L1 to L3 are new branches that no arm reaches. L4 is an acceptance criterion whose grep cannot go red. The summed count itself is judged correct in every traced case.

## Review shape

Intensity **full** · raw **7** · confirmed **6** · refuted **1** · merged **0** · unverified **0** (0 uncertain) · precision **0.86**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| verification | yes | 4 | 3 | 1 | 0 | 0 | 0 | 0.75 |
| intent | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |

Ids 1 and 2 describe one defect: the field provenance of a reconciled row. Each skeptic's class-level fix names the other's case. They form one item, so the 6 confirmed findings form **5 items**. Ids 4 and 5 share a class but not a defect.

Adjudicated, by item: **0 BLOCKER · 0 HIGH · 1 MEDIUM · 4 LOW** (5 items).
Adjudicated, by raw confirmed finding: **0 BLOCKER · 0 HIGH · 2 MEDIUM · 4 LOW** (6 findings).

Every finding keeps its binding grade.

### Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 4/4 returned, 0 DIED.
- Verdict hygiene: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 3 judged sound, 0 UNSOUND, 3 INSTANCE-ONLY (each cures the cited instance and leaves its class standing), 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 0 RE-GRADED by the skeptic.
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none were supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: no spec was supplied. The context was the caller's statement, read beside the range's commit messages.
- Checklist: 22 items, each assigned to exactly one of 5 lenses: security 5, correctness 5, seams 4, verification 4, intent 4.
- By design: none was supplied, from either a caller byDesign or a block.
- Shown to synthesis: 1 refuted finding and 0 same-address pairs.
- Dispositions: unclassed is `refuse`. 22 class slugs were handed, and 258 leg names were read from `tools/gate-legs.json`.

Every count above that must be zero is zero, so the run is complete.

Twins: none. Refuted id 3 (no arm reaches `lower`'s equal-count tie through `_resolve_lower_count`) and confirmed id 5 (no arm reaches `sum`'s equal-count tie at :992) are different branches of different rules. Id 3 was refuted because its gap predates the diff.

## MEDIUM

### M1. A reconciled ledger row takes one side's sha and disposition whole, dropping the other side's field edit (ids 1, 2)

- **Where:** `tools/memory-tree/merge-rows.py@cd6ec8b2:992`, plus the `lower` arm at `tools/memory-tree/merge-rows.py@cd6ec8b2:997`.
- **What is wrong:** `resolve_ledger_row` computes the count by rule. Line 992 then picks one side (`a if ca == cb else (a if ca > cb else b) if s > co else (a if ca < cb else b)`), and lines 993-995 write that side's fields with only the count replaced. The `lower` rule does the same through `_resolve_lower_count`. Nothing compares the other side's non-count fields with %O's.
- **Id 1, a widen marker dropped (security lens, medium):** %O=5 `seeded`, the branch %A=7 `widened:recA`, main %B=2 `carried:unitB`. The sum is s=7+2-5=4, which is below %O, so b is picked and the row becomes `4 <B sha> carried:unitB`. `legacy_ledger.compare_counts` then sees 4 > main's 2 with no `widened:` disposition and reds `raised`. This fails safe: the gate reds, and the author must re-mark the row by hand. The diff introduced it. At base, the lower-count rule kept B's 2 and never wrote a raise.
- **Id 2, a metadata-only edit lost (correctness lens, medium):** %O=5 `seeded`, %A=5 `deferred:ask-1` (only the disposition changed), %B=4 `cccccccc seeded`. The finder ran `merge()` through importlib. Under `shrink-only` it wrote `p 4 cccccccc seeded`, and the audit line read `0 row conflicts ... 1 reconciled by sum ... clean`. Under `ceiling` it wrote the same row, reconciled by `lower`. %A's `deferred:`/`keep:`/`carried:` disposition, or its rebaselined sha, is silently lost at rc 0. At base the drain case was already lost. The raise case (%B=6) is new: base kept A's row, and `sum` now picks b.
- **Consequence:** the merge certifies a row as cleanly reconciled while one side's field edit is gone. In the widen case the gate reds a widen that has a record behind it. In the metadata-only case a disposition or sha leaves the merged baseline with no marker. The effect is contained to one row's fields, and the count is right.
- **Fix (judged INSTANCE-ONLY by both skeptics; this is the skeptics' class-level fix):** In `resolve_ledger_row`, for both `sum` and `lower`, compare each side's non-count fields (sha, disposition) with %O's before writing a body. If both sides changed them differently, return `[_conflict(a, b)]`. If only one side changed them, write the resolved count into that side's non-count fields. Add arms for a widened side against a draining side, and for a metadata-only side against a count-moving side, under both `sum` and `ceiling`. See each one red on the current driver first.
  - The finders' proposals cure the cited instances alone. Id 1's proposal keeps the `widened:` side's fields when its count is above %O, or conflicts. Id 2's proposal conflicts when exactly one side's count equals %O. Neither covers the other case.
- **Left-shift gate:** a property arm in `merge-rows.test.sh` that enumerates, for each rule in `RECONCILE_RULES`, the cases {count moved, fields moved, both} on %A × {count moved, fields moved, both} on %B. For each case it asserts that the merged row either conflicts or carries every side's changed non-count field. Run it under the `row-keyed merge driver replay` leg.

## LOW

### L1. Nothing tests the `unreadable counts` conflict clause of `sum` and `lower` (id 4)

- **Where:** `tools/memory-tree/merge-rows.py@cd6ec8b2:985`, plus the `lower` guard at `tools/memory-tree/merge-rows.py@cd6ec8b2:997`.
- **What is wrong:** the `co is None` / `ca is None` / `cb is None` guards are new in this diff, and no arm reaches them. The only legacy-grammar %O fixture (`tools/memory-tree/merge-rows.test.sh@72292c3a:761`) gives %A and %B an identical `TOOL-zFixture-1 3` row. That takes the `A[k]==B[k]` path, so `resolve_ledger_row` never runs with co=None. The `sum` conflict loop (`merge-rows.test.sh@72292c3a:796`) covers a net-zero sum, a negative sum and a key absent from %O, but never an unreadable count. No ceiling fixture has one either.
- **Consequence:** the spec names this conflict case, yet no check can fail on it. Today a dropped guard raises TypeError, which `main`'s blanket `except Exception` (`merge-rows.py@cd6ec8b2:1976`) turns into a whole-file conflict. A later edit that defaults an unreadable count to 0 would write a fabricated sum at rc 0, and the suite would stay green. The code handles the case correctly today.
- **Fix (judged INSTANCE-ONLY by the skeptic; this is the skeptic's class-level fix):** Under both `sum` and `ceiling`, add an arm for every input the clause covers: an unreadable %O count (the legacy-grammar %O), an unreadable %A or %B count (a non-digit count field), and a side holding two rows for the key. Each arm expects rc 1, one row conflict region, and an audit line reading `1 row conflicts, 0 structure conflicts, 0 reconciled by <rule>`.
  - The finder's proposal cures the cited instance alone: one legacy-%O arm with A=6 and B=7, under `shrink-only` and `ceiling`.
- **Left-shift gate:** a branch-coverage arm for `resolve_ledger_row`. Each `return [_conflict(a, b)]` in the function carries a tag that names the arm reaching it, and the `harness arms (fail branches armed or pinned)` leg reds a conflict return with no arm.

### L2. Nothing checks `sum`'s side choice on equal counts (id 5)

- **Where:** `tools/memory-tree/merge-rows.py@cd6ec8b2:992`, the `a if ca == cb` branch. The README and the docstring at `merge-rows.py@cd6ec8b2:976` state it as '%A on equal counts'.
- **What is wrong:** every resolving `sum` fixture has unequal counts (2/3, 4/3, 18422/17914, 6/7). The only tie in the file, `5 1 1` in the conflict loop at `merge-rows.test.sh@72292c3a:795`, has s=-3, so it conflicts before the tie branch is reached.
- **Consequence:** if the tie branch is flipped to `b`, or removed, the merged row carries the other side's sha and disposition with no red. The count stays right. Only the documented field provenance is unverified.
- **Fix (judged SOUND by the skeptic):** Add an arm: `shrink-only`, O=5, A=3 with sha `bbbbbbbb`, B=3 with sha `cccccccc`. Expect rc 0 and the row `1 bbbbbbbb` (s = 3+3-5 = 1, in %A's fields). See it red on a staged `a if ca == cb` -> `b if ca == cb`.
- **Left-shift gate:** the same branch-coverage tagging as L1, applied to every arm of the side-selection expression. Each documented provenance rule ('%A on equal counts', 'the side whose count moved with the net') then names the arm that pins it.

### L3. --check's manifest class and its unreadable-path finding are never reached (id 6)

- **Where:** `tools/memory-tree/merge-rows.py@cd6ec8b2:1785` (`check_reconcile_rules`'s OSError finding, 'cannot be read ... its rule is unknown') and `tools/memory-tree/merge-rows.py@cd6ec8b2:1756` (`read_reconcile_class`'s manifest class).
- **What is wrong:** both branches are new in this diff. `mkcheckrepo` (`merge-rows.test.sh@72292c3a:2376`) writes no `instructions.toml`, so every (g)/(h)/(i) assertion reads `0 manifest` or makes no manifest claim. No arm checks for 'cannot be read'. The `MANIFEST=` lines at `merge-rows.test.sh@72292c3a:2494` belong to section 54, which never runs --check.
- **Consequence:** a regression that classes a manifest as generic stays green. So does one that drops the unreadable-path finding, which would let a tracked `merge=rows` path missing from the working tree pass the grade silently. In the real tree the manifest population holds the `instructions.toml` homes, so the green run's tally for that population is unchecked.
- **Fix (judged SOUND by the skeptic):** Extend (i): commit an `x/instructions.toml` under `**/instructions.toml merge=rows` in `mkcheckrepo`'s extra attributes, and assert `1 manifest`. Add an arm that commits a `merge=rows` ledger home and then removes it from the working tree (`rm`, no commit). Assert rc 1 and 'cannot be read'.
- **Left-shift gate:** have each population the --check tally line prints be non-zero in at least one green fixture. A tally assertion that reads 0 for every fixture is the `fixture-passes-by-finding-nothing` shape, and an extract-arms check over the tally's class names can red it.

### L4. AC8's grep cannot see two of the three places S8 names (id 7)

- **Where:** `memory/builds/dSummedRow/build/2026-12-22-build-TOOL-dSummedRow-1-1-acceptance-ledger.md@b7fef604:26`.
- **What is wrong:** the ledger certifies spec 1 AC8 with `grep -n "lower count wins"`. S8 says the module docstring, the `resolve_rows` docstring and the README sentence state the new rules. At base 847971ea97, the phrase "lower count wins" appeared only in the module docstring (`tools/memory-tree/merge-rows.py@cd6ec8b2:42`) and two code comments. The README sentence (`README.md:171`, 'keeps the lower count') and the `resolve_rows` docstring (`tools/memory-tree/merge-rows.py@cd6ec8b2:965/967`, 'takes the lower count') never contained it. The second clause, `grep -c RECONCILE_RULES README.md`, passes on any mention of the name, even with the old sentence still beside it.
- **Consequence:** the criterion could not go red for two of the three places it certifies. The README and both docstrings at `b5d7aa4a` do state the new rules, so nothing wrong ships. The next build that copies this criterion inherits a check that cannot fail.
- **Fix (judged SOUND by the skeptic):** Restate AC8 to search for the base wording over whitespace-collapsed text. For the README: `tr -s ' \n' ' ' < tools/memory-tree/README.md | grep -c 'keeps the lower count with that side'`. For `merge-rows.py`: the same with 'takes the lower count with'. Each prints 0 at the build and 1 at base 847971ea97, and that base reading is recorded. Alternatively, read the `resolve_rows` docstring through importlib and assert that it names `RECONCILE_RULES` and all three rule words. Re-observe the criterion, and amend the ledger line to the form actually run.
- **Left-shift gate:** a criterion that asserts text has gone must record its reading at the base sha. A ledger line whose 'gone' grep printed 0 at base too is refused, because it never saw the text it claims to remove. Home: the `criterion-asserts-what-its-own-command-cannot-show` checklist entry.

review-shape kind=diff-review round=1 intensity=full at=synth raw=7 confirmed=6 refuted=1 merged=0 unverified=0 blocker=0 high=0 medium=2 low=4 agents=10 out-tokens=103812 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=0 state=CONVERGED
## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/memory-tree/merge-rows.py@cd6ec8b2:992 | medium | medium | confirmed | Traced tools/memory-tree/merge-rows.py@cd6ec8b2:982-995 with O=5, A=7 widened:recA and B=2 carried:unitB under the sum rule. s=4 passes the checks at 985-991 (not <0, not ==co, not 0). Since s<co, line 992 takes `(a if ca < cb else b)`, which is b, and 993-995 write `4 <B sha> carried:unitB`. In legacy_ledger.py compare_counts, the shrink-only arm reds `raised` when count > base[key][0] and the disposition does not start with `widened:`. Against a base holding 2, that is 4 > 2, so it reds. This diff introduced it: at base 847971ea the in-%O branch used _resolve_lower_count, which keeps B's 2 and never writes a raise. The finder is right that it fails safe, a red that a hand re-mark clears. The effect is contained, so medium. | instance | - | new:reconciled-row-takes-one-sides-fields-whole |
| 2 | correctness | tools/memory-tree/merge-rows.py@cd6ec8b2:992 | medium | medium | confirmed | Traced line 992 with O=5 seeded, A=5 deferred:ask-1 and B=4 cccccccc seeded. Under sum, s=4, which is neither <0, ==co nor 0. s<co and ca>cb, so b is picked, and the row is written as `4 cccccccc seeded`, dropping A's disposition at rc 0. Under ceiling, line 997 does not fire because neither side is above co. _resolve_lower_count returns b, so the edit is lost the same way and counted as reconciled. The spec (S3/S4) says to take 'its other fields from the side the rule names' but never covers a side whose only edit is metadata. The BY DESIGN list is empty, so this is not covered. The drain case was already lost at base through lower-count. The raise case (B=6) is new: base's lower rule kept A's row, while sum now picks b and drops A's edit. Contained loss of metadata, so medium. | instance | - | new:reconciled-row-takes-one-sides-fields-whole |
| 3 | verification | tools/memory-tree/merge-rows.py@cd6ec8b2:997 | medium | - | refuted | The defect predates this diff. At base 847971ea97 the same `_resolve_lower_count` already had the guard `if ca is None or cb is None or ca == cb: return None` (base tools/memory-tree/merge-rows.py@71062f47:932). There it applied to every ledger key both sides changed or both added. The base merge-rows.test.sh 1l/1m ledger fixtures used only distinct counts: concurrent drain 2 vs 3, add/add 4 vs 2. So no arm reached the tie at base either. This diff narrowed the guard to the `lower` rule (tools/memory-tree/merge-rows.py@cd6ec8b2:958-966, called at :999) and left the guard line unchanged. It did not introduce the gap and did not make it reachable. | sound | - | - |
| 4 | verification | tools/memory-tree/merge-rows.py@cd6ec8b2:985 | low | low | confirmed | The clause is new in this diff. `co` and the `sum`/`lower` branches of `resolve_ledger_row` (tools/memory-tree/merge-rows.py@cd6ec8b2:969-1002) do not exist at base. In the current suite, the only legacy-%O fixture (tools/memory-tree/merge-rows.test.sh@72292c3a:761-765) gives %A and %B the identical `TOOL-zFixture-1 3` row. That takes the `A[k]==B[k]` path, so `resolve_ledger_row` never runs with co=None. The `sum` conflict loop (:796-808) covers net zero, a negative sum and o absent, but never an unreadable count. No ceiling fixture has an unreadable count either. The code itself handles the case correctly today. Only the verification is missing, so this is low. I could not run the driver on a staged fixture because scratch-guard blocks writes from this role, so this verdict rests on reading the code. | instance | - | new:new-branch-no-arm-reaches |
| 5 | verification | tools/memory-tree/merge-rows.py@cd6ec8b2:992 | low | low | confirmed | tools/memory-tree/merge-rows.py@cd6ec8b2:992 reads `side = a if ca == cb else ...`. The docstring at :976 says '%A on equal counts'. Every sum arm in merge-rows.test.sh that resolves has unequal counts: 2/3 and 4/3 for the drains, 18422/17914 for the raise, 6/7 for declared-set. The only tie in the file is '5 1 1 in' in the conflict loop at :795. There s=-3, so it conflicts before the tie branch is reached. If that branch were dropped, the s<co path would choose b, and no assertion would catch it. The count would still be right and only the sha and disposition fields would change, so the effect is contained and graded low. | sound | - | new:new-branch-no-arm-reaches |
| 6 | verification | tools/memory-tree/merge-rows.py@cd6ec8b2:1785 | low | low | confirmed | check_reconcile_rules (tools/memory-tree/merge-rows.py@cd6ec8b2:1785-1786), with its OSError 'cannot be read' finding, and read_reconcile_class's manifest class (:1756-1757) were both added by this diff. They are not at base 847971ea. mkcheckrepo (tools/memory-tree/merge-rows.test.sh@72292c3a:2376) writes no instructions.toml. Every assertion in (g), (h) and (i) reads '0 manifest' or makes no manifest claim. Grepping test.sh finds no 'cannot be read' and no non-zero manifest count. The MANIFEST= lines at :2494 belong to section 54, which never runs --check. Both branches therefore go unexercised. A regression there would only mis-tally or drop a finding, so the effect is contained and graded low. | sound | - | class:fixture-passes-by-finding-nothing |
| 7 | intent | memory/builds/dSummedRow/build/2026-12-22-build-TOOL-dSummedRow-1-1-acceptance-ledger.md:26 | low | low | confirmed | I checked this against the code at base 847971ea97. The phrase "lower count wins" appears only in the module docstring (tools/memory-tree/merge-rows.py@cd6ec8b2:42) and two code comments (:979, :987). The README's ledger sentence (README.md:171, 'keeps the lower count') and the resolve_rows docstring (tools/memory-tree/merge-rows.py@cd6ec8b2:965/967, 'takes the lower count with' / 'takes the lower count too') never used that phrase. S8 names three places: the module docstring, resolve_rows' docstring and the README sentence. The spec's AC8 says it goes red when 'either docstring or the README still states the lower-count rule', but its grep could only catch the module docstring. Its other check, `grep -c RECONCILE_RULES` on the README, passes on any mention of the name. The ledger line at :26 records this check as AC8's evidence. At HEAD the README and both docstrings do state the new rules (HEAD keeps only legitimate 'lower count' wording, at tools/memory-tree/merge-rows.py@cd6ec8b2:959/978 for the lower rule). So nothing wrong ships, and the cost is a criterion that cannot go red. That makes it low. | sound | criterion-asserts-what-its-own-command-cannot-show | class:criterion-asserts-what-its-own-command-cannot-show |
