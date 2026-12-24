**Serves:** diff-review TOOL-aLighterUnit-4
**Caused-by:** TOOL-aLighterUnit-4

# Diff review, round 3: the fix pass over round 2's H1 and M3

Tier-2 · 2026-12-24 · on `branch/fix-method-cf69d4` · adversarial fan through `tier2-review.js`: 3 finder lenses (`gov-reviewer`), 5 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`).

The range is one commit, `40c92527fb`. It repairs two findings of `2026-12-24-review-TOOL-aLighterUnit-1-diff-review-round2.md`, and its fix record is `memory/builds/aLighterUnit/prompts/2026-12-24-prompt-TOOL-aLighterUnit-4-fix-2.md`:

- **Round 2 H1:** a builder's own words could retire a unit that answers a review finding. The `WONTDO:` route is now closed to such a unit, in three texts.
- **Round 2 M3:** in attended mode a deferred unit stopped the build or was handed out. The build harness now leaves the caller's `deferred` ids out of its roster and returns them as `setAside`.

Item numbers such as H1 and M1 below are this report's own. Round 2's are written `round 2 H1`. Line refs are pinned to the blobs at the reviewed sha.

**Reviewed range:** `4ef43d1bdf66c1ad97f92492a0da15465cf70e7e...40c92527fb31427f33461d2176a3fe977a9c77c8`. **ROUND 3.**

## Verdict: CLEAN WITH FIXES

**One item should STOP THE PUSH of local `main`: H1.** After a spec run every unit of a build reads DEFERRED. The guide tells the caller to pass all of those ids as `deferred`, and the harness now drops them all. The build run is then told there is nothing to build. The commit under review introduced this.

No confirmed finding is a blocker, and no wrong code ships.

| item | what it is | push |
|---|---|---|
| H1 | a build run that follows a spec run gets an empty roster | **STOP THE PUSH** |
| M1 | the order to commit a just-written spec is lost on the empty-roster return | can wait |
| L1 | the same return holds a unit without saying when to call again | can wait |
| L2 | `setAside` is tested on one of the six returns that carry it | can wait |
| L3 | the reworded "nothing to build" texts are mostly untested | can wait |

M1 and L1 change the same return as H1's guard, so it is cheapest to repair them in the same pass.

## The questions this review was asked

"No finding" means that no confirmed finding is against the point. It is not a separate check of it.

| question | answer |
|---|---|
| Is the repair of round 2 H1 complete? | No finding against it. |
| Is the repair of round 2 M3 complete? | The cited case is repaired: attended mode no longer refuses a deferred unit or hands it out. The repair is too wide, because it also drops units that a spec run left DEFERRED (H1). |
| Do the three `WONTDO:` texts and the renders agree? | No finding against them. |
| Do the texts agree on what `deferred` means? | The caller-facing texts agree with each other, and all are wider than the driver's own rule (H1). |
| Does the harness change break a caller? | Yes. The unattended and the attended caller both get an empty roster after a spec run (H1). |
| Does the harness change break an exit? | Yes. The empty-roster return can now be reached with work still owed, and it drops two instructions (M1, L1). |

## Review shape

Intensity **light** · raw **5** · confirmed **5** · refuted **0** · merged **0** · unverified **0** (0 uncertain) · precision **1.00**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| correctness | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |

The 5 confirmed findings form **5 items**, one each.

Adjudicated, by item: **0 BLOCKER · 1 HIGH · 1 MEDIUM · 3 LOW** (5 items).
Adjudicated, by raw confirmed finding: **0 BLOCKER · 1 HIGH · 1 MEDIUM · 3 LOW** (5 findings).

Every finding keeps its binding grade.

### Run integrity

**This was a light review and not a full one.** The security and intent lenses were not run. Their classes were swept only through the checklist shares of the other three lenses.

- Lenses: 3/3 returned, 0 DIED.
- Skeptic batches: 5/5 returned, 0 DIED.
- Verdict hygiene: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 4 judged sound, 0 judged UNSOUND, 1 judged INSTANCE-ONLY, curing the cited instance and leaving its class standing (id 1), 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 1 RE-GRADED by the skeptic (id 4, medium to low).
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: 5 spec documents supplied as `specs`, beside the range's commit messages.
- Checklist: 43 items, acquired by the harness from `--for-diff` over the range, each assigned to exactly one of 3 lenses: correctness 15, seams 14, verification 14.
- By design: the caller's byDesign. It tracks one item already, that the spec stage orders a spec for a deferred unit that has none.
- Shown to synthesis: 0 refuted findings and 0 same-address pairs, so no twin is flagged.
- Dispositions: unclassed is `refuse`. 43 class slugs were handed, and 258 leg names were read from `tools/gate-legs.json`.

## HIGH

### H1. After a spec run, the harness drops every unit and says there is nothing to build (id 1)

**STOP THE PUSH.**

- **Where:** `tools/workflows/unattended-build.template.js@651436b7:2879`, the filter that makes `buildUnits`. The empty return is at `:3673`.
- **What is wrong:** `deferred` has two meanings.
  - The callers' texts define it as every id whose status column in `--plan` reads DEFERRED: `tools/unattended/VERBS.template.md@4c5b672f:1512`, `help/parallel-passes.md@1ad7f60f:100`, `tools/roles/SKILL.template.md@fdac75a6:134` and `tools/workflows/README.md@6cca141b:372`.
  - The driver's rule is narrower. `check_unit_deferred`, at `tools/unattended/lib-unattended.sh@185f0c6d:1870`, also needs a defer row as the unit's latest dispatch or defer row in this run's record.
  - Before this commit the wide meaning only affected which units were held back. The harness now removes every listed id from the roster.
- **How it is reached:** a spec run leaves every unit DEFERRED, `and this run is to build them` (`tools/unattended/unattended.sh@60234d08:12473`). No text was found that orders the status changed before the harness is called: the build Skill sets INPROGRESS one unit at a time, after the hand-out. Three builds in the tree stand in this state by their README tables: `dScopedBuild` 34 of 34 units, `dShippedRelease` 126 of 126 and `dFurnishedOrders` 60 of 60 (PINNED 2026-12-24).
- **Consequence:** the harness returns an empty roster, no `dispatch`, no `nextAction` and the note `nothing to build`. An empty roster is the caller's stop condition, so the run ends with nothing built. The driver's `start:` line can still offer the same units.
- **Evidence:** the finder ran both renders with two READY units, both in `deferred`. The base returned both units with a dispatch order. The reviewed commit returned an empty roster, in unattended and attended mode alike. The skeptic confirmed it by reading the code and running `--plan`, and did not run that probe again.
- **Grade:** high. The note names the units set aside and no wrong code ships, so it is not a blocker.
- **Fix** (the finder's proposal was judged INSTANCE-ONLY, and this is the skeptic's class-level fix):
  1. Use one definition of `deferred` everywhere: the units set aside in THIS run. That means the spec reads DEFERRED and the unit's latest dispatch or defer row in the run record is a defer row. A unit that a spec run left DEFERRED is to be built, and is not passed.
  2. An attended build has no run record. There, define it as the units the owner set aside for this build, never every DEFERRED status.
  3. Write it in every text that carries the old definition: `tools/unattended/VERBS.template.md`, `help/parallel-passes.md`, `tools/roles/SKILL.template.md`, the harness header comment, the argument table in `tools/workflows/README.md` at line 372, and the M2 sentence in `tools/memory-tree/BUILD-METHOD.template.md@93920a40:52`. Have the spec writer fold the same change into the `deferred` row of unit 2's spec. Then render.
  4. In the harness, where the roster is empty and `deferred` is not, return a `nextAction` that keeps any `chainRecord` action. It says: if any listed unit was left DEFERRED by a spec run rather than set aside in this run, call again without it in `deferred`; otherwise nothing is left to build.

  The finder's proposal cures the cited instance alone. It leaves the wide definition in `tools/workflows/README.md` and in the build method, and gives attended mode no wording. Its guard would also order truly deferred units to be built.
- **Left-shift gate:** an `LU2` row in the leg `unattended-build self-test`, with all units READY and all in `deferred`, in both modes, wanting that `nextAction`. It is red on today's file. Today's rows each defer one unit of three, so none reaches this case. The class is `two-answers-to-one-question`.

## MEDIUM

### M1. The order to commit a just-written spec is lost when nothing is left to build (id 2)

Can wait. It does not stop the push.

- **Where:** `tools/workflows/unattended-build.template.js@651436b7:3673`, the empty-roster return.
- **What is wrong:** one call can write a spec for a deferred unit that has none, and then drop that unit from the roster. If no other unit is left, the call ends on the empty-roster return. That return carries neither the instruction to deal with the new spec nor `specCommit`, because both are attached only to the hand-out further down (`:3777` and `:3885`).
- **How it is reached:** unit 1 DONE, unit 2 in `deferred` with no spec, and the spec audit off, in either mode. Before this commit a unit whose spec was just written always stayed in the roster, so this return could not follow a written spec.
- **Consequence:** with `commitSpecs: false`, the new spec stays untracked and unchecked, and the caller is not told. With the harness committing, the bug-class checklist of the spec commit is computed and lost. `tools/workflows/README.md@6cca141b:356` and the verbs guide both promise that `nextAction` says so. The path is narrow and nothing is built wrongly.
- **Evidence:** the skeptic ran both revisions and saw the loss on both commit routes.
- **Not the tracked item:** that one is that the spec is ordered at all. This one is that nobody is told what to do with it.
- **Fix** (judged SOUND):
  1. Compose the authored-spec clause once, above the empty-roster return. Use it as that return's `nextAction`, and attach `specCommit` there too.
  2. Keep the existing `!specAudit` guard on both, so the clause never overrides the action of `chainRecord`.
  3. Reword `the records commit that dispatches the first of their units` for this return, since it dispatches no unit.

  The finder also offered to leave `deferred` ids out of the spec stage, which would close the tracked item as well. The skeptic warns that the `!specResults.length` guard at `:1977` would then throw where every unit is deferred.
- **Left-shift gate:** an `LU2` row in `unattended-build self-test`, with unit 2 deferred at MISSING, its spec written by the writer double, under `commitSpecs: false`. It wants either no writer or a `nextAction` that orders the commit. See it red on the current tree.

## LOW

### L1. The empty-roster return holds a unit without saying when to call again (id 3)

Can wait. It does not stop the push.

- **Where:** `tools/workflows/unattended-build.template.js@651436b7:3696`. The sentence it lacks, `laterAction`, is added only to the hand-out at `:3956` and to the alongside return at `:2942`.
- **What is wrong:** this return can now carry a held unit in `later`, and it never adds the sentence on when to call the harness again. Before this commit the same input reached the hand-out, which has it. Where `chainRecord` is set, the `nextAction` here lacks the sentence too.
- **How it is reached:** unit 1 DONE, unit 2 deferred with a spec, and unit 3 with no spec and `parents` naming unit 2. This is the input of the existing second `LU2 H1` row.
- **Consequence:** `tools/workflows/README.md@6cca141b:375` says that `nextAction` ends on when to call again wherever `later` holds units, and here that is false. The note still names the held unit and what it waits for, and the verbs guide states the rule, so the effect is contained.
- **Evidence:** the finder ran both revisions. The skeptic confirmed it from the source and did not run it again.
- **Fix** (judged SOUND): on this return, set `nextAction` whenever `chainRecord` or `laterAction` is non-empty, and end it on `laterAction` as line 3956 does. Leave `nextAction` absent where both are empty, because the row at `tools/workflows/unattended-build.test.sh@cdf764ae:4317` wants that.
- **Left-shift gate:** extend the second `LU2 H1` row in `unattended-build self-test` to want that sentence. See it red on the current tree.

### L2. `setAside` is tested on one of the six returns that carry it (id 4)

Can wait. It does not stop the push. The code is correct today.

- **Where:** `tools/workflows/unattended-build.template.js@651436b7:3745`, the hand-out. The other returns that set the key are at `:2566`, `:2596`, `:2917`, `:3509` and `:3683`.
- **What is wrong:** `tools/workflows/README.md@6cca141b:381` says `every return lists the ids under setAside`. The one assertion on the key, at `tools/workflows/unattended-build.test.sh@cdf764ae:4542`, reads the return at `:3683` alone. All the new `LU2 M3` fixtures run attended. The two unattended rows with a deferred unit read the writers and `later`, never the roster.
- **Consequence:** the key could be deleted from the other five returns and every row would stay green. A filter narrowed to attended mode would hand out a deferred unit in an unattended run, and no row would fail.
- **Evidence:** the skeptic ran the render unattended and got the right roster. With the filter narrowed to attended mode, the deferred unit came back in the roster. That no row would catch it comes from reading the suite, which was not run.
- **Grade:** low. The finder said medium. The skeptic lowered it because only test coverage is missing.
- **Fix** (judged SOUND):
  1. Add an unattended `LU2` row with unit 1 DONE, unit 2 deferred and READY, and unit 3 READY. It wants `"setAside":["A-tBFix-2"]` and a roster of `A-tBFix-3` alone.
  2. Assert `setAside` once on each of the CONVERGING, DEGRADED, walk-red and deferred-platform returns, with the audit fixtures the suite already has.
  3. Raise the assertion floor to match.
- **Left-shift gate:** those rows, in `unattended-build self-test`. In a scratch copy, see each one red by dropping the key from its return, and the roster row red by making the filter attended-only. The class is `rule-stated-with-no-check-that-fails`.

### L3. The reworded "nothing to build" texts are mostly untested (id 5)

Can wait. It does not stop the push. The text is correct today.

- **Where:** `tools/workflows/unattended-build.template.js@651436b7:3675`, the `held back:` half of `unbuiltText`. The log line at `:3676` and the `chainRecord` clause at `:3697` share it.
- **What is wrong:** the fix record asks that the note, the log line and the `chainRecord` clause each depend on both `setAside` and `later`. The one row on this text, at `tools/workflows/unattended-build.test.sh@cdf764ae:4541`, holds no unit back and reads the note alone. The older chain row wants only `no unit awaits dispatch`, which both wordings print.
- **Consequence:** the `later` half could be dropped, or the old clause restored, with every row green. The caller would again be told that a held unit is terminal.
- **Not a skipped order:** the fix record asked for the single note row that exists.
- **Fix** (judged SOUND):
  1. Add an `LU2` row with unit 1 DONE, unit 2 deferred, and unit 3 MISSING with `parents` naming unit 2. It wants the note and the log line to carry `held back: A-tBFix-3 waits for A-tBFix-2`.
  2. Add a row on the `FA15 AC9` chain fixture with a deferred unit. It wants `nextAction` to carry `every other one being terminal, set aside as deferred:`.
- **Left-shift gate:** those two rows, in `unattended-build self-test`. See them red by dropping the `laterUnits` term and by restoring the old clause. The class is `rule-stated-with-no-check-that-fails`.

review-shape kind=diff-review round=3 intensity=light at=synth raw=5 confirmed=5 refuted=0 merged=0 unverified=0 blocker=0 high=1 medium=1 low=3 agents=9 out-tokens=41842 trigger=- shape=- efforts=- role-sha=-
review-round round=3 limit=- prior=- count=1 state=-

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | correctness | tools/workflows/unattended-build.template.js@651436b7:2879 | high | high | confirmed | SHOULD STOP THE PUSH. I judged this by reading the code and running `--plan`; I did not re-run the finder's stub-agent probe. What I observed: - The diff changes `buildUnits` (tools/workflows/unattended-build.template.js@651436b7:2879) to filter out `skippedDone.concat(deferred)`. The base filtered `skippedDone` alone and read `deferred` only for parent holding. The defect is therefore new in this diff. - With every unit in `deferred`, the branch `if (!buildUnits.length && ...)` at :3673 returns `roster: []` with the note 'nothing to build'. It carries no `dispatch`, and a `nextAction` only where a `chainRecord` exists. - The input is the documented one. VERBS.template.md:1512, help/parallel-passes.md:100, tools/roles/SKILL.template.md:134 and tools/workflows/README.md:372 all define `deferred` as the ids whose `--plan` status column reads DEFERRED. - The state is real. `unattended.sh --plan dScopedBuild --paths` printed `DEFERRED<TAB>READY` on each of the 20 unit rows I read. The README tables hold 34, 126 and 60 DEFERRED rows for dScopedBuild, dShippedRelease and dFurnishedOrders. The driver comment at tools/unattended/unattended.sh@60234d08:12473 says a spec run leaves every unit DEFERRED 'and this run is to build them'. - Nothing I found orders the status flip before the harness call. The build Skill sets INPROGRESS in step 1 of Hosted build, after the hand-out, one unit at a time. Commit 2968fc365d shows the same one-unit flip in an unattended run. - The driver disagrees with the harness. `print_start_line` skips only a unit passing `check_unit_deferred`, which needs DEFERRED plus a defer row as the unit's latest row in this run's record. After a spec run `start:` can still name units the harness calls set aside. - The new LU2 rows defer one unit of three, so none covers this case. It is not covered by the known-and-tracked list, which concerns a spec ordered for a deferred unit that has none. The note names the set-aside ids and no wrong code ships, so high and not blocker. On the fix: narrowing the definition to units set aside in this run cures the cited path. It leaves the same wide definition standing in tools/workflows/README.md:372 and in the build method's M2 sentence ('A unit `--plan` prints DEFERRED ...'), and it gives no wording for attended mode, where no run record exists. Its guard would also fire when the only units left are truly set aside, so its text must not order those to be built. | instance | - | class:two-answers-to-one-question |
| 2 | seams | tools/workflows/unattended-build.template.js@651436b7:3673 | medium | medium | confirmed | I re-ran the rendered tools/workflows/unattended-build.js at both revisions with stub agents: unit 1 DONE, unit 2 in `deferred` at MISSING with no specPath, audit off. At 4ef43d1bdf with `commitSpecs: false`, `nextAction` opens 'Stage the authored specs, run the bug-class checklist over them, and commit them'. With the harness committing, it opens 'ACT on `specCommit.checklist`' and `specCommit` is returned. At 40c92527fb, in attended and unattended mode alike, the result is `specced: 1`, `roster: []`, no `nextAction`, no `specCommit`, and the note 'nothing to build ... set aside as deferred: A-tBFix-2'. So the loss is observed on both commit routes, including the one the finder only read. The diff introduced it: at the base an authored unit is exempt from `skippedDone`, so it always stayed in `buildUnits` and this return could not be reached after authoring. The new `deferred` filter at template line 2879 makes it reachable. It is distinct from the tracked item, which covers only that the spec is ordered and that the unit stays out of the roster. The lost instruction contradicts tools/workflows/README.md ('`nextAction` opens with the order to stage the authored specs') and the verbs guide ('its `nextAction` says so'). The effect is contained: the path is narrow, nothing is built wrongly, and the spec is on disk or committed. It CAN WAIT and does not stop the push. Fix: moving the existing clause above the empty-roster return and attaching `specCommit` there cures both dropped items, and I found no other return after the disposal that drops them with the audit off. Two points for whoever applies it. Keep the existing `!specAudit` guard on the clause and on `specCommit`, so it never overrides `chainRecord`'s action. Reword 'the records commit that dispatches the first of their units' for this return, since no unit is dispatched from it. The offered alternative, leaving `deferred` ids out of the spec groups, needs care: the `!specResults.length` guard would throw if every rostered unit were deferred. | sound | - | gate:unattended-build self-test |
| 3 | seams | tools/workflows/unattended-build.template.js@651436b7:3696 | low | low | confirmed | Judged from source; I did not re-run the finder's stub-agent run. `laterAction` is used in two places only: the CONVERGING-alongside return (line 2942) and `handOut` (line 3956). The empty-roster return at 3674-3711 returns `later: laterUnits` but sets `nextAction` only when `chainRecord` is set, and never appends `laterAction`. The diff made this reachable: `buildUnits` now also drops `deferred`, so unit 1 DONE, unit 2 deferred with a spec and unit 3 with parents [unit 2] gives an empty `buildUnits` and a non-empty `later`. At the base the deferred unit stayed in `buildUnits`, so the same input reached `handOut` and got the sentence. The base comment also said `later` was always empty on this exit. README line 375 says `nextAction` ends on when to call again wherever `later` holds units, and here it does not. The effect is contained: the `note` names the held unit and what it waits for, `later` and `setAside` are both returned, and nothing wrong is built. CAN WAIT; it does not stop the push. The fix is sound: this is the only exit that ends a call with `later` held and no re-call sentence, because the non-alongside CONVERGING return already orders a re-invoke of its own. The absence row at test line 4317 is unaffected as long as `nextAction` stays absent when both strings are empty. | sound | - | gate:unattended-build self-test |
| 4 | verification | tools/workflows/unattended-build.template.js@651436b7:3745 | medium | low | confirmed | CAN WAIT; does not stop the push. The key and the filter are both new in this diff, so the gap is in scope. At 40c92527fb the template sets `setAside: deferred` on exactly six returns: 2566, 2596, 2917, 3509, 3683 and 3745. `git grep setAside` over tools, skills and memory/guides finds one assertion, tools/workflows/unattended-build.test.sh@cdf764ae:4542, and its `"roster":[]` fixture reads the 3683 return only. README:381 says "every return lists the ids under `setAside`". The four new LU2 M3 fixtures (4536 in a loop of three, and 4540) all pass `"mode":"attended"`. The two unattended deferred rows (4528-4531) read only the writers and `later`, never the roster. I ran the render under node, unattended, with unit 1 DONE, unit 2 deferred and READY, and unit 3 READY. It returned roster [A-tBFix-3] and setAside [A-tBFix-2], so the shipped behaviour is right. With the 2879 filter narrowed to attended mode, the same call returned roster [A-tBFix-2, A-tBFix-3], and by reading the suite no row would catch that. I did not run the suite. Graded low because only regression coverage is missing and today's output is correct on every exit. The fix is sound: with 4542 it covers all six returns that carry the key, plus the unattended roster. My mutation shows the proposed roster row would go red, and the suite already has fixtures reaching the walk-red, deferred-platform and DEGRADED exits. | sound | rule-stated-with-no-check-that-fails | class:rule-stated-with-no-check-that-fails |
| 5 | verification | tools/workflows/unattended-build.template.js@651436b7:3675 | low | low | confirmed | Can wait; it does not stop the push. At 40c92527 the diff adds `unbuiltText` (template 3674-3675), the reworded log line (3676-3677) and the `chainRecord` clause (3697), and fix record item 2 asks for the log line, the note and that clause to change. A grep of tools/ for `held back: `, `no unit is left` and `every other one being` hits only the template, never the suite. The one row on the text (tools/workflows/unattended-build.test.sh@cdf764ae:4541) has units 1 and 3 DONE and unit 2 deferred, so `laterUnits` is empty, and it reads only the note. The FA15 AC9 row wants `no unit awaits dispatch`, a prefix common to both branches, and its fixture A_UNITS (line 839) has one unit and no `deferred`. Dropping the `laterUnits` term or restoring the old clause would therefore keep every row green. By reading, the shipped text is correct: `laterText` gives `<id> waits for <ids>` and both lists are joined. Only regression coverage is missing. The fix record asked for just the one note row that exists, so no ordered test was skipped. Fix: the held-back row reds when the `laterUnits` term is dropped, and the chain row reds when the old clause is restored. Reading the log line as well covers the third text. All three share `unbuiltText`, and the added rows break no caller. | sound | rule-stated-with-no-check-that-fails | class:rule-stated-with-no-check-that-fails |
