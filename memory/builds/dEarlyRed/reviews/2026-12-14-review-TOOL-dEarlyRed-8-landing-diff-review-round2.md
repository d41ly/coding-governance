**Serves:** diff-review TOOL-dEarlyRed-3 TOOL-dEarlyRed-8 TOOL-dEarlyRed-9 TOOL-dEarlyRed-10
**Caused-by:** TOOL-dEarlyRed-3

# dEarlyRed — Tier-2 diff review of the cumulative diff landing on main, round 2

*Node `d`, 2026-12-14. This is an adversarial pass over the cumulative diff that lands on main. Five finder lenses ran first, then skeptic batches told to refute each finding, then this synthesis. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer. Intent came from 3 spec documents supplied as `specs`, read beside the range's commit messages. The checklist had 73 items, each assigned to exactly one lens: security 15, correctness 15, seams 15, verification 14, intent 14. By design: none supplied, with no caller byDesign and no block. Every location below is pinned to the file's blob at the reviewed tip `013532a0`.*

**Range reviewed: `4fb2871884abd3219442307544e851dbb2845ff8...013532a0976bc761fb559b2632b253728541b44c`**

**Round: 2.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER or a HIGH.
Two items are MEDIUM, covering all five raw confirmed findings.
M1: none of `check_entry_bound`'s binding comparisons has a committed arm, apart from the missing-record refusal.
M2: the cached fail branch's new L-side KF14 guard and its rewritten MIXED counts have no committed arm.
Both items are regression gaps: the code behaves correctly at the tip, and nothing stops the round-1 fixes from being undone.

## Review shape

Review shape: intensity full, raw 5, confirmed 5, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| correctness | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| seams | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 0 BLOCKER, 0 HIGH, 2 MEDIUM, 0 LOW.
Adjudicated tally by raw confirmed finding: 0 BLOCKER, 0 HIGH, 5 MEDIUM, 0 LOW.
M1 holds findings 1, 2 and 5. M2 holds findings 3 and 4.
Every finding keeps its binding grade.

### Run integrity

Lenses: 5/5 returned, 0 DIED.
Skeptic batches: 5/5 returned, 0 DIED.
Demotions: 0 contradictory verdicts demoted to unverified, and 0 orphaned duplicate refutations demoted to unverified.
Merges and discards: 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
Fixes on confirmed findings: 3 judged sound, 0 judged UNSOUND, 2 judged INSTANCE-ONLY, 0 none proposed, 0 NOT JUDGED.
An INSTANCE-ONLY fix cures the cited instance and leaves its class standing.
An unjudged fix would be the finder's proposal and nothing more.
Severity on confirmed findings: 0 UNGRADED by the skeptic, 0 RE-GRADED by the skeptic.
Unverified findings: 0 answered UNCERTAIN by a skeptic, 0 with no usable verdict.
Lens notes: none supplied, so every lens ran on the kit's generic brief.
Refuted findings shown: 0. Same-address pairs shown: 0. No twin is flagged.
Dispositions: unclassed refuse; 73 class slugs handed; 234 leg names read from tools/gate-legs.json.
Every integrity counter is zero, so this run is complete.
The zero counts for security and correctness come from lenses that returned.

## MEDIUM

### M1 — `check_entry_bound`'s binding comparisons have no arm that can go red (findings 1, 2, 5)

**Where:** `tools/run-gates/attr_cache.py@afb23a8d:297-320`.
Finding 1 cites `tools/run-gates/attr_cache.py@afb23a8d:311`.
Finding 2 cites `tools/run-gates/attr_cache.py@afb23a8d:319`.
Finding 5 cites `tools/run-gates/attr_cache.py@afb23a8d:297`.
The one arm is `tools/run-gates/run-gates.test.sh@319cbaef:3126-3151`.

**What is wrong:** TOOL-dEarlyRed-9 added `check_entry_bound`, which binds an attribution cache entry to the run record that earned it.
It refuses an entry on these checks:
- a malformed run id or index (`RUN_ID_RE`, :301-302);
- a missing run record (:305);
- the header's head, tree_clean and worktree (:311-312);
- the leg row's status and rc (:314-315);
- the digest of the record's output copy (:316-317);
- the digest of the cached `<key>.out` (:319-320);
- and the version-1 entry shape, which has no index or digest lines.
Only the missing-record refusal has a committed arm.
7c's AC7 case runs `rm -rf .git/gate-run/*/` before the bar, so it reaches only `no run record ... holds a header`.
The AC5 control case requires a bound entry to still hit. It catches a check that is too strict, not one that was deleted.
`grep -rln attr_cache tools/` names only attr_cache.py, README.md, run-gates.sh and run-gates.test.sh, so the module has no unit suite.
Spec 9's AC3, AC4 and AC6 were the builder's one-time scratch probes, recorded in the TOOL-dEarlyRed-9 acceptance ledger and never committed.

**Consequence:** Any single comparison can be deleted or collapsed with every gate still green.
Deleting the cached-.out digest check at :319 brings back the round-1 H2 hole: a forged or edited `.out` next to a retained run record would read INHERITED again.
The same holds for the `RUN_ID_RE` guard that stops `../gate-run/r1` path steering.
README.md and help/bar-attribution.md would still say the cache checks four things.
Nothing ships a wrong result today, so the effect is contained and all three findings stay MEDIUM at their binding grade.

**Fix (finding 1's fix judged SOUND; findings 2 and 5 judged INSTANCE-ONLY, so the skeptics' class-level fix is the fix):**
Commit one mutation arm per refusal clause of `check_entry_bound` and `read_entry`. Run it as 7c cases in run-gates.test.sh, or as a direct python arm in the same suite with no fixture bar so it stays cheap.
Over spec 9 §6's fake common dir, write one bound entry and assert `attr_cache.py read` exits 0 as a positive control.
Then make each change alone, assert `read` exits 1 and prints nothing, and restore it and assert exit 0 again:
- run set to `../gate-run/r1`, and a malformed index;
- the header's head set to another sha;
- the header's tree_clean set to `no`;
- the header's worktree set to another root;
- the leg row's status changed from fail to pass;
- the leg row's rc set to 2;
- a byte appended to the record's `<i>.out`;
- a byte appended to the cached `<key>.out`;
- the v1 entry shape, with the index and digest lines stripped.
Add the AC5 positive case: move the record under `common/worktrees/<w>/gate-run/` and assert it still hits.
Raise FLOOR_ASSERTIONS and the shell-role budget row by the new count.
Watch each case go red by removing only its own clause in a scratch copy, not by stubbing a whole return.
The finder proposals for findings 2 and 5 cover a subset of this list: the AC3 fields, plus AC4 and AC6 for finding 5. They cure the cited instance alone.

**Left-shift gate:** Add a `refusal-branch-with-no-arm` entry to the bug-class checklist for any new refusal function. Each `return None` or refusal clause it adds must come with a committed mutation arm, seen red by deleting that clause. Over time, the `harness arms (fail branches armed or pinned)` leg could be extended to count the refusal returns of `attr_cache.py` against the 7c arms that name them.

### M2 — the cached fail branch's L-side KF14 guard and its MIXED counts have no arm (findings 3, 4)

**Where:** `tools/run-gates/run-gates.sh@af5c2183:5462-5464`, the L guard. Finding 3 cites :5464 and finding 4 cites :5463.
The cached MIXED count lines are at `tools/run-gates/run-gates.sh@af5c2183:5474-5477`.
The one new arm is `tools/run-gates/run-gates.test.sh@319cbaef:3112-3125`.

**What is wrong:** TOOL-dEarlyRed-8 added an L-side KF14 guard to the cached fail branch of `derive_attribution`: `if ! grep -q '[^[:space:]]' "$lset"` reads DEAD PROBE with `L's output normalises to nothing ... (KF14)`.
It also rewrote the cached MIXED count lines. At base `4fb28718:5459-5460` they read `tail -n +2 "$lset" | ...`.
The only new arm, 7c's silent case, makes both ends silent, so R's guard at :5459-5461 returns first and the L guard never runs.
AC3's existing `empty` leg (run-gates.test.sh@319cbaef:2987) runs in a fixture that keeps no cache entry at R, so it takes the live R-run path at tools/run-gates/run-gates.sh@af5c2183:5525.
No 7c case produces a cached MIXED. AC is INHERITED, AS is DEAD PROBE, and AP is a miss.
Spec 8 S2 and S4 say these paths are "Observed by AC1 and AC3". AC1's arm never reaches them, and AC3 is a one-time grep of line order, not a gate.

**Consequence:** Two staged breaks leave the canary green.
If the L guard is deleted or reordered, a leg that reds silently at L against a cached R red that printed text reads MIXED with own 0 instead of DEAD PROBE. The cache and a live R run then disagree on KF14.
Under the own-only policy, lib-verdict.sh passes MIXED and blocks DEAD PROBE (tools/run-gates/lib-verdict.sh@a6f9cb04:14,17,31). A bar under that policy would land a red that made no comparison.
If a `tail -n +2` is put back on the set counts, the cached MIXED counts drop the first body line and report wrong inherited and own figures.
Nothing behaves wrongly today, so the effect is contained and both findings stay MEDIUM at their binding grade.

**Fix (judged SOUND by the skeptic, for both findings):**
Add two 7c cases built with `build_cache_fixture`.
In the first, the leg prints `bad` and exits 1 at A, then exits 1 silently once commit B changes a tracked data file the script reads.
Assert that the attributed bar at B prints `GATE attr  <leg>  DEAD PROBE · L's output normalises to nothing` and prints no `R worktree` line.
In the second, the leg prints two lines at A and a different pair sharing one line at B.
Assert `MIXED · inherited 1 · own 1` together with `from R's cached run`.
Raise FLOOR_ASSERTIONS by the new assertions.
See each case red first: once with the L guard at :5462-5464 removed, and once with `tail -n +2` re-added to the set counts.

**Left-shift gate:** Add an `observed-by-claim-no-arm-discharges` entry to the checklist: a spec's "Observed by ACn" line must name a committed arm that reaches the branch, not a one-time grep. A gate could resolve each spec's `Observed by` token to a suite arm id and red when the token names only a ledger probe.

## Dispositions

| finding | disposition | reason |
|---|---|---|
| 1 | class:rule-stated-with-no-check-that-fails | The README and spec state the four binding checks, and no gate fails when one is removed. |
| 2 | class:refusal-branch-with-no-arm | Each refusal branch of `check_entry_bound` except the missing-record one lacks an arm. |
| 3 | class:observed-by-claim-no-arm-discharges | Spec 8's "Observed by AC1 and AC3" claims are not discharged by any committed arm. |
| 4 | class:refusal-branch-with-no-arm | The cached L-side KF14 refusal has no arm that reaches it. |
| 5 | class:refusal-branch-with-no-arm | `check_entry_bound`'s field and run-id refusals have no arm. |

review-shape kind=diff-review round=2 intensity=full at=synth raw=5 confirmed=5 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=5 low=0 agents=11 out-tokens=68217 trigger=- shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=- count=0 state=-

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | seams | tools/run-gates/attr_cache.py@afb23a8d:311 | medium | medium | confirmed | This diff adds check_entry_bound (tools/run-gates/attr_cache.py@afb23a8d:295-319, absent at 4fb28718). It compares the run-id and index shape, the header's head, tree_clean and worktree, the leg row's status and rc, the digest of the record's output copy and the digest of the cached .out. A git grep for attr_cache or check_entry_bound under tools/ outside the module finds only the runner's two call sites and run-gates.test.sh. The module has no selftest. In the suite, the only binding arm is 7c's AC7 case (tools/run-gates/run-gates.test.sh@319cbaef:3126-3151), which runs `rm -rf .git/gate-run/*/`, so only the 'no run record holds a header' return can make it red. The AC5 control case (3100-3115) requires a bound entry to still hit, so it catches a check that is too strict, not one that was deleted. The acceptance ledger for TOOL-dEarlyRed-9 says AC1 to AC6 were the builder's one-time scratch probes. Spec S9 and its `New arm:` line cover AC7 only. So deleting the head, tree_clean, worktree, rc or either digest comparison leaves every gate green. The claim is true and was introduced by this diff. It is graded medium: nothing ships a wrong result today, but the C31 fix has no regression guard, so the effect is contained. | sound | rule-stated-with-no-check-that-fails | class:rule-stated-with-no-check-that-fails |
| 2 | verification | tools/run-gates/attr_cache.py@afb23a8d:319 | medium | medium | confirmed | The finding holds. `check_entry_bound` (tools/run-gates/attr_cache.py, around lines 297-320) was added in this diff. It refuses an entry on several checks: a malformed run id or index, an absent record, the header's head, tree_clean and worktree, the leg row's status and rc, the record output digest, and the cached .out digest. `grep -rln attr_cache` over tools/ finds only attr_cache.py, README.md, run-gates.sh and run-gates.test.sh, so the module has no unit suite. The only cache cases in run-gates.test.sh 7c are AC (records kept, a hit), AS (a silent red) and AP. AP runs `rm -rf "$AP"/.git/gate-run/*/` before the bar, so it only reaches `record is None`. No committed arm changes the header, the row or either .out digest. The dEarlyRed-9 acceptance ledger records AC3 as six probes run once in scratch, which the spec's AC3 text matches, and none of them is committed. So deleting the line-317 or line-319 comparison leaves every committed arm green. The effect is contained to future regressions, because the current code does refuse, so the grade is medium. | instance | - | class:refusal-branch-with-no-arm |
| 3 | verification | tools/run-gates/run-gates.sh@af5c2183:5464 | medium | medium | confirmed | The finding holds as stated. In tools/run-gates/run-gates.sh, the cached fail branch (lines 5455-5477) checks R's body at 5459 and returns before L's guard at 5462-5464 runs. The only committed silent case is the AS case in run-gates.test.sh, added by this diff. There, both ends are silent, so R's guard always returns first and L's guard is never reached. No case in 7c produces a cached MIXED: AC is INHERITED, AS is DEAD PROBE and AP is a cache miss. So the count lines at 5474-5477 are never run. At the base (4fb28718:5459-5460), those count lines read `tail -n +2 "$lset" \| ...`. This diff rewrote them, so the uncovered path is new code from this change. AC3 is a one-time git grep recorded in the ledger, not a gate or suite arm. The unit-8 ledger shows that a scratch probe did exercise the L-side guard once at acceptance, but no committed arm does. Removing L's guard, or putting the second `tail -n +2` back, would leave the canary green. Nothing behaves wrongly today. The consequence is a regression gap on two branches this diff introduced, so the effect is contained. | sound | observed-by-claim-no-arm-discharges | class:observed-by-claim-no-arm-discharges |
| 4 | intent | tools/run-gates/run-gates.sh@af5c2183:5463 | medium | medium | confirmed | The cached L-side guard is new in this diff: the hunk at tools/run-gates/run-gates.sh@af5c2183:5462-5464 adds `if ! grep -q '[^[:space:]]' "$lset"` → `L's output normalises to nothing ... (KF14)`. The only new arm, 7c silent (tools/run-gates/run-gates.test.sh@319cbaef:3119-3127), runs a leg that is silent on both sides, so the R-side guard at 5459-5461 returns first and the test checks only `R's output normalises to nothing`. AC3's 'empty' leg (tools/run-gates/run-gates.test.sh@319cbaef:2987, fixture fx9/e.sh) runs in the A1 fixture, built by build_attr_fixture, which commits R but never runs a bar there. So there is no cache entry at R, and that leg takes the live R-run path (tools/run-gates/run-gates.sh@af5c2183:5525). No other arm in the suite contains `L's output normalises`. Deleting or reordering the cached L guard therefore leaves every arm green, and the 'empty \| text' row in spec 8's table would quietly fall to MIXED. This is a real gap in test coverage for a refusal on a narrow path, and its effect is contained, so I grade it medium. | sound | refusal-branch-with-no-arm | class:refusal-branch-with-no-arm |
| 5 | intent | tools/run-gates/attr_cache.py@afb23a8d:297 | medium | medium | confirmed | In scope: `check_entry_bound` does not exist at base 4fb28718, because grep of the base attr_cache.py finds nothing, so this diff introduced it. Its refusal branches are at tools/run-gates/attr_cache.py@afb23a8d:301-320. They cover the run-id and index regex, a missing record, the header's head, tree_clean and worktree, the leg row's status and rc, the record copy's digest and the cached .out digest. The only new suite coverage in the diff to run-gates.test.sh is 7c's AC7 case, and it runs `rm -rf "$AP"/.git/gate-run/*/`. That reaches only the `no run record ... holds a header` branch (:305). The first 7c case is a control, and it only shows that a bound entry hits. `grep -rln attr_cache tools/` names only attr_cache.py, the README, run-gates.sh and run-gates.test.sh, so no other suite exercises the module. Spec 9 §5 says testing is 'the module probes of §6, and one run-gates suite arm'. AC3, AC4 and AC6 are one-time probes in a scratch directory with no lasting gate. Collapsing any of the field comparisons or the RUN_ID_RE guard would therefore leave every arm green. The effect is contained: the code is correct today, and what is missing is regression protection. That makes it medium. | instance | refusal-branch-with-no-arm | class:refusal-branch-with-no-arm |
