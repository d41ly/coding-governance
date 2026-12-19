**Serves:** diff-review DEPL-dBlankedReceipt-5
**Caused-by:** DEPL-dBlankedReceipt-5

# Closing diff review, round 1: DEPL-dBlankedReceipt-5, the spec-format check's lookup cutoff read from the staged tree and both merge tips

Tier-2 review, full intensity, synthesized by gov-synthesizer from gov-reviewer finders and gov-skeptic batches. The unit was adopted by discovery after the build's closing review converged at round 2.

Range: f651fbfca4641053b0dc4ffb765afd87c58d87db...df09346b61a18d351b17445df3bfed04defd064b · ROUND 1 · the range holds the pass commit df09346b6 and the dead-path widen record bbd501592.

## Verdict: BLOCKED

The unit's new five-case fixture arm never builds the history it describes, because every fixture commit calls a command that does not exist. The arm therefore cannot show the --staged merge cutoff working or failing. Separately, the engine change sets a stale cutoff when the lookup was deleted, re-added and is now deleted again. By item: 1 blocker, 0 high, 1 medium, 0 low (2 items). By raw confirmed finding: 2 blocker, 2 high, 1 medium, 0 low (5 findings). Four confirmed findings describe the one fixture defect and form one item.

Review shape: intensity full, raw 7, confirmed 5, refuted 1, merged 1, unverified 0 (0 uncertain), precision 0.86.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 2 | 0 | 1 | 1 | 0 | 0 | 0.50 |

## Run integrity

- Lenses: 5/5 returned, 0 died.
- Skeptic batches: 4/4 returned, 0 died.
- Demotions and discards: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted, 0 spurious verdicts discarded, 0 duplicates.
- Merged: 1 duplicate refutation was counted as a merged confirmation. That is id 6 (intent), refuted only as a duplicate of id 5.
- Fixes on confirmed findings: 4 judged sound, 1 judged UNSOUND, 0 judged INSTANCE-ONLY, 0 none proposed, 0 NOT JUDGED.
- Severity on confirmed findings: 0 UNGRADED by the skeptic, 2 RE-GRADED by the skeptic (id 2 from blocker to high, id 3 from low to medium).
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer.
- Intent: 1 spec document supplied as `specs`, beside the range's commit messages.
- Checklist: 47 items, acquired by the harness from `--for-diff` over the range, each assigned to one of 5 lenses (security 10, correctness 10, seams 9, verification 9, intent 9).
- By design: the caller's byDesign.

Every lens and every skeptic batch returned, so this run is complete.

## Items

### B1 (BLOCKER): the S6 fixture arm calls a command that does not exist, so no fixture history is ever built

Ids: 1 (high), 2 (high), 4 (blocker), 5 (blocker).

Where: tools/memory-tree/check-memory-hygiene.test.sh@df09346b:4972, and the same defect at :4975, :4976, :4978, :4980 and :4982. The helper is defined at tools/memory-tree/check-memory-hygiene.test.sh@df09346b:4964.

What is wrong: In the new `run_lookup_case` arm, all six fixture commits are spelled `run_dated_commit2026-08-20T00:00:00 base`, with no space between the function name and the date. `cat -A` on the blob confirms there is no whitespace there. Bash reads the whole thing as one unknown command word and exits 127, so `run_dated_commit()` is never called. The setup block is wrapped in `{ ... } >/dev/null 2>&1`, which hides the error. The arm is new in this range: the base f651fbfca has no `run_dated_commit` or `run_lookup_case`.

Consequence: No case ever gets a commit, so HEAD stays unborn in every case.
- **merge:** `git checkout -q main` fails on the unborn branch and the `&&` chain stops. No deletion is committed, MERGE_HEAD is never created, and the both-tips ancestry path, which is the AC the unit exists for, is never exercised.
- **indel:** there is no deletion in history, so its `hit 'stopped counting at its deletion, 2026-09-01)'` cannot be met.
- **shallow:** the arm clones a repository with no commits, so `cd s` fails and its skip-line `hit` cannot be met.
- **held and deleting:** these run against an unborn HEAD with the lookup still in the index. Their `miss` lines pass for reasons unrelated to the behaviour under test.

The arm therefore either reds on its broken fixture or passes without testing anything. It never reds or greens on the cutoff behaviour. The acceptance ledger proves AC1 to AC5 only through the spec's separate `fx` helper, which spells the call `c 2026-...` with a space. So no check in the tree exercises this unit's changed behaviour, and `check-memory-hygiene.test.sh` is a gate leg.

Grades: all four findings describe one defect, and each keeps its binding grade.
- **Ids 1 and 2, high:** their skeptics held that in the merge case the chain stops before spec 64 is written, so the preceding `hit '2026-09-02-spec-tFixture-64.md is staged as A'` sanity line reds. On that reading the merge path is not falsely certified, but the next change has no working guard.
- **Ids 4 and 5, blocker:** their skeptics held that the arm meant to observe D8 going red first cannot go red, and that the held and deleting cases pass whatever the engine does. On that reading it is a gate that certifies what it does not check.

The two readings disagree about whether spec 64 is staged before the chain breaks. Either way, the item is a blocker.

Fix (judged SOUND by the skeptic, ids 1, 2, 4 and 5):
1. Insert the missing space at all six call sites: `run_dated_commit 2026-08-20T00:00:00 base`, and the same at :4975, :4976, :4978, :4980 and :4982.
2. Stop the fixture block from discarding failures silently. Use `set -e` inside the subshell's fixture block, or add `|| exit 1` after each commit.
3. Make each case prove its own setup before the engine runs, and fail the case if a check fails:
   - in every case, `git rev-parse -q --verify HEAD` succeeds;
   - in merge, `git rev-parse -q --verify MERGE_HEAD` succeeds;
   - in merge and indel, `git log --diff-filter=D -- '*/reuse_lookup.py'` is non-empty;
   - in deleting, the lookup is in `git ls-tree HEAD` but not in `git ls-files`.
4. The main loop then runs the suite. It should see the merge case red against the base engine: f651fbfca, the base kit exported from 16191ff7, or the S3 ancestry-path line reverted to `$c12_ldel..HEAD` and the presence test read from HEAD's tree. It should see all five cases green against the unit's engine, as the spec's §7 requires.

Left-shift gate: Add an arm to the shell-hygiene leg that flags a command word made of a function name defined in the same file followed directly by a digit, such as `run_dated_commit2026`. Also require that any fixture setup block redirected to `/dev/null` ends in a liveness assertion of the state it built. The class `fixture-passes-by-finding-nothing` already has an open gate item (TOOL-aPrunedIndex-25), and this instance is more evidence for that item.

Twin note: none. Id 6 (intent) is the same defect as id 5. It was counted as a merged confirmation, not a refuted twin.

### M1 (MEDIUM): when the lookup was deleted, re-added and deleted again, the deleting commit gets the old deletion's cutoff

Ids: 3 (medium).

Where: tools/memory-tree/check-memory-hygiene.sh@df09346b:2369, the c12_lcut block.

What is wrong: The rule "a parent still holds the lookup, so this commit is the one taking it out, no cutoff" runs only under `if [ -z "$c12_lrow" ]`. `c12_lrow` is `git log -1 --diff-filter=D ... $c12_tips -- '*/reuse_lookup.py'`. Take a --staged commit that deletes the lookup, where HEAD's tree holds it because it was deleted once before and then re-added. The log finds the old deletion, `c12_lcut` takes that old date, and the per-tip presence test never runs. The base f651fbfca gated the whole block on HEAD's tree holding the lookup, so it set no cutoff for this commit. This diff introduced the regression.

Consequence: The path is reachable but rare, for example when an adopter re-installs the codebase-map kit and later retires it again. The deleting commit is refused for any spec that cites the lookup and is dated between the two deletions. This contradicts the arm's own rule and the help/reuse.md sentence. The check fails closed and passes nothing wrongly, so the effect is contained. Id 3 keeps its binding grade, medium (the skeptic regraded it from low).

Fix: The skeptic judged the finder's fix UNSOUND. Its corrected fix:
1. When the staged tree lacks the lookup, split the tips by presence.
2. Run `git log -1 --diff-filter=D`, and set `c12_ldel`, only over the tips whose trees lack `/reuse_lookup.py`.
3. If every tip holds the lookup, leave `c12_lcut` empty.
4. If no tip holds it and no deletion is found, use `0000-00-00`.
5. Add fixture cases for a delete, re-add, staged-delete history, and for a merge whose HEAD still holds the lookup.

Left-shift gate: Add the delete, re-add, staged-delete case and the HEAD-holds-it merge case to the arm, once B1 makes the arm live. Record the instance against the class `guard-above-a-fold-makes-its-fallback-dead`: the empty-lookup guard placed above the presence fallback leaves that fallback dead whenever any earlier deletion exists.

Twin note: none.

## Refuted findings, flagged and not counted

- **Id 7 (intent):** the claim was that the pass commit marks the unit and build CLOSED while S6 and AC8 are still owed. It was refuted: BUILD-METHOD gives a new arm's red-first observation and the gate legs to the main loop after the pass commit, and units 1 to 4 of this build did the same. It describes a different defect from every confirmed finding, so it is not a twin.

review-shape kind=diff-review round=1 intensity=full at=synth raw=7 confirmed=5 refuted=1 merged=1 unverified=0 blocker=2 high=2 medium=1 low=0 agents=10 out-tokens=41418 trigger=owed shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=4 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/memory-tree/check-memory-hygiene.test.sh@024d66fa:4972 | high | high | confirmed | `git show df09346b6:tools/memory-tree/check-memory-hygiene.test.sh \| cat -A` shows `run_dated_commit2026-08-20T00:00:00 base$` with no space at all six call sites (base, side, deleted x3, spec). The function defined just above them is never called. The arm is new in this range: the base f651fbfca has 0 occurrences of run_dated_commit. All setup output goes to `>/dev/null 2>&1`, so no fixture commit is made and HEAD stays unborn. In the merge case `git checkout -q main` fails, the && chain stops before spec 64 is written, and the `hit ... tFixture-64.md is staged as A` sanity line has nothing to match. The indel case's `hit 'stopped counting at its deletion'` cannot match either. check-memory-hygiene.test.sh is a gate leg (tools/gate-legs.json@ab2d4cd6:3762). So the arm cannot exercise AC1, AC3 or AC4, and the regression test for the --staged merge cutoff does not exist as written. Graded high rather than blocker: the hit sanity lines turn the broken fixture into a red, so the arm does not falsely certify the merge path, but the next change has no working guard. | sound | fixture-passes-by-finding-nothing | class:fixture-passes-by-finding-nothing |
| 2 | correctness | tools/memory-tree/check-memory-hygiene.test.sh@024d66fa:4972 | blocker | high | confirmed | Same observed defect as id=1. All six calls are literally `run_dated_commit2026-...` (cat -A), each exits 127, setup output is discarded and HEAD stays unborn. The finding overstates one point. In the merge case the chain stops before write_lookup_spec runs, so the preceding `hit '2026-09-02-spec-tFixture-64.md is staged as A'` should red; the `miss` is not certified on its own. The held and deleting cases can still pass for reasons unrelated to what they test. Either way the arm never builds a merge with MERGE_HEAD, so the unit's central AC is not tested. It is not a vacuous certification, because the sanity hit guards the merge case, so this is high, not blocker. Duplicate in substance of id=1, but both are confirmed. | sound | vacuous-any-over-an-empty-input | class:fixture-passes-by-finding-nothing |
| 3 | correctness | tools/memory-tree/check-memory-hygiene.sh@116f6f01:2369 | low | medium | confirmed | Confirmed by reading the code. At df09346b6 (check-memory-hygiene.sh, c12_lcut block) the per-tip presence loop runs only under `if [ -z "$c12_lrow" ]`. c12_lrow is `git log -1 --diff-filter=D ... $c12_tips -- '*/reuse_lookup.py'`. If the lookup was deleted, re-added and is now deleted again in the index, that log finds the old deletion, so c12_lcut is set to the old date and the presence test on HEAD (which holds the file) never runs. The base at f651fbfca gated the whole block on `git ls-tree HEAD` holding the lookup, so the same --staged commit got no cutoff there. This diff introduced the regression. The path is reachable but rare (a kit re-installed and then retired again). The effect is contained: only the deleting commit is refused, and only for specs dated between the two deletions that cite the lookup. It fails closed and certifies nothing wrongly, so medium. | unsound | - | class:guard-above-a-fold-makes-its-fallback-dead |
| 4 | seams | tools/memory-tree/check-memory-hygiene.test.sh@024d66fa:4972 | blocker | blocker | confirmed | Confirmed. `git show df09346b6:tools/memory-tree/check-memory-hygiene.test.sh \| grep -n run_dated_commit \| cat -A` prints the definition at 4964. Lines 4972, 4975, 4976, 4978, 4980 and 4982 each read `run_dated_commit2026-...` with no space, which bash treats as an unknown command (rc 127). The whole fixture block is wrapped in `{ ... } >/dev/null 2>&1`, so the errors are hidden. The base commit is never made, so HEAD stays unborn, and the merge, indel, shallow and deleting cases never build the history they describe. In the merge case, `git checkout -q main` and the `git rm` chained after it fail, so the lookup stays in the index and the engine sets no cutoff. Its hit and miss then pass whether or not the fix is present. The arm meant to show D8 going RED first cannot go red, so it is a gate that certifies what it does not check. | sound | - | class:fixture-passes-by-finding-nothing |
| 5 | verification | tools/memory-tree/check-memory-hygiene.test.sh@024d66fa:4972 | blocker | blocker | confirmed | At df09346b6, tools/memory-tree/check-memory-hygiene.test.sh defines `run_dated_commit()` at line 4964. All six calls in the new arm are spelled `run_dated_commit2026-...` with no space after the name (4972, 4975, 4976, 4978, 4980, 4982): grep for `run_dated_commit[0-9]` returns 6 lines. Running `bash -c 'run_dated_commit(){ :; }; run_dated_commit2026-08-20T00:00:00 base; echo rc=$?'` printed `command not found` and rc=127. The setup block is wrapped in `{ ... } >/dev/null 2>&1`, so these errors are hidden, and the `&&` chains stop before the deletion, the checkout and the merge, so HEAD is never born. The arm is new in this diff: the base f651fbfca has no `run_dated_commit` or `run_lookup_case`. So the arm cannot reach the merge, indel or shallow paths it claims to cover. The merge case's `miss` holds for reasons unrelated to D8, and the indel and shallow `hit` lines cannot be met. The unit's only lasting check therefore either fails or certifies behaviour it never runs. | sound | fixture-plants-a-state-no-writer-makes | class:fixture-passes-by-finding-nothing |
| 6 | intent | tools/memory-tree/check-memory-hygiene.test.sh@024d66fa:4972 | blocker | - | refuted | duplicate of id=5: this is the same defect, the six `run_dated_commit2026-...` calls with no space at lines 4972-4982. I observed it the same way: grep found 6 malformed calls, and the probe returned command not found with rc=127. The proposed fix is the same too: add the space and assert HEAD and MERGE_HEAD are live after setup. | sound | staged-break-substitutes-a-synthetic-value | - |
| 7 | intent | memory/builds/dBlankedReceipt/spec/2026-12-19-spec-DEPL-dBlankedReceipt-5.md:3 | medium | - | refuted | The facts are right, but the process works this way on purpose. df09346b6 does change the spec's Status from INPROGRESS to CLOSED, and the ledger does say 'AC8 — owed to the close' and that the arm's RED-first observation is 'the main loop's, at the close'. The build method says that is how it should be. memory/guides/BUILD-METHOD.md around lines 200-208 says a pass runs no gate or suite, that 'a new arm's RED-first observation is the main loop's, at the close (M8). After a unit pass's commit the main loop runs the pass legs'. Lines 286-288 also say the main loop records the seen-red line in a later `Pass: none` commit. So the RED/GREEN observation and the gate legs (check-dead-paths.sh is a gate, which the pass may not run) come after the pass commit by design. This build's other units did the same. The pass commits for DEPL-dBlankedReceipt-1 (67592e4be), -2 (09ecc844e), -3 (731f34996) and -4 (6351a649e) each change INPROGRESS to CLOSED in the pass commit. The unit followed the method's sequence and broke no rule. The finding's claim that the CLOSED status asserts verification that has not happened misreads what the method means by CLOSED at the pass commit. | unsound | - | - |
