**Serves:** diff-review TOOL-dBridgedDrive-1
**Caused-by:** TOOL-dBridgedDrive-1

# dBridgedDrive — Tier-2 diff review, round 2

*2026-12-25. Subject: the fix pass of one unit, TOOL-dBridgedDrive-1, answering round 1 (`memory/builds/dBridgedDrive/reviews/2026-12-25-review-TOOL-dBridgedDrive-1-diff-review-round1.md`). The tag index's conf key now names the kit path, so a kit outside the repository leaves no rows that a normal caller is served. The relative-path census clears a block's call only where the block's text is the canonical one. It refuses where its own directory is outside the root. The suite's outside-the-root table runs under two shapes of `relpath`. Three finder lenses ran, then one skeptic batch prompted to refute each finding, then this synthesis. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer.*

**Range reviewed: `f8b48c97478b715baf87ce32fdf1c369ecdd03e6...65ad04c7b2fc8778ce3f406f371505f9c44af0eb`**

**Round: 2.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER or HIGH.
One item is MEDIUM.

M1: the new `outside-kit` test checks only half of what `--gc` deletes for a kit outside the repository.
The shipped collector is right today, so what is missing is a check.

This was a light review.
The security and intent lenses did not run, so their classes were swept only through the checklist shares.

## Review shape

Intensity light, raw 1, confirmed 1, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| correctness | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| seams | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| verification | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 1 item, 0 BLOCKER, 0 HIGH, 1 MEDIUM, 0 LOW.
Adjudicated tally by raw confirmed finding: 1 finding, 0 BLOCKER, 0 HIGH, 1 MEDIUM, 0 LOW.
The finding keeps its binding grade.

Run integrity:

- Lenses: 3/3 returned, 0 DIED.
- Skeptic batches: 1/1 returned, 0 DIED.
- 0 contradictory verdicts and 0 orphaned duplicate refutations were demoted to unverified.
- 0 duplicate refutations were counted as merged confirmations, 0 spurious verdicts were discarded, and there were 0 duplicates.
- Fixes on confirmed findings: 1 judged sound, 0 judged UNSOUND, 0 judged INSTANCE-ONLY, 0 with none proposed, 0 NOT JUDGED.
- Severity on confirmed findings: 0 UNGRADED by the skeptic, 0 RE-GRADED by the skeptic.
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.

Intent: 2 spec documents were supplied as `specs`.
Checklist: 35 items, acquired by the harness from `--for-diff f8b48c97478b715baf87ce32fdf1c369ecdd03e6..65ad04c7b2fc8778ce3f406f371505f9c44af0eb`, each assigned to exactly one of 3 lenses: correctness 12, seams 12, verification 11.
By design: the caller's byDesign.
Dispositions: unclassed refuse, with 35 class slugs and 260 leg names from `tools/gate-legs.json` handed over.

Each citation below is pinned to the file's blob at `65ad04c7`.

## Items

### M1 — MEDIUM — the `outside-kit` test never checks that `--gc` deletes the outside kit's `tree_built` row (finding 1)

**Where:** `tools/playbook/gov_tag.py@c36cdd32:1458`, in the `outside-kit` plant of `run_fixture`.

**What is wrong:** A build leaves two kinds of row in the tag index. `path_row` rows hold the results under the conf key. One `tree_built` row says that this tree is complete under the build's versions digest. `--gc` deletes both for a kit outside the repository, in two separate loops. The plant's comment says `--gc` collects what the outside kit built, and `help/tags.md@35566202:95` and `memory/builds/dBridgedDrive/build/2026-12-25-build-TOOL-dBridgedDrive-1-deviation-2.md@6afb7948:8` say it too. After `--gc`, though, the plant counts only the `path_row` rows. Its before-and-after dump cannot show the gap, because that dump reads only the inside kit's own `tree_built` rows.

The skeptic re-ran the evidence in memory, with no file changed:

| `--gc` as run | outside kit's rows afterwards | plant |
|---|---|---|
| as shipped | none | passes, rc 0 |
| digest loop collects nothing | its `tree_built` row stays | passes, rc 0 |
| conf-key loop collects nothing | 15 `path_row` rows stay | FAILED, rc 1 |

The finder also reports that the plants `two-versions`, `served-across`, `gc-predates` and `released-rows` stay green when the digest loop collects nothing. The skeptic did not re-run that claim, and the verdict does not rest on it.

**Consequence:** A later edit can break the loop at `tools/playbook/tag_index.py@b4bbb19e:1283` and this test stays green. `--gc` would then delete the outside kit's results and keep the row that calls them complete. `build_index` returns early on that row (`tools/playbook/tag_index.py@b4bbb19e:1069`), so the outside kit would be served an empty index as complete. That is the same class of fault as round 1's H1. The shipped collector deletes both kinds today, hence MEDIUM.

**Fix (judged SOUND by the skeptic):**

- Add to `left` the count `SELECT COUNT(*) FROM tree_built WHERE versions=?` with `(ctx["digest"],)`. The `two-versions` plant already does this at `tools/playbook/gov_tag.py@c36cdd32:1407`.
- Read both counts before `run_gc` too, and require each to be non-zero. Then `left == 0` cannot pass on rows that never existed.
- Observe the plant red with the `tree_built` delete loop of `remove_dead_versions` removed.

An alternative the finder offers: load the view for `ctx` again after `--gc`, and require as many rows as the first build gave.

**Left-shift gate:** the plant itself, once it counts both tables. It is a row of `tools/playbook/adopt-playbook.sh@7d4fbdcb:416`, which the leg `playbook render selftest` runs. That leg is `subject: kit`, so it runs only when self-tests are asked for. This is an instance of the bug class `rule-stated-with-no-check-that-fails`. Add this case to that class's entry: where a comment says a step deletes a build's rows, name every table the build writes, and count each one before and after.

## Unverified findings

None.

## Refuted findings and twins

None.

review-shape kind=diff-review round=2 intensity=light at=synth raw=1 confirmed=1 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=1 low=0 agents=5 out-tokens=36513 trigger=owed shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=1 count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | verification | tools/playbook/gov_tag.py@c36cdd32:1458 | medium | medium | confirmed | I read the plant at tools/playbook/gov_tag.py@c36cdd32:1434-1470. After run_gc it counts only `path_row WHERE conf=ctx['conf']`. read_dump cannot catch the gap, because read_index_rows keeps only tree_built rows whose versions equal the inside kit's own digest. I re-ran the evidence with an in-memory wrapper around remove_dead_versions and edited no file. Unmutated: only b5b1675b98fa stays in tree_built, rc 0. With every stored digest treated as live, the outside digest survives --gc on the same live tree (0a124f4e8743 in the first case, b5895f8e47d4 in the second), yet the plant prints `--gc left 0 of its rows ... held` and rc 0. With every conf key kept instead: `left 15`, FAILED, rc 1. So only the digest half is unarmed. The plant does assert that the digest set read_live_versions derives equals the inside build's, but that does not exercise the DELETE. The consequence is real: build_index returns early when tree_built holds (tree, digest), so a surviving row whose path_row rows are gone would serve an empty index as complete. The plant and its comment (`--gc` collects what the outside kit built) are new in this diff, so it is in scope. The shipped collector is correct today, so the effect is contained to a missing check. Fix: counting tree_built rows under ctx['digest'] turns the plant red under the digest mutant, since that row is exactly what survives. The pre-gc non-zero requirement holds on the shipped code, because the outside kit writes 15 path_row rows and one tree_built row before --gc and the second build's remove_dead_holders does not drop the live tree. I did not re-run the finder's claim about the four other plants; the verdict does not depend on it. | sound | rule-stated-with-no-check-that-fails | class:rule-stated-with-no-check-that-fails |
