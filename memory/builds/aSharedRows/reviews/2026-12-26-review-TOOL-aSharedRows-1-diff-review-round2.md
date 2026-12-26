**Serves:** diff-review TOOL-aSharedRows-1
**Caused-by:** TOOL-aSharedRows-1

# aSharedRows — Tier-2 closing diff review, round 2

*2026-12-26. Subject: the cumulative diff landing on main, the three commits after round 1's subject, all of one unit,
TOOL-aSharedRows-1: the round-1 records, the fold of round 1's fixes, and the record of the new arms seen red. Roles:
finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer.*

**Range reviewed: `0fb9c53739ccf79efb56e8d6e4ad7902d04bbaa1...7a3534fd751fe9b9e90fec568eb7036e40a40a82`**

**Round: 2.**

## Verdict: CLEAN WITH FIXES

The one confirmed finding is LOW: the acceptance ledger quotes a row count that the fold changed.
It is a stale record, with no effect on behaviour.
No finding was confirmed against the code.

## Review shape

Intensity full, raw 1, confirmed 1, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| correctness | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| seams | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| verification | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| intent | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |

The adjudicated tally, both ways:

| counted by | BLOCKER | HIGH | MEDIUM | LOW | total |
|---|---|---|---|---|---|
| item | 0 | 0 | 0 | 1 | 1 |
| raw confirmed finding | 0 | 0 | 0 | 1 | 1 |

The finding keeps its binding grade.

## Run integrity

- Lenses: 5/5 returned, 0 died. Skeptic batches: 1/1 returned, 0 died.
- Verdicts: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted, 0 duplicate
  refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 1 judged sound, 0 unsound, 0 instance-only, 0 with none proposed, 0 not judged.
- Severity on confirmed findings: 0 ungraded by the skeptic, 0 re-graded by the skeptic.
- Unverified findings: 0 answered uncertain, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Intent: NEITHER `specs` nor `context` was supplied to this run.
- Checklist: 32 items, acquired by the harness from `--for-diff 0fb9c53739ccf79efb56e8d6e4ad7902d04bbaa1..HEAD`, each
  assigned to exactly one of 5 lenses: security 7, correctness 7, seams 6, verification 6, intent 6.
- By design: none supplied, no caller `byDesign` and a block of 0.
- Refuted findings shown: 0. Same-address pairs shown: 0. So there is no twin to flag.
- Dispositions: `unclassed` is refuse, with 32 class slugs handed from the checklist and 260 leg names read from
  `tools/gate-legs.json`.

## Findings

### 1. LOW — the acceptance ledger still quotes the row count from before the fold

**Findings:** 1 (LOW)

**Where:** `memory/builds/aSharedRows/build/2026-12-26-build-TOOL-aSharedRows-1-1-acceptance-ledger.md@7a3534fd:14`

**What is wrong.** The ledger's AC4 line says that step 5 of the `dead-on-build` plant prints
`collected: 20 rows of 3 versions`. The fold of round 1 changed that step in `tools/playbook/gov_tag.py`. It now first
stores rows under the conf key of a second charter, `LOST.md`, at extractor versions that are still live.
`remove_dead_versions` in `tools/playbook/tag_index.py` deletes those rows in its `for key in confs - keys` loop and
adds them to the printed total. A skeptic ran the plant at `7a3534fd`: it exits 0 and step 5 prints
`collected: 28 rows of 3 versions`. The fold added two seen-red lines to the ledger, and neither says that the older
reading is superseded.

The skeptic also checked these other readings in the ledger:

- `0 of 24 rows written again`, in the same AC4 line, still matches.
- The green readings of AC1 to AC3 still match.
- AC5 names steps 4, 6, 7 and 8, which is still true, but it omits the new step 9.

**Consequence.** A reader who re-runs AC4's command gets 28 where the evidence says 20, and cannot tell a changed plant
from a changed collection. No behaviour is affected.

**Fix (judged SOUND by a skeptic).** Run `python tools/playbook/gov_tag.py --fixture --plant dead-on-build` at the fold
commit and put the count it prints in the AC4 line, or mark the present reading as taken at `2d35755081`. In the same
edit, re-read the AC1 to AC3 and AC5 lines against the new output, and name step 9 in AC5.

**Left-shift gate.** No leg fits, because a leg would have to re-run every command a ledger quotes and compare the
output. The class entry `memory/gotchas/amendment-leaves-its-other-half-standing.md` already states the check: a red
fix that changes a suite re-reads the unit's ledger and deviations. Add this instance to that entry, and put the check
in the fix brief of any fold that edits a plant, so that the re-read happens before the fold's records commit.

**Disposition:** `class:amendment-leaves-its-other-half-standing`

## Unverified findings

None.

review-shape kind=diff-review round=2 intensity=full at=synth raw=1 confirmed=1 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=0 low=1 agents=7 out-tokens=25301 trigger=- shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=- count=0 state=-

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | intent | memory/builds/aSharedRows/build/2026-12-26-build-TOOL-aSharedRows-1-1-acceptance-ledger.md:14 | low | low | confirmed | I ran the single plant `gov_tag.py --fixture --plant dead-on-build` at 7a3534fd. It exits 0 and step 5 prints `collected: 28 rows of 3 versions`, while the AC4 line of the ledger still quotes `collected: 20 rows of 3 versions`. The diff caused this: step 5 now stores rows under the LOST.md conf key, and the `confs - keys` loop of remove_dead_versions in tools/playbook/tag_index.py adds them to the printed total. The diff appended two seen-red lines to this ledger, and neither says the older reading is superseded. The other half of the AC4 reading, `0 of 24 rows written again`, still matches. AC5 names steps 4, 6, 7 and 8, which is still true but omits the new step 9. This is a stale record with no effect on behaviour. The fix is sound: it replaces or dates the one stale figure. The AC1 to AC3 green readings I reproduced with `shared-rows` ([11, 11]; 1 blob gained rows and 1 of 3 differ; [1, 0] and [0, 1]) still match, so the re-read it asks for covers the remaining instances in the ledger. | sound | - | class:amendment-leaves-its-other-half-standing |
