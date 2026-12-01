**Serves:** diff-review TOOL-dBoundRoles-96 TOOL-dBoundRoles-95 TOOL-dTotalRecall-5 TOOL-dTotalRecall-9 TOOL-aIndexedAnchor-1 TOOL-aAnsweredPark-1 TOOL-aAnsweredPark-5
**Caused-by:** TOOL-dBoundRoles-96

# dBoundRoles — Tier-2 diff review of the run branch's second reconcile with origin/main f0320427d, round 1

*2026-11-29. Synthesized by gov-synthesizer from the gov-reviewer finders and the gov-skeptic batches.*
*Subject: the hand resolutions of merge 2ab260a0e (parents fe077e207 and f0320427d) and the edits made after them.*

Range: 3bbde7706c3645bcbf131be455e9ca47f452ff2b...0ddc1af68c8af4d0b7f8baa40b6c059177822a49 (BASE is git's automatic merge with its conflict markers committed; HEAD is the resolved tree). Round: 1.

## Verdict: CLEAN WITH FIXES

The review found 3 items, all medium, covering 6 confirmed findings; there are no blockers and no highs.
Item 1 turns a merge-bar leg red on the resolved tree, so the tree cannot land until it is fixed.
All six fixes were judged sound by a skeptic.
Gates are the main loop's work (M6); this report runs none.

## Review shape

Intensity full, raw 8, confirmed 6, refuted 2, merged 0, unverified 0 (0 uncertain), precision 0.75.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| correctness | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 2 | 0 | 2 | 0 | 0 | 0 | 0.00 |
| intent | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 3 items, 0 blocker, 0 high, 3 medium, 0 low.
Adjudicated tally by raw confirmed finding: 6 findings, 0 blocker, 0 high, 6 medium, 0 low.

## Run integrity

Lenses: 5/5 returned, 0 died.
Skeptic batches: 4/4 returned, 0 died.
Demotions and discards: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
Fixes on confirmed findings: 6 judged sound, 0 unsound, 0 instance-only, 0 none proposed, 0 not judged.
Severity on confirmed findings: 0 ungraded by the skeptic, 2 re-graded by the skeptic (ids 1 and 6, high to medium).
Unverified findings: 0 answered uncertain, 0 with no usable verdict.
Lens notes: none were supplied, so every lens ran on the kit's generic brief.
Roles: the finders were gov-reviewer, the skeptic batches gov-skeptic, and the synthesis gov-synthesizer.
Intent: 2 spec documents were supplied as `specs`, beside the range's commit messages.
Checklist: 90 items acquired by the harness from `--for-diff 3bbde7706..0ddc1af68`, 18 per lens across 5 lenses.
By design: the caller's byDesign plus 1 invariant from the checklist's by-design block.
Shown to synthesis: 2 refuted findings and 0 same-address pairs.
Dispositions: unclassed is refuse; 90 class slugs and 231 leg names were handed.
Every count above is zero where it must be, so this run is complete.

## Items

### 1. MEDIUM — the 'loop position fixtures' budget row was resolved to the branch side whole (ids 1, 3, 6)

**Where:** tools/run-gates/selftest-budgets.txt:99

**What is wrong:** the conflict on this row was resolved by keeping the branch side and deleting main's side.
The kept text carries `plants=46` and the scaling `432 x 46/45 = 441.6`, both dating from the first reconcile with 3d6c1702a.
Main (f0320427d) has since added TOOL-aAnsweredPark-1's two plants, `parked-decisions` and `parked-kinds`.
The merged tools/loop/position.py therefore holds 48 PLANTS, by both an import probe and an ast count at 0ddc1af68.
The resolution also dropped main's TOOL-aAnsweredPark-1 and -5 price readings from the row (r 219.6s, then 245.6s, x1.5 = 369s) (DERIVED).

**Consequence:** `check_plant_tokens` in tools/run-gates/run-selftests.sh (lines 764-816) imports position.py and compares `len(PLANTS)` with the row's `plants=` token.
On the resolved tree it reports "row 'loop position fixtures' carries plants=46 ... PLANTS holds 48".
That turns the leg `every held leg is budgeted, every budget row resolves` (run-selftests.sh --check) red.
The red is new to this resolution, because each parent's row matches its own module.
It is not one of the inherited position-suite reds, and it is not on the by-design list.
The 446s price is also low by the row's own rule: 432 x 48/45 = 460.8 (DERIVED).
The record no longer shows how the two newest plants were priced.
The sibling 'loop guard fixtures' row was checked (plants=52 against 52), so this row is the only instance.

**Grades:** ids 1 and 6 take medium, the skeptic's binding re-grade from the finders' high.
Id 3 takes medium, its binding grade.
The defect is a loud gate red and certifies nothing false, so its effect is contained.
Id 6's finder misstated one parent count: fe077e207's row says 32, not 46. The defect stands regardless.

**Fix (judged SOUND by the skeptic, all three findings):** re-merge the row as a union, the way the scratch-guard row was resolved.
Keep the branch's history, then append main's TOOL-aAnsweredPark-1 and -5 "Then re-read" sentences (+18.0s, then +26.0s over the r 201.6s base).
Re-scale the price over the merged module, for example "432 x 48/45 = 460.8, ceiled 461", or take a fresh direct-CLI reading, and state the result against the 446 that stands now.
Set the token to `plants=48`.
Then the main loop runs `bash tools/run-gates/run-selftests.sh --check` (M6), which should name this row before the fix and pass after it.

**Left-shift gate:** the existing leg `every held leg is budgeted, every budget row resolves` already catches this, and it catches it only when it is run.
Add that leg to the reconcile checklist's direct-run set for any conflict in selftest-budgets.txt.
A plants-bearing budget row in conflict must be re-derived from the merged module, never taken from one side.

### 2. MEDIUM — re-deriving FORK_RECORD_CUTOFF to 2026-11-29 un-arms check 12 for this build's own specs and exempts nothing from main (ids 2, 7)

**Where:** .memory-tree.conf@13af3910:135

**What is wrong:** the resolution moved FORK_RECORD_CUTOFF from 2026-11-25 to 2026-11-29.
The new RE-DERIVED comment justifies the move by main's 2026-11-25 to 2026-11-28 specs (aAnsweredPark, aPrunedIndex, aTemperedLane, aIndexedAnchor), with TOOL-aIndexedAnchor-1 named as "written on main without the rule".
None of those 16 specs carries an agent mark: `grep -c '(agent'` and `grep -c 'pick:'` print 0 for each (DERIVED).
Check 12 (tools/memory-tree/check-memory-hygiene.sh@47006750:2947-2956) grades only spans that pass `check_agent_mark` (line 2363), so the old cutoff could never have redded any of them.
The only specs the move takes out of check 12 and plan_state's FORKED grading are this build's own CLOSED 2026-11-25-spec-TOOL-dBoundRoles-95.md and 2026-11-25-spec-TOOL-dBoundRoles-96.md.
Both were written under the rule, and they carry agent-resolved F-items with `options:` / `pick:` / `admitted-by:` records (6 in -95, 4 in -96).
The conf's own rationale says a re-derivation must leave "no landed or live spec of the running build" changing verdict, and the comment does not record that these two drop out.

**Consequence:** a malformed or stripped fork record in -95 or -96, or in any later revision of them, now passes check 12 and plan_state clean.
The effect is contained to two closed records of this build losing a hygiene check.

**Grades:** ids 2 and 7 take medium, their binding grades.

**Fix (judged SOUND by the skeptic, both findings):** keep `FORK_RECORD_CUTOFF="2026-11-25"` and drop the new RE-DERIVED comment.
Nothing on main needs exempting, per id 7's probe.
If a re-derivation is still wanted, the comment must state that no main spec carries an agent mark, so the move only exempts dBoundRoles-95 and -96, and the owner must rule on it.
Probe for the build: check 12 over the merged tree at 2026-11-25 is green.
A staged scratch copy of TOOL-dBoundRoles-96 with one `pick:` changed to `(b)` must red at 2026-11-25 and pass at 2026-11-29.

**Left-shift gate:** the conf's stated invariant has no check that fails.
Add a memory-hygiene self-test arm that recomputes check 12's graded population at the old and new cutoffs whenever FORK_RECORD_CUTOFF moves.
It reds if any spec of the running build leaves the population without a matching line in the conf comment.

### 3. MEDIUM — the frame placement of main's --read `reads:` block is checked by nothing (id 8)

**Where:** tools/roles/handoff.py@8d36b955:1358

**What is wrong:** the resolution merged main's `--read` option into the branch's frame-block rendering.
It appends the `reads:` block as a `("material", ...)` frame block (tools/roles/handoff.py@8d36b955:1358-1360), so `lib.derive_frame` sorts it ahead of the upstream, contract and return blocks.
It then passes through `derive_block_extents`, the fence checks and `check_anchors`.
That slot choice and its sort order are this diff's own mechanism (item 3 of the resolution).
`git grep` for `--read`, `memory_reads` and `check_memory_reads` under tools/ at 0ddc1af68, excluding handoff.py, finds only tools/memory-tree/README.md:416.
No render_agents.py arm, adopt-roles.test.sh case or govkit selftest case reaches `check_memory_reads` or the `read_lines` branch.
dTotalRecall-9's acceptance ledger marks its arm OWED.

**Consequence:** the green render_agents and adopt-roles runs cited for this resolution do not exercise it.
If the block were dropped, given another slot or appended after the return, every suite would stay green.
No wrong output has been shown, so the effect is contained: an unverified mechanism.

**Grade:** medium, its binding grade.

**Twin flagged:** refuted id 4 (tools/roles/handoff.py@8d36b955:1360) describes the same untested composition.
Its skeptic found the code correct as written: 'material' is in `roles_lib.FRAME_SLOTS`, and the fence entry is None.
That skeptic also judged the gap inherited from main.
The flag changes no verdict, grade or count, and id 4 stays refuted.

**Fix (judged SOUND by the skeptic):** add one render_agents.py arm (arm 27).
It renders over a fixture memory record with `--read <key>`, with gov_record.py's budget stubbed the way arm 26 stubs the tree lib.
It asserts that the task section holds `reads:\n- <key> <n> B` between the material blocks and the upstream/return blocks, at the index `lib.derive_frame` gives the material slot.
Stage the break by changing `'material'` to `'return'` at tools/roles/handoff.py@8d36b955:1360, and watch the arm red before landing.

**Left-shift gate:** `harness arms (fail branches armed or pinned)` should require an arm for every option a renderer's `main()` forwards into the frame.
In a reconcile, a merged option that lands in a new slot carries its arm in the same resolution.

## Refuted findings

Ids 4 and 5 were refuted and are not counted or graded here.
Id 4 is flagged above as a twin of id 8.
Id 5 (a process complaint about the hand-named suite set) names no defect in the diff, and it is not a twin of item 1.
Item 1's red is a distinct defect, which id 5's own skeptic routed to id 6.

review-shape kind=diff-review round=1 intensity=full at=synth raw=8 confirmed=6 refuted=2 merged=0 unverified=0 blocker=0 high=0 medium=6 low=0 agents=10 out-tokens=112081 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | correctness | tools/run-gates/selftest-budgets.txt:99:99 | high | medium | confirmed | I checked this against HEAD 0ddc1af68. In tools/run-gates/selftest-budgets.txt, line 99 ('loop position fixtures', 446) is the branch side taken whole. It ends with '432 x 46/45 = 441.6 ... plants=46', and it has neither of main's TOOL-aAnsweredPark-1 / -5 readings (main's side reads 219.6s and 245.6s, x1.5 = 369s). I imported tools/loop/position.py at HEAD the same way check_plant_tokens (run-selftests.sh) does, with stdout redirected, and got len(PLANTS) = 48, including 'parked-decisions' and 'parked-kinds'. check_plant_tokens reports a finding when the plants= token differs from len(PLANTS), so the row fails the plant-token step on the merged tree. That failure comes from this resolution: each parent's token matched its own module. It is not on the by-design list, which covers only the mail plants timing out. Medium, not high: the check fails red rather than certifying anything wrong, and the budget under-prices by only a little (446 against about 461 for 48 plants). As a sibling check, the 'loop guard fixtures' row carries plants=52, and guard.py's PLANTS also imports at 52, so this row is the only instance. | sound | pin-copied-from-another-corpus | gate:every held leg is budgeted, every budget row resolves |
| 2 | correctness | .memory-tree.conf@13af3910:135:135 | medium | medium | confirmed | In .memory-tree.conf at HEAD, FORK_RECORD_CUTOFF moved from 2026-11-25 to 2026-11-29. tools/memory-tree/check-memory-hygiene.sh@47006750:2318-2958 grades fork records only for specs whose filename date is on or after that cutoff. memory/builds/dBoundRoles/spec/2026-11-25-spec-TOOL-dBoundRoles-95.md carries 6 admitted-by: lines and -96 carries 4. Both are dated 2026-11-25, so the old cutoff graded them and the new one leaves them out, and their fork records are no longer checked. The conf's own rationale says no landed or live spec of the running build may change verdict, and the new RE-DERIVED comment does not mention that these two specs drop out. The move came from main's 2026-11-25 to 2026-11-28 specs (aAnsweredPark, aPrunedIndex, aTemperedLane, aIndexedAnchor), which share or postdate that filename date. The effect is contained to two of the build's own records losing a hygiene check, so medium. | sound | pin-copied-from-another-corpus | class:rule-stated-with-no-check-that-fails |
| 3 | seams | tools/run-gates/selftest-budgets.txt:99 | medium | medium | confirmed | In BASE 3bbde7706, the selftest-budgets.txt row sits inside a conflict. The HEAD side has plants=46 with no aAnsweredPark text. The f0320427d side has plants=47 and carries the TOOL-aAnsweredPark-1 and -5 readings. The diff's hunk deletes the <<<<<<< markers and the whole f0320427d side, so the resolved row at 0ddc1af68 says plants=46 and contains no aAnsweredPark (grep -c printed 0). I counted the keys of tools/loop/position.py's top-level PLANTS dict with ast: 48 at both 3bbde7706 and 0ddc1af68, including parked-decisions and parked-kinds. gate-legs.json's 'loop position fixtures' leg runs {prefix}/loop/position.py --selftest. That argv matches check_plant_tokens' mod_rx (tools/run-gates/run-selftests.sh@3519ef48:764-816), which imports the module, takes len(PLANTS)=48, compares it with the note's single plants=46 and appends a finding, so the budget declaration goes red. This hand resolution introduced the mismatch. The row's price note also lost main's two readings. | sound | budget-row-not-remeasured-after-added-arms | gate:every held leg is budgeted, every budget row resolves |
| 4 | verification | tools/roles/handoff.py@8d36b955:1360 | medium | - | refuted | No defect is present, and the coverage gap is inherited. I read the resolved code. tools/roles/handoff.py@8d36b955:1139 computes read_lines from memory_reads. Line 1360 appends ('material', 'reads:...', None), and 'material' is a member of roles_lib.FRAME_SLOTS (tools/roles/roles_lib.py@8ef23ba9:178), so derive_frame accepts it and stable-sorts it into the material slot. Its fence entry is None, so it adds nothing to the fences index map. main() passes memory_reads=a.read (tools/roles/handoff.py@8d36b955:2582), and ReadRefused exits 2. So the slot, the kwarg and the extents are all correct as written. The missing test was not introduced here. At f0320427d, main's own --read path (tools/roles/handoff.py@8d36b955:576-722 there) has no suite either: git grep for --read outside handoff.py found nothing. The finder graded this medium, it names no wrong behaviour, and an untested but correct composition that carries over main's existing gap is not a defect this diff introduced. | sound | - | - |
| 5 | verification | tools/memory-tree/check-memory-hygiene.test.sh@723973f4:5967 | medium | - | refuted | This is a complaint about the process, and it names no defect in the diff. The merge commit 2ab260a0e says 'Pass: none', so it makes no green claim. The commit under review is a review head, not a landing. tools/push-main.sh lands through the run-gates kit's verdict and post-merge bar (lines 376-388, 487), so the full bar still stands between this tree and main. The floors at tools/memory-tree/check-memory-hygiene.test.sh@723973f4:5858-5885 carry 'Counted by reading; OWED: observed at the close', which is the suites' established convention, and the finder itself checked the arithmetic (903, 4288, 464). The finder shows no resolution-caused red among the 257 policy-fixture reds and no failing kit-version or code-record leg. It only says these were not run. It is graded medium and I could not establish a concrete defect from it, so it is refuted. The real red in the selftest declarations check is a separate defect, judged under id=6. | unsound | hand-named-gate-list-green-while-the-bar-reds | - |
| 6 | intent | tools/run-gates/selftest-budgets.txt:99 | high | medium | confirmed | Confirmed by re-running the evidence. In the diff, the conflicted budget rows were resolved by keeping the HEAD side and dropping main's f0320427d rows. In HEAD's selftest-budgets.txt, the 'loop position fixtures' row carries the single token plants=46. Parsing HEAD's tools/loop/position.py with ast gives 48 PLANTS keys (main f0320427d has 47 and branch fe077e207 has 32, and each parent's row matches its own module). run-selftests.sh lines 808-812 flag any row whose plants=<n> differs from len(PLANTS), and line 1354 reports it as a red. So the resolution introduced a declaration-check red that neither parent has, and main's aAnsweredPark readings are gone from the row. It is a loud gate red, not a silent wrong result, so the effect is contained. That makes it medium. The finder's parent numbers are partly off (fe077e207's row says 32, not 46), but the defect stands. | sound | floor-left-below-the-arms-it-guards | gate:every held leg is budgeted, every budget row resolves |
| 7 | intent | .memory-tree.conf@13af3910:135 | medium | medium | confirmed | The diff moves FORK_RECORD_CUTOFF from 2026-11-25 to 2026-11-29 at .memory-tree.conf:135. Check 12 at tools/memory-tree/check-memory-hygiene.sh@47006750:2947-2956 grades only spans that pass check_agent_mark (line 2363), which looks for the regex 'RESOLVED (agent, YYYY-MM-DD'. I listed every tracked spec dated 2026-11-25 to 2026-11-28 at 0ddc1af68. All 16 outside dBoundRoles (aAnsweredPark, aIndexedAnchor, aPrunedIndex, aTemperedLane) have 0 '(agent' and 0 'pick:' lines. dBoundRoles-95 has 6 of each and dBoundRoles-96 has 4, and both are CLOSED. So the old cutoff would have redded no spec from main, and the only specs the move takes out of the fork-record check are this build's own 95 and 96, which were written under the rule. The comment's reason for the move (TOOL-aIndexedAnchor-1 'written on main without the rule') names a spec the old cutoff could never red. The cost is limited to two closed specs losing check 12 coverage, so medium. | sound | rule-stated-with-no-check-that-fails | class:rule-stated-with-no-check-that-fails |
| 8 | intent | tools/roles/handoff.py@8d36b955:1358 | medium | medium | confirmed | tools/roles/handoff.py@8d36b955:1358-1360 appends the reads: block as a 'material' slot block before the lib.derive_frame sort. This placement is new: the resolution created it when it merged main's --read into the branch's frame rendering. I ran git grep at 0ddc1af68 for --read, memory_reads and check_memory_reads in tools/, leaving out handoff.py. The only hit is tools/memory-tree/README.md:416, so no render_agents.py arm, adopt-roles case or selftest renders with --read. Main at f0320427d has the same gap, but that only means the code path was already untested. The slot choice and its sort order are this diff's own mechanism, and nothing checks them. If the block were dropped or given a different slot, every suite would stay green. No wrong output has been shown, so the effect is contained: an unverified mechanism, against the charter's [verify] rule. | sound | - | new:merged-option-lands-in-a-slot-no-arm-renders |
