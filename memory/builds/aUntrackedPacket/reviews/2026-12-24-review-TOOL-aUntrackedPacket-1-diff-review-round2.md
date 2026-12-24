**Serves:** diff-review TOOL-aUntrackedPacket-1
**Caused-by:** TOOL-aUntrackedPacket-1

# Diff review, round 2: TOOL-aUntrackedPacket-1, the commit that repaired round 1's seven items

Tier-2 · 2026-12-24 · on `branch/focused-bell-ce5720` · adversarial fan through `tier2-review.js`: 5 finder lenses (`gov-reviewer`), 4 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). The range is one commit, `3b77bbfd9b`. It repairs what [round 1](2026-12-23-review-TOOL-aUntrackedPacket-1-diff-review-round1.md) confirmed, and it is already in local main, waiting for a push.

Line refs are pinned to blobs at the reviewed sha `3b77bbfd`. `packet.py`, `open.py`, `schedule.py`, `carries.py`, `deviations.py`, `asbuilt.py` and `bare-ids.py` are the seven dClosedLoop instruments under `memory/builds/dClosedLoop/build/`. A **re-pin** (`packet.py --repin <instrument>`) runs the graded commands on the old and the new version of an instrument. If it reads `same`, an agent may move the pin with no reason given and no owner turn.

**Reviewed range:** `7ce3543243661df3b2784646eff32dbf5512d3a7...3b77bbfd9bb545116e2bd3fdcfb3d30905c4b23b`. **ROUND 2.**

## Verdict: CLEAN WITH FIXES

**Two items should stop the push until they are fixed: R2-H1 and R2-H2.** In both, a re-pin inside a live run can read `same` although an output the moved instrument reaches was never compared. There is no blocker, because each path is narrow.

- **R2-H1 (HIGH, stops the push):** the graded commands leave out `schedule.py` when `deviations.py`, `carries.py` or `bare-ids.py` moves.
- **R2-H2 (HIGH, stops the push):** two graded checks print only the first line that differs from a stale file, so a different render can print the same bytes.
- **R2-H3 (HIGH, fix in the same commit as R2-H1):** the new test arm certifies the incomplete table of R2-H1. It moves no pin, so it would not stop the push alone. But it goes red on R2-H1's fix until its literal table is corrected.
- **R2-M1 (MEDIUM, does not stop the push):** no arm guards the exits and openings each command declares.
- **R2-M2 (MEDIUM, does not stop the push):** a re-pin of `bare-ids.py` always times out, so it can never read `same`. It fails closed.

### Is each round 1 item closed?

| Round 1 item | State | Why |
|---|---|---|
| H1, two equal refusals read as `same` | closed in code | Each command now declares its exits and its opening, and the shipped values are correct. Their guard is thin: R2-M1. |
| H2, the loaders of the moved instrument are left out | **not closed** | One loader is still missing (R2-H1), and the as-built and opening checks it relies on hide a changed render (R2-H2). |
| M1 to M4 and L1 | closed | The intent lens read each as closed in code, and no confirmed finding contradicts it. M3's literal table repeats R2-H1's omission (R2-H3). |

The intent lens also called H2 closed and saw no new way to a false `same` (in id 11). That part of its text does not stand: ids 1, 2, 4 and 8 were each confirmed against it.

**Did the repair open a new way to a false `same`?** No confirmed finding shows one that the old code refused. The old code also lacked the `schedule.py` row, and also accepted an equal exit 1 from `asbuilt.py --check`. What is new is that the repair declares both complete.

## Review shape

Intensity **full** · raw **11** · confirmed **9** · refuted **0** · merged **2** · unverified **0** (0 uncertain) · precision **1.00**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 2 | 0 | 0 | 2 | 0 | 0 | 1.00 |
| verification | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |

The 9 confirmed findings form **5 items**. R2-H1 and R2-H3 hold three findings each, and the other three hold one each.

Adjudicated, by item: **0 BLOCKER · 3 HIGH · 2 MEDIUM · 0 LOW** (5 items).
Adjudicated, by raw confirmed finding: **0 BLOCKER · 5 HIGH (ids 1, 2, 4, 8, 9) · 4 MEDIUM (ids 3, 5, 10, 11) · 0 LOW** (9 findings).

Every finding keeps its binding grade.

### Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 4/4 returned, 0 DIED.
- Verdict hygiene: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 2 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 7 judged sound, 1 judged UNSOUND (id 11), 1 judged INSTANCE-ONLY (id 9, curing the cited instance and leaving its class standing), 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 1 RE-GRADED by the skeptic (id 1, blocker to high).
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: 2 spec documents supplied as `specs`, beside the range's commit messages.
- Checklist: 29 items, acquired by the harness from `--for-diff` over the range, each assigned to exactly one of 5 lenses: security 6, correctness 6, seams 6, verification 6, intent 5.
- By design: the caller's byDesign.
- Shown to synthesis: 0 refuted findings and 0 same-address pairs, so there is no twin to flag. Ids 6 and 7 are the merged findings, duplicates of id 4 (R2-H1) and id 9 (R2-H3).
- Dispositions: unclassed is `refuse`. 29 class slugs were handed, and 258 leg names were read from `tools/gate-legs.json`.

No lens or batch died, and no verdict was demoted or discarded.

The findings rest on in-memory probes and on reading the source. Nobody ran a real `--repin` for this review.

## HIGH

### R2-H1. The graded commands still leave out `schedule.py` (ids 2, 4, 8) — stops the push

- **Where:** `memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@f64a8760:610`, the `loaders` table in `derive_graded_commands`, and its comment on line 611, `open.py alone loads any other`.
- **What is wrong:** the comment is false, because `schedule.py` loads `deviations.py` too, through a helper that is not an instrument:
  1. `schedule.py` loads dTrackedAtlas's `build-state.py` as `STATE` (`memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-schedule.py@6184e571:67`).
  2. Its table calls `STATE.derive`, which calls `load_kits()` and so loads `deviations.py` (`memory/builds/dTrackedAtlas/build/2026-11-19-build-TOOL-dTrackedAtlas-1-build-state.py@eea3f911:115`, called at `:312`). `deviations.py` in turn loads `carries.py` and `bare-ids.py`.
  3. `derive` then calls `deviations.derive_run_kind` for the chain's run records (`:359`), which calls `read_asks` and `read_roster_units` of `bare-ids.py`. Those are the functions round 1's H2 was raised about.

  So the `schedule.py` table is an output of all three instruments, and none of their rows runs it. Round 1's own fix table had the same omission.
- **Seen:** with `dTotalRecall` and `dWellOiledMachine` live, `derive_graded_commands` listed no `schedule.py` command for any of the three. Each skeptic then changed the run kind in memory:
  - forcing it to `spec` flipped the landed state of 13 builds;
  - forcing it to `build`, or making `read_asks` return nothing, flipped nine builds to landed;
  - flipping `dFurnishedOrders` alone moved `builds landed` from 13 to 14 and the makespan from 74 to 60.
- **Consequence:** an edit that changes the run kind only of builds that are neither live nor a live build's parent changes the schedule, while every graded output stays equal. The re-pin reads `same` and moves the pin with no `--reason`. The path is narrow: it takes such an edit during a live run.
- **Which instruments are exposed today:** `deviations.py`, and `carries.py` through what `deviations.py` uses of it. For `bare-ids.py` the timeout of R2-M2 happens to hide the gap, since its own rows never finish. Repairing R2-M2 first would open it.
- **Fix (judged SOUND by the skeptics of all three ids):**
  1. Add `schedule_py` to the loaders: `carries_py: (deviations_py, asbuilt_py, schedule_py, open_py)`, `deviations_py: (asbuilt_py, schedule_py, open_py)`, `bare_ids_py: (deviations_py, asbuilt_py, schedule_py, open_py)`.
  2. Correct the comment on line 611 and the **After** line of deviation 4.
  3. Correct CP13's literal `TABLE` in the same commit, or CP13 goes red (R2-H3).

  Two skeptics looked for other missing loaders and found none.
- **Check by hand once:** in a scratch clone with a live run, commit a change to `derive_run_kind` that flips the kind of one build that is neither live nor a live build's parent. `--repin deviations.py` must say `different` and name `schedule.py`.
- **Left-shift gate:** R2-H3's arm, in the `chain-packet self-test` leg.

### R2-H2. Two graded checks hide a changed render behind the first differing line (id 1) — stops the push

- **Where:** `memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@f64a8760:606`, the row `(["--check"], (0, 1), rb"asbuilt: findings ")`, and the `open.py --check` row at line 608. The truncated findings are printed at:
  - `memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-asbuilt.py@97c8f8fb:87`
  - `memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-open.py@2ff8826e:515`
- **What is wrong:** when the committed as-built view is stale, `asbuilt.py --check` prints the first line where that file differs from the render. It quotes the committed line and never the rendered one. Any other render that first differs at the same line prints the same bytes and exits 1 again. The row takes that as a full answer. `open.py --check` reports each opening file the same way.
- **Seen:** the view is stale on today's tree, from line 5. The skeptic replaced `asbuilt.render` in memory with one cut to its first 9 lines, which drops every clause row. The exit code and stdout were byte-identical, and `check_outcomes` over the real row returned `('same', [], [])`. For `open.py` the skeptic read the code. The finder counted 88 findings there today, and the skeptic did not re-count them. (PINNED 2026-12-24)
- **Consequence:** `--repin asbuilt.py` can read `same` over a wrecked render. So can a re-pin of `carries.py`, `deviations.py` or `bare-ids.py`, because this row is their only as-built coverage. `packet.py --check` does not help: it reads the committed view and never renders it.
- **What this commit added:** for `asbuilt.py` itself the gap was there before. This commit declared exit 1 with `asbuilt: findings ` to be a full answer, and used the row to close H2 for the three loaded instruments.
- **Grade:** the finder said blocker and the skeptic bound high. The part this commit added needs an edit, during a live run, that changes only the body of the view.
- **Fix (judged SOUND by the skeptic):** compare the render, not the verdict on it.
  1. Grade `asbuilt.py` by a command that writes the whole render, such as `--write --out <file beside the tree>`, and compare that file's bytes as the packet's are compared.
  2. For `open.py`, compare the rendered opening files, or have each finding print a hash of the full render.
  3. Until both are in, read a `--check` whose stdout holds `differs from its render` as unmeasured. This fails closed, so it is the smallest change that lets the push go. While those files stay stale, it makes every live re-pin that reads `same` today ask for a reason.
- **Left-shift gate:** an arm in CP13, in the `chain-packet self-test` leg. Two versions of `asbuilt.py` whose renders differ only below the committed view's first differing line must not read `same`. See it red on the current code first, and give `open.py` the same arm.

### R2-H3. The arm that guards the loader table certifies the incomplete one (ids 3, 5, 9) — fix with R2-H1

- **Where:** `tools/chain-packet.test.sh@8deef529:817`, the walk that derives the loads between instruments in CP13, and the literal `TABLE` at lines 800 to 804. (Id 9 cites the table at 456 to 460; it is at 800 to 804 of this blob.)
- **What is wrong:** this arm is the gate round 1 asked for against H2. Both of its halves miss `schedule.py`:
  - **The walk** follows a module only when its file is one of the seven instruments, so it drops `schedule.py`'s `STATE`. It also reads module attributes only, and `load_kits()` loads `deviations.py` inside a cached function.
  - **The literal table** lists the same incomplete rows as correct.
- **Seen:** the walk's filter gives `schedule.py` no loads at all, while `schedule.STATE.load_kits()[0]` is the `deviations.py` instrument.
- **Consequence:** the suite's pass line says a re-pin `grades every instrument that loads the moved one`, and that is untrue. The suite header does say that a load made inside a function goes unchecked. It does not say that one exists today. The arm moves no pin, but it will mislead the next change to the table.
- **Grade:** id 9 is high because the arm certifies a property that does not hold. Ids 3 and 5 are medium because the wrong `same` itself comes from R2-H1. The item takes the higher grade.
- **Fix (the skeptic's class-level fix for id 9):**
  1. Derive the loads from what runs. Run each instrument's graded commands under a hook that records every instrument path executed, through helper modules, loads inside functions and child processes. `packet.py` runs `carries.py` as a child, at line 339.
  2. Require each instrument seen to have that command in its row.
  3. See the check red on the current table first. It must name `schedule.py` as missing from the `deviations.py`, `bare-ids.py` and `carries.py` rows.
  4. Then correct the three literal rows.
- **What the narrower proposals leave open:** the fixes of ids 3 and 5 were judged SOUND for this load. They call `schedule.STATE.load_kits()` before the walk, and id 5 also follows any module under `memory/builds/`. Id 9's finder offered the same as a first option, judged INSTANCE-ONLY: it cures this load, and the next lazy load in a helper would pass unseen. The walk also keeps no set of visited modules, so following every module could loop forever on a cycle.
- **Left-shift gate:** the recording check itself, in the `chain-packet self-test` leg.

## MEDIUM

### R2-M1. No arm guards the exits and openings each command declares (id 10)

- **Where:** `tools/chain-packet.test.sh@8deef529:810`. The only loop over the real rows is at lines 861 to 864.
- **What is wrong:** those declarations are the fix for round 1's H1. CP13 compares each row's command, label and slug with a literal, and never its exits or its opening. The loop tries only exit 1 with three refusal texts.
- **Seen:** the skeptic widened the `carries.py --build <slug> --exit` row to admit exit 2. Two equal runs that measured nothing then changed from `unmeasured` to `same`, and CP13's three texts still read `unmeasured`. Emptying the opening of `schedule.py`, `open.py --summary` or `carries.py --report` reds nothing either.
- **Consequence:** a later edit could bring H1 back with the suite green. The shipped values are correct, so nothing is wrong today.
- **Fix (judged SOUND by the skeptic):**
  1. Put the exits and the opening in the literal `TABLE` and compare the whole row.
  2. In the loop, also run each row over exit 2 with a stdout that matches its opening, and over an admitted exit with each refusal text. All must read `unmeasured`.
- **Left-shift gate:** those arms, in the `chain-packet self-test` leg. Stage them red by widening the `carries.py --exit` row to `(0, 1, 2)` and by emptying the opening of `schedule.py`.

### R2-M2. A re-pin of `bare-ids.py` always times out (id 11)

- **Where:** `memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@f64a8760:609`, the two `bare-ids.py` rows this commit added. The limit is at line 122. The slow loop is `memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-bare-ids.py@ea671312:99`.
- **What is wrong:** `scan_bare_ids` calls the build-index generator's `rosters()` once for each of the 20630 tracked files under `memory/`. Each call reads the whole tree through git again, twice.
- **Seen:** the finder's plain run printed nothing in 583 s. The finder timed most single-file calls at 1.4 to 3.5 s, and the skeptic at 10 to 11 s on a loaded node. Even at 1 s a file, one command needs over five hours against a limit of 1200 s. Neither ran the command to its end. (PINNED 2026-12-24)
- **Consequence:** every live re-pin of `bare-ids.py`, even for a changed comment, waits out the limit in both phases and then needs a `--reason`. The output H2 asked for is never compared, and spec S6's path without an owner does not exist for this instrument. It fails closed, so it is no false `same`. The comment on line 122, `twice the slowest measured`, is no longer true.
- **Fix (the skeptic's corrected fix; the finder's was REJECTED):** keep the skip rules in one place.
  1. In `tools/memory-tree/gen_build_index.py`, split the body of `rosters()` into a helper. It makes one `read_rows_at` call over all paths and yields `(path, slug, ids)` after the generator's own skips. `rosters()` folds that.
  2. In `scan_bare_ids`, call the helper once over all tracked paths and collect the paths that yield a chain slug. Leave the scan of each line as it is, so the output stays byte-identical.
  3. Compare the old and the new output on a small scratch tree, and move the `bare-ids.py` pin once with `--reason`.
  4. Time every row of `derive_graded_commands` on the real tree, and correct the comment on `COMPARE_SECONDS`.
- **Left-shift gate:** an arm in the `chain-packet self-test` leg that counts `read_rows_at` calls while `scan_bare_ids` runs over a scratch tree of several files. The count must be one.

## Order of repair

1. **Before the push, in one commit:** R2-H3's recording check, seen red on the current table; then R2-H1's three rows with the literal table; then R2-H2, or at least its step 3. A change to `packet.py` also moves the blob constant `tools/chain-packet.py` holds for it, at line 116 of `tools/chain-packet.py@c685c5d2`.
2. **R2-M1** fits the same edit of CP13's table, but need not hold the push.
3. **R2-M2** comes after R2-H1. Making `bare-ids.py` finish first would turn its hidden gap into a reachable false `same`.

review-shape kind=diff-review round=2 intensity=full at=synth raw=11 confirmed=9 refuted=0 merged=2 unverified=0 blocker=0 high=5 medium=4 low=0 agents=10 out-tokens=528164 trigger=opt-in shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=- count=5 state=-

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@f64a8760:606 | blocker | high | confirmed | Reproduced in memory. `asbuilt.py --check` on this tree exits 1 and prints one finding, which quotes the committed file's line 5 and never the rendered line (asbuilt.py `check`, line 87). I replaced `asbuilt.render` with one cut to its first 9 lines: exit code and stdout were byte-identical, and `check_outcomes` over the real graded row returned ('same', [], []). open.py line 515 has the same first-differing-line shape; I read that code but did not re-count its 88 findings. SCOPE: for `--repin asbuilt.py` itself the hole is PRE-EXISTING. The base already ran `asbuilt.py --check` and accepted an equal exit 1 with a non-empty stdout. What this diff introduced is the row's declaration that exit 1 with `asbuilt: findings ` is a full answer, and its use as the as-built coverage of carries.py, deviations.py and bare-ids.py, which is how H2 was closed. That coverage certifies a render it does not compare. Graded high, not blocker: the part this diff added needs an edit to one of those loaded modules that changes only the view's body during a live run. It should stop the push, because H2's as-built leg is hollow while the committed view is stale, as it is today. The fix is sound: `--write --out <file>` exists and writes the whole render, and the fix treats open.py the same way. | sound | - | new:truncated-verdict-graded-as-the-output (PINNED 2026-12-24) |
| 2 | security | memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@f64a8760:610 | high | high | confirmed | Reproduced. schedule.py `tree_state` calls `STATE.derive`, which calls `load_kits()` (build-state.py lines 107-121 and 312) and then `deviations.derive_run_kind` for each run record. At run time `load_kits()[0].__file__` is the pinned deviations.py, and its `carries` and `bareids` attributes are the pinned carries.py and bare-ids.py. `derive_graded_commands` lists no schedule.py command for any of the three. Forcing the kind to `spec` changed `tree_state` for 13 builds. dGroundRules, dSafePassage and dLinkedLibrary are among them, and none is a parent of the live dTotalRecall or dWellOiledMachine, so no graded packet shows their state. This is an incomplete closure of H2, not a re-raise: this diff wrote the `loaders` table and its false comment `open.py alone loads any other`. Round 1's own fix table had the same omission. The path is narrow, since it needs an edit to run-kind derivation during a live run, so high. H2 is not closed, and this should stop the push. The fix is sound: with schedule_py added to the three rows, the table matches every instrument load I found in the sources. | sound | - | new:graded-set-omits-the-loaders |
| 3 | security | tools/chain-packet.test.sh@8deef529:817 | medium | medium | confirmed | The arm is new in this diff (the base suite holds no CP13). Line 817 of the suite collects only module objects found in `vars(mod).values()` whose file is an instrument. schedule.py holds build-state as `STATE`, which is not in `files`, so the walk stops there; and deviations.py is loaded inside the lru_cached `load_kits()`, so it is no attribute of any module. The walk therefore gives schedule.py no loads, and the arm finds nothing missing from the carries, deviations and bare-ids rows, although id 2 shows schedule.py's output is missing from all three. The literal TABLE has the same omission, so both checks agree on the wrong table. The suite header does disclose `a load an instrument makes inside a function` as unchecked, but does not say that one exists today. Medium: it is a test gap whose effect is that id 2 goes unseen; it does not itself move a pin, so it need not stop the push alone, but belongs with id 2's fix. Fix is sound: `load_kits()` is the only hidden load between instruments I found, and the recording form covers later ones. | sound | fixture-passes-by-finding-nothing | class:fixture-passes-by-finding-nothing |
| 4 | correctness | memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@f64a8760:610 | high | high | confirmed | Read the code and re-ran the probe. memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@f64a8760:610-611 gives deviations.py (asbuilt, open), bare-ids.py and carries.py (deviations, asbuilt, open), with the comment `open.py alone loads any other`. That comment is false. memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-schedule.py@6184e571:67-71 executes build-state.py. tree_state calls STATE.derive, which calls load_kits, which loads deviations.py; that loads carries.py and bare-ids.py. memory/builds/dTrackedAtlas/build/2026-11-19-build-TOOL-dTrackedAtlas-1-build-state.py@eea3f911:359 calls deviations.derive_run_kind, which calls bareids.read_asks and read_roster_units. With dTotalRecall and dWellOiledMachine live, derive_graded_commands returned no `schedule.py` row for the three instruments. Baseline tree_state read 13 builds landed. Forcing derive_run_kind to `build`, or read_asks to return [], each flipped the same nine builds to landed, and schedule.py prints that count on its first line. None of the nine is a parent of either live build, so `packet.py --check` does not read their state. open.py uses only schedule.EXTRA and schedule.WHOLE, and asbuilt.py never calls derive_run_kind. An edit that changes only those builds' run kind would therefore read `same` and move the pin with no reason. No real --repin was run. In scope: this diff wrote the loaders map and its false comment as the H2 repair, and the map is incomplete. High because it needs such an edit during a live run. This item should stop the push. Fix: it cures every missing edge I could find. The other lazy build-state loader, atlas.load_build_state, is not reached from carries.py, because map.py calls atlas.derive and not derive_actual. The fix must land with the CP13 literal TABLE change that ids 5 and 6 name, or CP13 goes red. | sound | - | new:graded-set-omits-the-loaders |
| 5 | correctness | tools/chain-packet.test.sh@8deef529:817 | medium | medium | confirmed | Read CP13 at 3b77bbfd. The literal TABLE rows for carries.py, deviations.py and bare-ids.py hold no `schedule.py`, so the test asserts the incomplete rows and would fail on the correct ones. The walk keeps a held module only if its file is in `files`, the seven instruments. It therefore drops schedule.STATE (build-state.py), and nothing calls load_kits, so the edge from schedule.py to deviations.py is never recorded and the `outputs of loaders left out` check passes. My probe showed that edge is real: load_kits returned this tree's deviations.py holding carries and bareids, and changing either function moved schedule.py's state. The suite header does disclose that a load made inside a function is unchecked, but it does not say one exists between these instruments, and the literal TABLE is wrong regardless. Medium: the test gap itself moves no pin; the wrong result comes from id 4. It should be repaired together with id 4. Fix: calling load_kits and following non-instrument modules under memory/builds/ exposes the edge, and the corrected rows then satisfy the check. | sound | - | class:fixture-passes-by-finding-nothing |
| 6 | seams | memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@f64a8760:610 | high | - | refuted | duplicate of id=4. Same line, same loaders map, same missing schedule.py row for carries.py, deviations.py and bare-ids.py, and same consequence. The substance is true: I reproduced the missing rows and the same nine flipped builds, with 13 builds landed at baseline. It is refuted only as a duplicate, and the push-stopping defect stands under id 4. Its fix is the more complete statement, because it also updates CP13's literal TABLE and the deviation 4 table. | sound | - | - |
| 7 | seams | tools/chain-packet.test.sh@8deef529:817 | medium | - | refuted | duplicate of id=9. Same line, same defect and same consequence: CP13's module walk drops schedule.py's `STATE`, so the schedule.py to deviations.py load is unseen, and the literal TABLE repeats the omission. The claim itself holds in the code; it is refuted only as a duplicate. The proposed fix leads with observing what each graded command executes, which covers intermediate modules and function-time loads. The hook must also reach child processes: packet.py runs carries.py as a child at line 339. | sound | - | - |
| 8 | verification | memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@f64a8760:611 | high | high | confirmed | Confirmed by reading the code and by a probe. memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-schedule.py@6184e571:67-71 loads build-state.py as `STATE`. Its `derive` calls `load_kits()` and then `deviations.derive_run_kind` for each (build, base) of the RUN records, and that calls `bareids.read_asks` and `bareids.read_roster_units`. My run of `derive_graded_commands` for one live slug gave deviations.py, bare-ids.py and carries.py no schedule.py row. One schedule run called derive_run_kind 34 times across the chain. I then flipped only dFurnishedOrders from `spec` to `build` in memory: `builds landed` went from 13 to 14, the makespan from 74 to 60, and the table changed. No other graded row covers this: open.py uses only `schedule.EXTRA` and `schedule.WHOLE`, asbuilt.py never calls derive_run_kind, and packet.py reads only the live build's parents (line 324). An edit that changes the kind only of a build that is neither live nor a live build's parent would therefore read `same` and move the pin with no reason given. I did not run a real `--repin`. The base also lacked the row, but this commit wrote the loader table and the false comment `open.py alone loads any other` to close H2, so this is a defect in the fix. The path is narrow, hence high. It should stop the push, because the compare can read `same` without comparing a reachable output. On the fix: I listed the module loads and child runs of the seven instruments and build-state.py and found no other missing loader. The carries.py row is needed only because deviations.py imports it. | sound | - | new:graded-set-omits-the-loaders |
| 9 | verification | tools/chain-packet.test.sh@8deef529:817 | high | high | confirmed | Confirmed. The walk keeps a module only when its `__file__` is one of the seven instruments. Applying that filter to the real schedule module gave an empty list, while `schedule.STATE.load_kits()[0]` is the deviations.py instrument and its `.bareids` and `.carries` are two more. The literal TABLE has no schedule.py entry in the deviations.py, bare-ids.py or carries.py rows, so both halves of the check agree on the incomplete table that id 8 shows to be wrong. This commit added the arm. The header does disclose `a load an instrument makes inside a function`, but that load is made by build-state.py, not by an instrument, and nothing says a real load is missed today. The arm certifies a property that does not hold, which will mislead the next change to the table. Correct it together with id 8. On the fix: its first alternative, following every held module after a hand-written `STATE.load_kits()` call, cures this load only. The next lazy load in a helper would pass unseen, and the walk has no visited set, so a module cycle would never end. Its second alternative covers the class. | instance | - | class:fixture-passes-by-finding-nothing |
| 10 | verification | tools/chain-packet.test.sh@8deef529:810 | medium | medium | confirmed | Read CP13 at 3b77bbfd9b: the literal table compares only the argv, r[0] and r[2] of each row. r[3] (codes) and r[4] (head) are never compared with a literal, and the only loop over the real rows uses exit 1 with three refusal texts. I called check_outcomes from packet.py (bytes unchanged between the reviewed sha and HEAD). Two equal exit-2 runs of `carries.py --build tOne --exit` that print `carries: chain builds ...` read `unmeasured` on the shipped row and `same` on the row widened to (0, 1, 2). All three suite texts still read `unmeasured` on the widened row, so CP13 stays green. Emptying the head of carries --report, open.py --summary or schedule.py also leaves that loop `unmeasured`, so those three heads are untested. carries.py main() does print its report line before it returns 2. The shipped values are correct, so this is a guard gap for a later edit and not a false `same` today. It should not stop the push. The fix covers every row and both fields: the literal compare catches any widening, and the two added loops exercise codes and heads separately. | sound | - | gate:chain-packet self-test |
| 11 | intent | memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@f64a8760:609 | medium | medium | confirmed | derive_graded_commands at 3b77bbfd9b gives bare-ids.py its plain and `--opened` rows, which the base did not have, so this diff introduced the defect. scan_bare_ids calls gbi.rosters(root, [p]) once per tracked file, and rosters calls read_rows_at, which runs a whole-tree `git ls-files -s -z` and a `git diff --name-only HEAD` on every call. The tree holds 20630 files under memory/ at the reviewed sha. I timed single-file rosters calls at HEAD on this loaded node: 18.1 s for the first, then 10.0 to 11.3 s for five samples and 91 s for one. The two git reads alone took 0.75 s and 0.46 s. Even at 1 s per file that is over 5 hours against a 1200 s limit, so both rows time out, check_outcomes reads `unmeasured`, and a live re-pin of bare-ids.py always needs `--reason`. I did not run the command to its end. It fails closed, so it is no false `same` and should not stop the push. The proposed main fix is unsound because it copies the generator's skip rules into bare-ids.py, while that file's docstring says its read set is the generator's own and never a second one, so the two could drift. It also changes output: today a build's README that cites another chain build's id reports its own-slug ids too, and the per-line skip would drop them. The fallback, dropping the two rows with a recorded deviation, would work but leaves the output ungraded. | unsound | - | class:hot-path-reads-its-input-twice (PINNED 2026-12-24) |
