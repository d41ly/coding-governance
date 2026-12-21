**Serves:** diff-review TOOL-dLeanLanding-1 TOOL-dLeanLanding-2 TOOL-dLeanLanding-3 TOOL-dLeanLanding-4
**Caused-by:** TOOL-dLeanLanding-1

# dLeanLanding — Tier-2 diff review, round 1

*2026-12-21. Subjects: build dLeanLanding's four units. TOOL-dLeanLanding-1 makes the unattended close read the backlog listing once for every held-suite ask. TOOL-dLeanLanding-2 names every warned file's growing unit with one routed_commits.py call. TOOL-dLeanLanding-3 adds the leg-manifest key `exclusive`, which dispatches that leg alone after the pool drains. TOOL-dLeanLanding-4 makes `--close` judge every Definition-of-Done item that does not read the bar before the bar runs. The diff also carries the build's records. Five finder lenses ran, then skeptic batches prompted to refute each finding, then this synthesis. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer. Intent came from 5 spec documents supplied as `specs`, read beside the range's commit messages. The checklist had 87 items, acquired by the harness from `--for-diff 5de5f342fef17ab851b9e309c4eb4b304af725ad..HEAD`, each assigned to exactly one lens: security 18, correctness 18, seams 17, verification 17, intent 17. By design: the caller's byDesign, plus 2 invariants from the checklist's by-design block. Security model: local tooling run by the repository's own agents, with no network input.*

**Range reviewed: `5de5f342fef17ab851b9e309c4eb4b304af725ad...abc1d255760c043ed31596a5375dfcf8a00ea9e9`**

**Round: 1.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER.
One item is HIGH: unit 3's AC4 fixture cannot fail when either tail-retry guard for an exclusive leg is removed (finding 2).
Three items are MEDIUM, and three are LOW.
Every confirmed finding is a gap in a check or a record, not a wrong product result: the shipped behaviour is correct today.
Fold the HIGH item and the three MEDIUM items before landing, and watch each new arm go red under its staged break first.
Items H1 and M3 must be folded together, because H1's corrected fixture turns M3's unit mismatch red on every run.

## Review shape

Intensity full, raw 9, confirmed 9, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| correctness | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| verification | yes | 5 | 5 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 7 items, 0 BLOCKER, 1 HIGH, 3 MEDIUM, 3 LOW.
Adjudicated tally by raw confirmed finding: 9 findings, 0 BLOCKER, 1 HIGH, 5 MEDIUM, 3 LOW.
The tallies differ because item M2 holds three findings (4, 7, 8) on one defect.
Every finding keeps its binding grade.

Run integrity: lenses 5/5 returned, 0 DIED.
Skeptic batches 5/5 returned, 0 DIED.
0 contradictory verdicts were demoted to unverified, 0 orphaned duplicate refutations were demoted to unverified, 0 duplicate refutations were counted as merged confirmations, 0 spurious verdicts were discarded, and 0 duplicates were found.
Fixes on confirmed findings: 5 judged sound, 1 judged UNSOUND, 3 judged INSTANCE-ONLY (curing the cited instance and leaving its class standing), 0 with none proposed, 0 NOT JUDGED.
Severity on confirmed findings: 0 UNGRADED by the skeptic, 0 RE-GRADED by the skeptic.
Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
Lens notes: none were supplied, so every lens ran on the kit's generic brief.
The harness showed 0 refuted findings and 0 same-address pairs, so no twin is flagged.
Every count above is zero where it should be, so this run is complete. The zero yield of the security and seams lenses comes from lenses that returned, and it is the evidence a complete run gives.

## Items

### H1 — HIGH — unit 3's AC4 fixture cannot fail on either exclusive-leg tail-retry guard (finding 2)

**Where:** `tools/run-gates/run-gates.test.sh@4d016b7c:4435` (fixture at 4433-4448). The guards are in run_tail_retry at `tools/run-gates/run-gates.sh@e5769c39:5317`.

**What is wrong:** run_tail_retry has two S3 guards. One is `[ "${exclusives[$j]:-}" = 1 ] && continue`, which keeps an exclusive leg's retry out of the tail. The other is the hold loop over EXCL_FROM..di-1, which holds tail retries while an exclusive leg runs. The fixture dispatches o, s and x, with EXCL_FROM=2. Its sleeper `s` runs three seconds, so o times out at about one second while s is still live. The hold loop is then empty because di=2, and o's retry is released beside s before x has been dispatched. x runs alone after s ends. Remove the `continue` and x's retry is released in the tail with nlive=0, so it still runs alone after every first attempt. Remove the hold loop and nothing changes, because o's `.defer` was released before x ran. The `beside 0 neighbours` line reads x's first attempt, which runs alone either way.

**Consequence:** Spec 3's AC4 says 'Red when: a tail retry starts beside an exclusive leg, or an exclusive leg's retry runs in the tail'. Neither staged break turns any of the three AC4 assertions red. The arm comment and the floor count still credit AC4 as covered. That will mislead the next change to run_tail_retry. Behaviour is correct today, which is why this is HIGH and not BLOCKER.

**Fix:** The skeptic REJECTED the finder's fix. This is the skeptic's corrected fix. Drop `s`, so that o is the only ordinary leg. When o times out, nlive=0, so the dispatch pass starts x first and o's `.defer` is held while x runs, which exercises the hold. Without the hold, o's retry overlaps x's sixty-second first attempt. Also give x a non-zero retry duration, for example `bash fx/iv.sh x 1 once`, so that its retry lasts about one second. Then, without the exclusive `continue`, x's retry (0.defer, which globs first) is released in the tail and o's retry is released beside it while x's retry is still running. The overlap check over x's second interval then reliably reads `overlaps`. Watch each staged break go red before landing. Fold M3 in the same change.

**Left-shift gate:** the staged-break step of the build method (M6) should require one recorded red run per guard named in an AC's 'Red when' clause. Each red run deletes that guard alone. An AC whose guard deletion leaves the suite green does not count as covered.

### M1 — MEDIUM — two of load_ask_listing's four refusal branches have no arm (finding 1)

**Where:** `tools/unattended/unattended.sh@9d466e07:14238` (the examined-count check, 14238-14240) and `tools/unattended/unattended.sh@9d466e07:14226` (non-zero exit after non-empty stdout). The only arm is the h9b loop at `tools/unattended/unattended.test.sh@cb32f9f2:17472`.

**What is wrong:** The h9b loop runs `for h9b_m in fail bad`. `fail` exits 3 before printing anything, so it reaches the empty-stdout branch at 14225. `bad` prints a ten-field row, so it reaches the BAD branch at 14234. No fake mode prints a missing, doubled or wrong `examined` count, and none exits non-zero after printing rows. A grep finds no other assertion on either branch's failure text.

**Consequence:** The examined-count check is the listing's only completeness guard. Spec 1's failure table and check_ask_listed's 'WHAT IT DOES NOT CHECK' both depend on it. If the check were deleted, a truncated listing would read as complete. check_ask_listed would then return 1 for every OPEN ask that was dropped, and write_leg_ask and write_inherited_asks would file duplicates. If the rc!=0 branch were deleted, the listing from a generator that failed partway would be trusted. Today both deletions leave every arm green. The shipped code is correct, so the effect is contained.

**Fix (judged SOUND by the skeptic):** Add two FAKE_LISTING modes to h9b's fake generator and add both to the AC4 loop. `count` prints the rows with `examined\t<c+1>`, or with no examined line. `late` prints the full listing and then exits 3. Each mode must print the failure line once per load (3) and still file only beta and gamma, reusing the second beta. For the staged breaks, delete the `if [ "$exn" != 1 ] || [ "$exv" != "$n" ]` block, and separately the `rc != 0` line. Each new mode's assertions must go red while `fail` and `bad` stay green.

**Left-shift gate:** extend the `harness arms (fail branches armed or pinned)` leg to cover load_ask_listing's refusal branches. Each failure string in a function's refusal table must appear in at least one suite assertion.

### M2 — MEDIUM — assertion floors not raised for units 1 and 2's arms (findings 4, 7, 8)

**Where:** `tools/unattended/unattended.test.sh@cb32f9f2:26268` (FLOOR_ASSERTIONS 4425) and `tools/unattended/unattended.test.sh@cb32f9f2:26590` (FLOOR_SHARD_8 1511) do not count h9b, at `tools/unattended/unattended.test.sh@cb32f9f2:17386` (TOOL-dLeanLanding-1). `tools/run-gates/run-gates.test.sh@4d016b7c:399` (FLOOR_ASSERTIONS 619) does not count block 9e4 (TOOL-dLeanLanding-2), the seven `check_hv_value "dLL2 AC3/AC4 ..."` calls at 4128-4134.

**What is wrong:** h9b adds 19 unconditional counted assertions in region eight: AC1 3 hit + 2 same, AC2 3 hit + 2 same, AC3 2 hit + 1 same, and the AC4 loop twice at 2 same + 1 hit. 9e4 adds 7 top-level check_hv_value calls, and each one increments n. The diff raises the floors only for unit 4's 30 (unattended) and unit 3's 1+18 (run-gates). `git log -G'FLOOR_(ASSERTIONS|SHARD)'` names only the unit-3 and unit-4 commits. Spec 1 §7 and spec 2 §7 declare each arm's floor as `none`, and the build followed that declaration.

**Consequence:** Deleting h9b or 9e4, or an early exit before either, leaves both suites above their floors and green. These blocks are the only behavioural checks on the one-listing reuse (AC1's one-start count, AC2's reload after a write, AC4's fallback line) and on the one-process attribution (AC3, AC4). Losing them would still read as coverage. The precedent arm 9e3 was counted into its floor. The effect is a contained guard gap, so MEDIUM.

**Fix:** The skeptic judged findings 7 and 8's fixes INSTANCE-ONLY. This is the skeptic's class-level fix. Raise every floor this diff left below the arms it added. Unattended FLOOR_ASSERTIONS goes 4425->4444 and FLOOR_SHARD_8 1511->1530 for h9b's 19, and run-gates FLOOR_ASSERTIONS goes 619->626 for 9e4's 7. Give each raise a RAISED comment that names its unit and is counted by reading. Amend the §7 floor fields of spec 1 and spec 2 to match. The skeptic judged finding 4's fix SOUND, and it is the same set of raises. The finders' proposals for findings 7 and 8 each raise only one suite's floor, so they cure the cited instance alone. The staged break deletes each block in turn and must print `executed $n assertions, below the pinned floor`.

**Left-shift gate:** a leg that diffs each suite's counted-assertion call sites against its floor comment's RAISED ledger. It refuses any pass commit that adds counted calls to a suite without a RAISED entry naming that pass's unit. A spec §7 floor field of `none` on an arm that adds counted calls is then refused too.

### M3 — MEDIUM — the AC4 overlap check compares nanoseconds with seconds (finding 3)

**Where:** `tools/run-gates/run-gates.test.sh@4d016b7c:4440` (the awk at 4440-4446). The nanosecond field is written by runleg at `tools/run-gates/run-gates.sh@e5769c39:4569`.

**What is wrong:** `_hxe1` is field 6 of `0.leg`, which runleg writes as `${EPOCHREALTIME/[.,]/}000`, an integer in nanoseconds. The other five values are `$EPOCHREALTIME` readings in seconds from fx/iv.sh's `.start` and `.end` files. For the interval of x's first attempt, `v[1] < v[4]` is therefore always true, and the test reduces to 'x started before o's retry ended'.

**Consequence:** If o's retry runs after the drain, which the arm's comment allows, the arm reads `overlaps` and goes red falsely. It passes today only because the sleeper `s` forces o's retry to run before x. Once H1's corrected fixture lands, the arm is red on every run. The effect is a false red, not a false green, so MEDIUM.

**Fix (judged SOUND by the skeptic):** Read x's first-attempt end in the same unit as the other values, for example `awk '{ printf "%.6f", $6 / 1e9 }'`. Alternatively, read every bound from the nanosecond fields 5 and 6 of the `.leg` and `.retry.leg` rows. Assert that the six values share a magnitude before comparing them.

**Left-shift gate:** a bug-class checklist entry for timestamps of mixed units compared in one predicate. Any comparison that mixes run-gates' `.leg` fields with raw `$EPOCHREALTIME` readings must convert explicitly or assert a shared magnitude.

### L1 — LOW — the shard-8 budget row was not re-priced for the added blocks (finding 5)

**Where:** `tools/run-gates/selftest-budgets.txt@7f63315b:163` (`unattended driver selftest shard 8/8 6877`).

**What is wrong:** Unit 4's region-eight block (`tools/unattended/unattended.test.sh@cb32f9f2:25503`-25592) adds seven build_ll_fixture repo builds and nine real `--close` runs, several of which run the bar. Together with h9b, it adds 49 assertions to shard 8. The diff leaves the budget row untouched, although every earlier block added to region eight re-priced it.

**Consequence:** The row's margin shrinks without anyone seeing it. On a loaded node, shard 8 can breach its budget and be read as a regression or cut as a timeout. The effect stays inside the budget gate, so LOW.

**Fix:** The skeptic judged the fix INSTANCE-ONLY. This is the skeptic's class-level fix. Re-price the budget row of every suite whose arms this diff grew, not only shard 8. That includes `tools/run-gates/run-gates.test.sh`, which gains a hundred and forty-five lines while its row is also untouched, and any other unattended.test.sh shard that carries unit 1's arms. Use the row's RAISED form (a direct proxy of the added driver calls times 1.5), or re-measure from the main loop's first reading. The finder's proposal re-prices only the shard-8 row, so it cures the cited instance alone.

**Left-shift gate:** extend `every held leg is budgeted, every budget row resolves` to refuse a range that adds driver calls or fixture builds to a suite whose budget row the same range leaves unchanged.

### L2 — LOW — the one-pass branch for a gates-green override has no arm (finding 6)

**Where:** `tools/unattended/unattended.sh@9d466e07:15551` (`if ! is_overridden gates-green` around the early check_dod_items pass).

**What is wrong:** Spec 4's S4 says 'A close that overrides gates-green runs one pass'. Spec AC4 and AC6 override demo-item, never gates-green. Each existing `--override gates-green` arm either refuses before the guard or runs with every other item met, and none asserts anything that differs between one pass and two.

**Consequence:** If the guard were removed, a gates-green-overridden close with an unmet item would print 'refused before the merge bar … gates-green was not judged', and a close with every item met would judge each item twice. The suite stays green either way. Behaviour is correct today, so LOW.

**Fix (judged SOUND by the skeptic):** Add one arm on the tLn fixture: `--close --override gates-green --reason r` with demo-item unattested. It asserts that `unattended: --close refused before the merge bar` is absent and that the check-13 line names demo-item exactly once. Watch the guard's removal turn it red.

**Left-shift gate:** the spec template's acceptance section should require every S-line that names a branch ('a close that … runs one pass') to cite an AC whose fixture enters that branch. The spec-audit pass should refuse an S-line whose cited ACs never set its condition.

### L3 — LOW — spec 2's S3 names a subjects file that was never built (finding 9)

**Where:** `memory/builds/dLeanLanding/spec/2026-12-20-spec-TOOL-dLeanLanding-2.md@e18c2208:36` (lines 36-37).

**What is wrong:** S3 says the subjects 'travel in a file, one per line'. The same spec's section 'How the subjects travel' (117-130) and the built code send them on stdin. `tools/run-gates/run-gates.sh@e5769c39:6124` runs `printf '%s\n' "${subjs[@]}" | (... "$PYBIN" -B -c ...)`, and only the answers come back in a file, `$WORK/warn.units`. The rev-2 fold did not correct the line.

**Consequence:** Someone checking S3 against the code will look for a subjects file that does not exist. Behaviour is unaffected.

**Fix (judged SOUND by the skeptic):** Reword S3 to say that the subjects travel on the process's stdin, one per line, and that one answer line per subject comes back in `$WORK/warn.units`. Record the change as an editorial revision in §9.

**Left-shift gate:** a bug-class checklist entry: at each fold, the spec writer checks every S-line's named mechanism against the spec's own design section and the built code, and a contradiction refuses the fold.

review-shape kind=diff-review round=1 intensity=full at=synth raw=9 confirmed=9 refuted=0 merged=0 unverified=0 blocker=0 high=1 medium=5 low=3 agents=11 out-tokens=149143 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=1 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | correctness | tools/unattended/unattended.sh@9d466e07:14238 | medium | medium | confirmed | This diff adds load_ask_listing (tools/unattended/unattended.sh@9d466e07:14221-14246) with four refusal branches. The spec's failure table (spec-1 lines 98-108) names all four. The only arm is the h9b loop at tools/unattended/unattended.test.sh@cb32f9f2:17472, `for h9b_m in fail bad`. In the fake generator (17408-17429), `fail` exits 3 before printing anything, so it hits the empty-stdout branch at 14225. `bad` exits 0 and adds a ten-field row, so it hits the BAD branch. No mode prints rows and then exits non-zero, and no mode prints a missing, doubled or wrong `examined` count, because the fake always prints `examined\t<c>` with the true count. A grep of unattended.test.sh finds no other caller or assertion for either text ("examined line does not count", or "ask generator exited"). So deleting the rc!=0 branch at 14226, or the exn/exv check at 14238, leaves every arm green. The gap is contained: the shipped code is correct today, and the defect is a guard nothing proves. Medium. | sound | refusal-branch-with-no-arm | class:refusal-branch-with-no-arm |
| 2 | verification | tools/run-gates/run-gates.test.sh@4d016b7c:4435 | high | high | confirmed | I traced the fixture at tools/run-gates/run-gates.test.sh@4d016b7c:4433-4436 through the dispatch loop (tools/run-gates/run-gates.sh@e5769c39:5929-5948) and run_tail_retry (5317-5335). The disp order is o, s, x, with EXCL_FROM=2. At t=0, o and s are dispatched, and x is held because nlive!=0. At about one second, o times out. The dispatch pass starts nothing because s is live. run_tail_retry finds o.defer, and its hold loop `for ((x=EXCL_FROM; x<di; x++))` is empty because di=2. With nlive=1, o's retry is released beside s. x starts only after s ends at about three seconds, alone. When x defers, o is already in TAIL_RELEASED. If the `[ "${exclusives[$j]:-}" = 1 ] && continue` line is removed, x's retry is released in the tail with nlive=0. It runs alone after every first attempt, so `_hxrs >= _hxlast` still holds. The `beside 0 neighbours` line reads x's first deferral, which ran alone either way. If the hold loop is removed, nothing changes, because o's .defer was released before x was ever dispatched. Neither staged break turns any of the three AC4 assertions red. Yet spec-3 AC4's 'Red when' (line 270) claims exactly those two cases, and the arm comment and the floor count it as covered. That is a check that will mislead the next change to run_tail_retry. The shipped behaviour is not wrong today, so High rather than Blocker. | unsound | - | class:fixture-passes-by-finding-nothing |
| 3 | verification | tools/run-gates/run-gates.test.sh@4d016b7c:4440 | medium | medium | confirmed | In tools/run-gates/run-gates.test.sh around line 4440, `_hxe1` is field 6 of `${_hvrec}0.leg`. runleg in run-gates.sh (line 4569) sets that field as `e=${EPOCHREALTIME/[.,]/}000`, an integer in nanoseconds. The other five values come from fx/iv.sh's .start/.end files, which hold raw `$EPOCHREALTIME` in seconds. For i=3 the awk test `v[1] < v[4] && v[3] < v[2]` therefore always passes its first half, so it reduces to 'x's first start is before o's retry end'. The arm's own comment allows o's retry to run 'after the drain'. On that path the arm reports 'overlaps' and goes red even though nothing overlapped. The effect is limited to a false red in a test arm, not a false green, so medium. | sound | - | new:timestamp-units-mixed-in-one-comparison |
| 4 | verification | tools/unattended/unattended.test.sh@cb32f9f2:17386 | medium | medium | confirmed | The diff's floor changes are only these: run-gates FLOOR_ASSERTIONS 600->619, whose comment credits TOOL-dLeanLanding-3 (arm 1a's one plus section 9x's eighteen); unattended FLOOR_ASSERTIONS 4395->4425 and FLOOR_SHARD_8 1481->1511, both credited to TOOL-dLeanLanding-4's 30. No raise credits TOOL-dLeanLanding-1 or -2. Both blocks the finding names do add counted assertions: the h9b block (unattended.test.sh 17454-17480) has 16 same/hit lines, one of them in a two-pass loop, close to the 19 the finding cites; block 9e4 in run-gates.test.sh has seven check_hv_value calls. Deleting either block, or exiting early before it, leaves both floors green. The floor is a coverage tripwire, so the damage is limited and the grade is medium. | sound | - | class:floor-left-below-the-arms-it-guards |
| 5 | verification | tools/run-gates/selftest-budgets.txt:163 | low | low | confirmed | `git diff --stat 5de5f342...abc1d255` does not list tools/run-gates/selftest-budgets.txt, so the diff leaves it unchanged. Its line 163 still reads `unattended driver selftest shard 8/8 6877`, and its latest entry is RAISED by KICK-dKeptSession-79. The same diff raises FLOOR_SHARD_8 from 1481 to 1511 in unattended.test.sh and adds the region-eight `--close` block (LL_REFUSED and the arms after it, about lines 25532-25592). Every earlier block added to this region re-priced the row, and this one does not, so the margin shrinks with nobody seeing it. Nothing in the dLeanLanding records mentions the budget row. The effect stays inside the budget gate: at worst a timeout or a false regression on a loaded node. That makes it low. | instance | budget-row-not-remeasured-after-added-arms | class:budget-row-not-remeasured-after-added-arms |
| 6 | verification | tools/unattended/unattended.sh@9d466e07:15551 | low | low | confirmed | tools/unattended/unattended.sh@9d466e07:15551 wraps the early check_dod_items pass in `if ! is_overridden gates-green`. I read every `--override gates-green` arm in unattended.test.sh. Lines 1835 and 1884 refuse for a missing reason. Line 1878 refuses on authorization-reachable. Lines 13289 and 17042-17074 refuse in check_inherited_override, which runs before the guard. Lines 1855, 1867 and 17078 run with every other item met, so with the guard removed the early pass is met and adds no refusal; they assert only `close OK` or `override recorded`, and nothing counts passes. The new region-eight arms (about lines 25532-25592) override demo-item and never gates-green. So no arm fails when the guard is removed, and spec S4's one-pass branch goes unverified. Behaviour is correct today, so the effect is a coverage gap: low. | sound | - | class:rule-stated-with-no-check-that-fails |
| 7 | intent | tools/unattended/unattended.test.sh@cb32f9f2:26268 | medium | medium | confirmed | I confirmed it in the code. The h9b arm (tools/unattended/unattended.test.sh@cb32f9f2:17453-17478) sits inside `if in_shard 8` (opened at 15819) with no surrounding conditional. Its counted calls are: AC1 3 hit + 2 same, AC2 3 hit + 2 same, AC3 2 hit + 1 same, and the AC4 loop run twice at 2 same + 1 hit each. That is 19, and hit()/same() at lines 348/350 each do n=$((n+1)). `git log -G'FLOOR_(ASSERTIONS\|SHARD)' 5de5f342..abc1d255` on this file names only e17ac3584a (unit 4), and the unit 1 commit 4f51636a48 never touched a floor. The RAISED comments at 26264-26268 and 26589-26590 count only unit 4's 30 (4395->4425 and 1481->1511). So deleting h9b leaves n at or above both floors and the suite stays green. I graded it medium because the effect is contained: a guard that would not catch the arm being lost, with no wrong product result. | instance | floor-left-below-the-arms-it-guards | class:floor-left-below-the-arms-it-guards |
| 8 | intent | tools/run-gates/run-gates.test.sh@4d016b7c:399 | medium | medium | confirmed | I confirmed it in the code. The seven `check_hv_value "dLL2 AC3/AC4 ..."` calls at tools/run-gates/run-gates.test.sh@4d016b7c:4128-4134 are at top level. The awk scan finds no open if/for before them, and the `if [ "$HAVE_TIMEOUT" = 1 ]` block opens only after them, at 4136. check_hv_value (3914-3917) does n=$((n+1)). The comment above FLOOR_ASSERTIONS=619 (395-399) counts only unit 3's arm 1a and section 9x for 600->619. Unit 2's commits 56c1cb6249 and 256194e9d8 never changed the floor, because the -G probe names only 5302ee219c and e17ac3584a. So removing 9e4 leaves the canary green. I graded it medium: a contained guard gap. | instance | floor-left-below-the-arms-it-guards | class:floor-left-below-the-arms-it-guards |
| 9 | intent | memory/builds/dLeanLanding/spec/2026-12-20-spec-TOOL-dLeanLanding-2.md:36 | low | low | confirmed | Spec 2 lines 36-37 do say S3's subjects 'travel in a file, one per line'. The same spec's section 'How the subjects travel' (lines 117-130) says 'Stdin carries the subjects'. Only the answers go to $WORK/warn.units. The built code at tools/run-gates/run-gates.sh@e5769c39:6124 matches the design section, not S3: it runs `printf '%s\n' "${subjs[@]}" \| (cd "$ROOT" ... "$PYBIN" -B -c ...)`. The spec file is new in this diff (`git show` at base failed), so the diff introduced the wording. Grading it low: it is a stale line in a spec, and behaviour is unaffected. | sound | - | class:two-answers-to-one-question |
