**Serves:** diff-review TOOL-aBusyIdler-1 TOOL-aBusyIdler-2 TOOL-aBusyIdler-4
**Caused-by:** TOOL-aBusyIdler-1

# aBusyIdler: closing Tier-2 diff review of units 1, 2 and 4, round 2

Tier-2 · 2026-12-25 · light intensity: 3 finder lenses (`gov-reviewer`), 3 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). The subject is the fold of round 1: the fix passes `f21855a5a1` (unit 1), `cc2c14d7bf` and `ec9ed4c0c3` (unit 4) and `90d088e9a6` (unit 2), and the records commit `f980eecad0`. Every line ref in the items is pinned to its blob at the reviewed sha `f980eeca`.

**Reviewed range:** `51efbf7a7ec8b9fe89e0c92f826e974c937a4bfc...f980eecad033775c9cfeb673df7e30ccc5c7e938`. **ROUND 2.**

## Verdict: CLEAN WITH FIXES

No confirmed finding is a blocker or a high. Three confirmed findings make three items: two MEDIUM and one LOW.

- Item 1, unit 1: the fold rule that round 1 asked for was added, but it does not say what to do when one close holds both kinds of deviation record. The help page on deviation records already gives that rule.
- Item 2, unit 4: the new test arms refuse two of the three wrong starting points for the date walk. Round 1's item 6 is therefore only half cured.
- Item 3, unit 2: the test now covers the absent mirror, but the kit README does not say so.

None of the three is a defect in shipped code: they concern guide text, a test and a README. No confirmed finding reports a weaker policy read, a lost refusal, or a harmful effect of the `log.showSignature` pin on another caller of `GIT`.
The security and intent lenses did not run, so this was not a full review, and that absence is weaker evidence than a full review would give.

This synthesis ran no gate and no probe. The observed results below come from the skeptics, as each item says.

## Review shape

Intensity light, raw 3, confirmed 3, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| correctness | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| seams | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 3 items, 0 BLOCKER, 0 HIGH, 2 MEDIUM, 1 LOW.
Adjudicated tally by raw confirmed finding: 3 findings, 0 blocker, 0 high, 2 medium (ids 1, 3), 1 low (id 2).
Each item holds one finding, so the tallies agree. Every finding keeps its binding grade.
No refuted finding was shown, so no twin is flagged.

## Run integrity

- Lenses: 3/3 returned, 0 DIED.
- Skeptic batches: 3/3 returned, 0 DIED.
- Demotions and discards: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 3 judged sound, 0 judged UNSOUND, 0 judged INSTANCE-ONLY, 0 none proposed, 0 NOT JUDGED.
- Severity on confirmed findings: 0 UNGRADED by the skeptic, 0 RE-GRADED by the skeptic.
- Unverified findings: 0 answered UNCERTAIN, 0 with NO usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Not run: the security and intent lenses. Their classes were swept only through the checklist shares. Three spec documents were supplied as `specs`.
- Checklist: 16 items, each assigned to one lens (correctness 6, seams 5, verification 5). By design: the caller's byDesign.

## Items

### Item 1 · MEDIUM · The new fold rule gives no order for a close that holds both kinds of deviation record (id 1)

**Where:**
- `tools/unattended/VERBS.template.md@f663f559:1541`, with the same bytes in the render `memory/guides/UNATTENDED-VERBS.md@f663f559:1541`
- `help/parallel-passes.md@c2697899:138`, the table of who folds what
- `memory/builds/aBusyIdler/spec/2026-12-24-spec-TOOL-aBusyIdler-1.md@a90f0f17:109`, the rule quoted in section 4
- the page that already has the rule right: `help/deviation-close.md@566e7652:86`

**What is wrong.** A unit with nothing left to build closes in one commit, and that commit folds its deviation records into the spec. The new text sends each record to a folder by its own `Hand-off:` line. A `spec-to-code` record goes to the spec writer, and a `spec-revised` one goes to `build_records.py fold`. The text also asks for one record per changed name, so one close can hold both kinds. It gives no order for that case, and the two routes do not combine: both records depart from the same spec revision, and each route moves the spec's header by one.

`help/deviation-close.md` gives a different rule. It runs the verb once over every record together. Where the verb declines any of them, the spec writer folds the whole set with one revision bump.

**Consequence.** A skeptic ran the real functions over a scratch spec at rev-1 with one record of each kind:

| Order | Result |
|---|---|
| the verb first, on the `spec-revised` record | Exit 0, and the spec moves to rev-2. `read_unfolded_records` then no longer names the `spec-to-code` record, though nobody folded it. A later call over both records exits 2. |
| the header already at rev-2, as after the spec writer's fold | The verb exits 2: `the header reads rev-2 and the records depart from rev-1`. |
| the verb once over both records | Exit 1, nothing written, and both go to the spec writer. This is the order `help/deviation-close.md` gives. |

In the first order, the `routed commits name a specced unit` leg, which the text names as the check for an unfolded record, passes with that record unfolded. The cause is `tools/memory-tree/deviation_join.py@61f3d9b8:973`, which compares only the revision number.
The effect is contained. It needs a close with both kinds, and the record is lost only if the spec writer's step is skipped too, which the text still orders.

**Fix (judged sound).** State the set rule in every copy that carries the split: run `build_records.py fold` once over all the commit's records; where it declines any of them, the spec writer folds them all in one revision bump and one revision-log line. The copies are the verbs template and its render, `help/parallel-passes.md`, and the quote in the unit 1 spec. The build should check it with a scratch spec at rev-1 and one record of each hand-off, folded in both orders, reading the verb's exit code and the result of `read_unfolded_records`.

**Left-shift gate.** Keep that scratch check as a committed selftest arm of `tools/memory-tree/build_records.py`: one record of each hand-off in one call must exit 1 and write nothing. The arm would hold the behaviour the text relies on. It would not catch a guide that leaves the rule out. No existing gate reads that, so the text itself is a checklist entry: a rule restated in a guide carries the other cases of the page it came from.

### Item 2 · MEDIUM · The new arms do not refuse a date walk that starts at the newest add alone (id 3)

**Where:**
- `tools/unattended/check-unattended.test.sh@7a0cd266:6996`, the arms and their comment
- `memory/builds/aBusyIdler/spec/2026-12-24-spec-TOOL-aBusyIdler-4.md@fb4eeff8:257`, the `New arm:` line of section 6
- the reader under test: `tools/unattended/lib-unattended.sh@ea91a522:2546`

**What is wrong.** `read_first_commit_date` starts its rename walk at every commit that adds the path. Round 1's item 6 said no committed test held that property. The new comment says the arms hold it, over "the two histories where one start alone answers wrong". They refuse a start at the oldest add and a start at the oldest touch. They do not refuse a start at the newest add alone, such as `| head -1` after the list of adds:

| Fixture | Newest add | What the wrong walk prints | Expected |
|---|---|---|---|
| tAgain | the copy commit of 2026-04-01, from which `--follow` reaches tOlder | 2026-01-01 | 2026-01-01 |
| tMerged | the only add outside a merge | 2026-04-01 | 2026-04-01 |

The signed arm has one add, so it cannot tell the starts apart either. The mutation table in the second unit 4 ledger tries only the other two wrong starts, and nothing states the gap.

**Consequence.** The shipped reader is correct. A later edit to "start at the newest add" would stay green and give wrong dates on real history. A skeptic ran the pipeline read-only on this repository:

| Path | From HEAD, and from every add | From the newest add alone |
|---|---|---|
| `memory/builds/aDietedBar/README.md` | 2026-12-02 | 2026-12-03 |
| `memory/ledger/2026-11.md` | 2026-11-01 | 2026-11-02 |

A date that is too young can move a record across a cutoff, into a set of records it was never graded with. The comment tells the next editor that the property is covered. That the arms stay green comes from reading the fixtures; nobody ran the mutation over them.

**Fix (judged sound).** Add a third history where the newest add alone is wrong, and where HEAD and every add agree:
- Two parallel lines each add the same path, with different unique filler and no rename source, at 2026-02-01 and 2026-03-01.
- They are merged with a resolution that differs from both sides.
- The reader must print 2026-02-01.

See it red with `| head -1` after the list of adds, then raise `FLOOR_ASSERTIONS` and `FLOOR_SHARD_1` by one each. The library's comment lists "a merge of two lines that both add the path" among the shapes where the two walks differ. The new arm's comment should therefore say that this variant has no rename source and that the walks agree on it.

Without the new history, the alternative is to reword the comment and the `New arm:` line of spec section 6: the arms refuse only the oldest add and the oldest touch, and no arm refuses the newest add alone. The skeptic found that wording accurate too.

**Left-shift gate.** The third history is the gate. That suite's run is owed until the owner types `slow suites:`, as the unit's ledger says, so the arm protects only a close where the suite is run.

### Item 3 · LOW · The policy kit's README does not describe the new absent-mirror check (id 2)

**Where:** `tools/policy/README.md@52e2b220:831`, against the case at `tools/policy/check_policy.py@526e2896:3265`.

**What is wrong.** The case `mirror-landed-once` now reads a second key over the clone, whose landed revision carries no mirror. It checks that each `git cat-file` form starts twice there, which shows that an absent mirror is never kept. The case's docstring says so. The README describes the same case assertion by assertion, and it still gives those counts only "over the repository".

**Consequence.** A reader learns of the new assertion only from the code, and so also of the exit 0 planted on the clone's id reads, which makes it work. No README sentence is false, and no behaviour changes.

**Fix (judged sound).** Extend the README sentence: two keys read over the clone, whose L carries no mirror, must start each `git cat-file` form twice there too, with the clone's id reads answered with exit 0 (TOOL-aBusyIdler-2). The skeptic found no other prose account of these counts in the policy kit's docs.

**Left-shift gate.** None fits: no check compares a case's docstring with its README sentence, and the grade does not justify building one. Use a checklist entry: an edit to an outcome case's docstring in `tools/policy/check_policy.py` also edits that case's sentence in `tools/policy/README.md`.

## Where the fixes land

| Item | Unit | Files changed by hand |
|---|---|---|
| 1 | TOOL-aBusyIdler-1 | `tools/unattended/VERBS.template.md`, `help/parallel-passes.md`, the unit's spec |
| 2 | TOOL-aBusyIdler-4 | `tools/unattended/check-unattended.test.sh`, or that file's comment and the unit's spec |
| 3 | TOOL-aBusyIdler-2 | `tools/policy/README.md` |

Every disposition below uses the `new:` form, because this run was handed no class slug. All three slugs already name a record in `memory/gotchas/`, so each finding is another instance of a known class and needs no new record.

review-shape kind=diff-review round=2 intensity=light at=synth raw=3 confirmed=3 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=2 low=1 agents=7 out-tokens=40557 trigger=owed shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=0 count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | seams | tools/unattended/VERBS.template.md:1541 | medium | medium | confirmed | The diff adds the per-record split at tools/unattended/VERBS.template.md:1539-1543. It says 'one deviation record per changed name', so one close can hold both hand-offs, and it gives no order or set rule for that case. I ran a scratch probe on the real write_spec_fold and read_unfolded_records, with a spec at rev-1 and one record of each hand-off. Verb first on the spec-revised record: exit 0, rev-1 to rev-2, and read_unfolded_records goes from naming the spec-to-code record to naming nothing, though that record was never folded. A later set call then exits 2 (partial). With the header already at rev-2, as after a spec writer's fold, the verb exits 2: 'the header reads rev-2 and the records depart from rev-1'. The set call over both records at rev-1 exits 1 and routes to the spec writer, which is the order help/deviation-close.md:86-109 already gives, with one rev bump. The new text and the table at help/parallel-passes.md:138-141 therefore disagree with that page. The effect is contained: it needs a mixed close, one order refuses loudly, and in the other the record is lost only if the spec writer's step is also skipped, which the text still orders. The fix is sound: it restates the existing set rule in every copy that carries the split (the template, its render, the help page and the spec quote), and the probe shows the set call writes nothing when a record is routed. | sound | - | new:restated-rule-drops-its-other-arms |
| 2 | seams | tools/policy/check_policy.py@526e2896:3265 | low | low | confirmed | Observed: the diff touches only check_policy.py under tools/policy. It adds a second key read over the clone, planted exit-0 id reads and two count lines, and updates the run_mirror_landed docstring. tools/policy/README.md:828-834 describes this case assertion by assertion and is unchanged: it gives the `git cat-file` counts only over the repository and never mentions the clone's absent mirror. This diff introduced the omission. No README sentence became false, and the spec's paragraph on the clone asks only the docstring to state it, so this is a documentation gap with no effect on behaviour. The fix matches the code (cloned.mirror == 2, cloned.ids == 2, status 0 for the clone's id reads). A grep of the policy kit's docs found no other prose account of these counts, so it covers the class. | sound | C2 | new:amendment-leaves-its-other-half-standing |
| 3 | verification | tools/unattended/check-unattended.test.sh@7a0cd266:6996 | medium | medium | confirmed | I read the arms at tools/unattended/check-unattended.test.sh@7a0cd266:6992-7013 and the reader in lib-unattended.sh. The comment says the walk starts at EVERY commit that adds the path, and that these are the histories where one start alone answers wrong. By reading, a newest-add-only start passes every new arm. On tAgain the newest add is the 2026-04-01 copy commit, and --follow from there reaches tOlder, giving 2026-01-01. On tMerged the newest add is the only non-merge add, giving 2026-04-01. tSigned has one add. The mutation table in the second unit 4 ledger and the New arm line of spec section 6 try only the oldest add and the oldest touch, and nothing discloses this gap. I re-ran the reader's pipeline read-only on this repo. For memory/builds/aDietedBar/README.md, HEAD and every add give 2026-12-02, and the newest add alone gives 2026-12-03. For memory/ledger/2026-11.md they give 2026-11-01, against 2026-11-02 for the newest add alone. In both cases the two adds are on parallel lines. So the mutant gives a wrong, younger date on real history while the arms stay green. Known item (1) does not cover this: it excludes shapes where the new walk DIFFERS from HEAD, and here the two agree. The shipped code is correct, so the effect is a test gap plus a comment that overclaims. I did not run the mutant over the fixture itself, because this pass writes no file. Fix: a parallel-add fixture with no rename source is the shape of the two real paths, where HEAD and every add agree and the newest alone is wrong, so it refuses the missing mutant. The library comment does name 'a merge of two lines that both add the path' among the shapes seen to differ, so the new arm's comment should say that this variant has no rename source and that the walks agree on it. The alternative rewording is also accurate. | sound | C12 | new:observed-by-claim-no-arm-discharges |
