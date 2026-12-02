**Serves:** diff-review KICK-aKeptRoute-1 KICK-aKeptRoute-2 KICK-aKeptRoute-3
**Caused-by:** KICK-aKeptRoute-1

# aKeptRoute — Tier-2 diff review of the cumulative diff landing on main, round 1

*2026-12-02. Five finder lenses ran, then skeptic batches prompted to refute each finding, then this synthesis. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer. Intent: neither `specs` nor `context` was supplied, so the lenses had only the range's commit messages. Lens notes: none supplied, so every lens ran on the kit's generic brief. By design: none supplied.*

**Range reviewed: `7c685cecc0379a6bd18a1a3a4027ece42132c6d1...0b37e146e5c7d255ab779e4be159009e853cf87c`**

**Round: 1.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER and none is HIGH.
Ten items stand, covering fourteen confirmed findings: six MEDIUM items (eight findings) and four LOW items (six findings).
Two MEDIUM items are behaviour defects on narrow paths: a refused commit's list prints a false `tree` row with a command that moves the card off the passing tree (findings 1, 4), and a replay's re-key loses the `card-file — took over:` line (findings 7, 13).
The other four MEDIUM items are verification gaps: a leg guard that misses the hook the new plant runs (2), a row that only ever sees exit 0 (3), a comment that claims a red the fixture cannot produce (10), and five new refusal arms with no row (11).
The four LOW items are one help-page misstatement (5, 8, 14), one unpriced budget row (9), one unobserved fallback line (12) and one acceptance criterion with no observation in its plant (15).
I recommend folding the six MEDIUM items before the landing, each new row seen red first.
The LOW items can be folded or filed.
Three finder fixes were judged unsound and four instance-only; each item below carries the skeptic's corrected or class-level fix, never the rejected one.
The skeptics judged items 1 and 2 from source, with no run.

## Review shape

Intensity full, raw 15, confirmed 14, refuted 0, merged 1, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 3 | 2 | 0 | 1 | 0 | 0 | 1.00 |
| verification | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 10 items — 0 BLOCKER, 0 HIGH, 6 MEDIUM, 4 LOW.
Adjudicated tally by raw confirmed finding: 14 findings — 0 BLOCKER, 0 HIGH, 8 MEDIUM (ids 1, 2, 3, 4, 7, 10, 11, 13), 6 LOW (ids 5, 8, 9, 12, 14, 15).
Every finding keeps its binding grade; I regraded none.
Finding 6 (seams) is the one merged finding: a skeptic marked it a duplicate of finding 4, and it is counted once, under item 1.

## Run integrity

- Lenses: 5/5 returned, 0 died. Skeptic batches: 5/5 returned, 0 died.
- 0 contradictory verdicts demoted to unverified. 0 orphaned duplicate refutations demoted to unverified. 1 duplicate refutation counted as a merged confirmation. 0 spurious verdicts discarded. 0 duplicates.
- Fixes on confirmed findings: 7 judged sound, 3 judged unsound, 4 judged instance-only, 0 none proposed, 0 not judged.
- Severity on confirmed findings: 0 ungraded by the skeptic, 2 re-graded by the skeptic (findings 9 and 14, each medium to low).
- Unverified findings: 0 answered uncertain, 0 with no usable verdict.
- Checklist: 46 items, acquired by the harness from `--for-diff 7c685cecc0379a6bd18a1a3a4027ece42132c6d1..HEAD`, each assigned to exactly one of 5 lenses: security 10, correctness 9, seams 9, verification 9, intent 9.
- Refuted findings shown: 0. Same-address pairs shown: 0. No twin is flagged.
- Dispositions: unclassed refuse; 46 class slugs handed; 234 leg names read from tools/gate-legs.json.

Every integrity counter that marks a failed part of the run is zero.
The one non-zero counter is the merged duplicate, which is finding 6 folded into finding 4.
The intent lens worked from commit messages alone, so an intent defect visible only against the specs may be missed.

## Items

### 1. MEDIUM — A refused commit's list judges a different tree than the check that admitted the commit (findings 1, 4; merged duplicate 6)

**Where:** `tools/hooks/scratch-guard.js@22267786:3333` (runFreeAction's list, lines 3333-3337), against `tools/hooks/scratch-guard.js@22267786:1425` (checkOriented) and `tools/hooks/scratch-guard.js@22267786:1444` (the orientation refusal's list).

**What is wrong:** readCardPreconditions has two callers that resolve its tree differently.
checkOriented resolves the commit's real target through extractCommitTarget, so `git -C W commit` and `cd W && git commit` are judged against W.
runFreeAction resolves the list's tree from `resolveRoleRoot(data.cwd)` alone and never reads the command.
The mirror holds too: on the orientation-deny path the `item` row reads the commit target's card file, while the actions.free arm refused on the cwd tree's card file.

**Consequence:** A session whose stored card names worktree W runs `git -C W commit` from cwd P, and P's card file is owned by the session at `item — none`.
checkOriented admits, the actions.free arm refuses, and the list prints `tree — the card names tree W and this commit targets P: cd P && /session-kickoff`.
That row is false, since the commit targets W and the tree precondition is met.
Its command, followed verbatim, rewrites the card's tree cell to P, after which the same commit fails the orientation check too.
The refusal itself stands and predates the diff, so the effect is a misleading remedy on a narrow path, not a wrong admit.
A read-only probe by the correctness finder reproduced the false row through renderCardPreconditions.

**Fix (finding 1's fix was REJECTED by the skeptic; this is the skeptic's corrected fix, which agrees with finding 4's fix, judged SOUND):** Resolve the commit target once, in one helper both callers use (buildCommandView + COMMIT_SHAPED + extractCommitTarget against `data.cwd`).
In runFreeAction pass that target toplevel for the `ready`, `tree` and `route` rows, and read the `item` row at `resolveRoleRoot(data.cwd)`, the root checkFreeAction refused on.
An unwalkable or missing target leaves the tree row unjudged.
In checkOriented's list pass the arm's tree for the `item` row.
The simplest shape is an optional `itemTop` beside `toplevel` in readCardPreconditions, or one call per root with `keys`.
Fixture: an actions-free.fixture.sh case with a second worktree, the stored card naming it, the cwd tree's card file at `item — none`, and the command `git -C <other> commit -m x`; assert an item row naming the cwd tree's card file and no `tree —` row.

**Left-shift gate:** class `two-answers-to-one-question`. The fixture case above joins the `scratch-guard self-test` leg, so two callers of one precondition reader that resolve its root differently red there.

### 2. MEDIUM — A replay's re-key discards the `card-file — took over:` line (findings 7, 13)

**Where:** `skills/session-kickoff/manifest-check.sh@e18980a7:1698` (CARD_TMP reassigned), `:1722` (the door call), `:1732` (`rm -rf "$sd"`), `:3576` (the dispatcher's print_card_said).

**What is wrong:** print_rekeyed_card points the global CARD_TMP at its own scratch dir `$sd` and then calls write_session_card.
The door binds `t=$CARD_TMP` at entry and appends the render's lines to `$t/door.said`, which is `$sd/door.said`.
Line 1732 deletes `$sd`, print_replay restores CARD_TMP, and the dispatcher reads the main scratch's `door.said`, which never held the lines.
The value is computed, stored and never read.

**Consequence:** On a replay whose view key moved, where the re-key is the first door call and the tree's card file is owned by another dead session, the takeover line is lost.
The dispatcher's later render finds this session already the owner and prints nothing.
At the base the dispatcher's single write_card_file printed that line once, so the diff introduced the loss.
It contradicts KICK-aKeptRoute-1's spec (lines 190-192), which names the replay's re-key as a carried case.
The takeover, the card and the card file are all written correctly; one informational line is lost, and no plant observes it.

**Fix (finding 13's fix was REJECTED by the skeptic, finding 7's was judged SOUND; this is the skeptic's corrected fix):** Have the door write `door.said` to one path fixed at dispatch, for example a CARD_SAID variable set once where CARD_TMP is first created and read by both write_session_card and print_card_said.
The re-key's scratch dir then never holds it and the door's existing dedupe still applies.
Finding 7's first route reaches the same end: print_rekeyed_card stops reassigning CARD_TMP and uses `$sd` only for its own files.
If an append of `$sd/door.said` is taken instead, it must go through the same not-yet-held awk filter the door uses; a raw append prints a `card-file — skipped:` line twice where an adopt already said it.
Probe the build must run: a card-store plant with a stored t1 card routing no build, a card file whose `card-owner —` line names another session with an absent transcript, a moved view key, then `--card --replay`; assert `card-file — took over:` appears exactly once. It reds at this sha.

**Left-shift gate:** class `global-set-and-never-read`. The plant above joins the `manifest-check self-test` leg.

### 3. MEDIUM — The `incident` plant runs the hooks kit's hook, and its leg's guard does not name it (finding 2)

**Where:** `skills/session-kickoff/card-store.fixture.sh@f8e88adf:1193`; the guard is the `manifest-check self-test` leg in `tools/gate-legs.json@b9c4c4e3`.

**What is wrong:** The new plant resolves `tools/hooks/scratch-guard.js` and runs it through run_card_hook (line 345).
The leg that runs the plant guards only `skills/session-kickoff/` and `{prefix}/lib/`, and the diff does not touch tools/gate-legs.json.

**Consequence:** An edit to scratch-guard.js alone moves all three `incident` rows, yet a scoped bar skips the leg and its reuse key carries the earlier green forward.
The stale window is bounded by GATE_FULL in remote CI and by the pre-push hook's total run, so this costs an early signal, not a merge verdict.

**Fix (the finder's fix was judged INSTANCE-ONLY; this is the skeptic's class-level fix):** Add to the leg's guard every file the plant's hook run loads, as exact files: `{prefix}/hooks/scratch-guard.js`, `{prefix}/hooks/leak-rows.js`, and the policy kit files the `actions.free` read goes through (`{prefix}/policy/policy-mirror.js`, `policy-shim.sh`, `policy.py`, `catalogue.toml`).
Check each against BROAD_LEG_FLOOR.
Probe: edit each file alone and confirm the scoped bar selects the leg.
The finder's proposal, adding scratch-guard.js alone, cures the cited instance only.

**Left-shift gate:** class `held-suite-guard-misses-a-sibling-kit`. A check that a held suite's `resolve_kit_file` reads are all inside its leg's guard would catch the class at the bar.

### 4. MEDIUM — `every later hook call is admitted` only ever observes exit 0 (finding 3)

**Where:** `skills/session-kickoff/card-store.fixture.sh@f8e88adf:1232` (the plant spans 1179-1233).

**What is wrong:** Steps 6 to 10 each hook a Write or Edit under ROUTED_PATHS and require rc 0.
The plant holds no control in which the same hook, over the same scratch repository, refuses a routed write.
Its only refusal is step 4's commit, which the actions.free arm issues, not the write gate.
The acceptance ledger (line 35) states the plant was not run against the base engine or hook in this pass.

**Consequence:** checkRouted has several silent or witness admits that exit 0 whatever the card routes.
If the write gate is unarmed in the scratch repository, the row reads green while checking nothing.
The third row counts the units on both cards and still catches a swapped route, so the effect is contained to this row's claim.

**Fix (judged SOUND by the skeptic):** Add an in-plant control before step 3's route append.
After step 2, run `run_card_hook Write "$RT/src/b.txt"` and require exit 2 with the write gate's refusal text; exit 2 from the plant (`could not be built`) if it admits.
Probe the build must run: stage a lookup that adopts the published tail and observe row 2 red at step 6.

**Left-shift gate:** class `fixture-passes-by-finding-nothing`. The control row is the gate; the red-first probe goes in the unit's acceptance ledger.

### 5. MEDIUM — The tail-lock comment claims a red the fixture cannot produce; the door's pid record has no reader (finding 10)

**Where:** `skills/session-kickoff/card-store.fixture.sh@f8e88adf:1164` (the comment; the planted file is at 1174), against `skills/session-kickoff/manifest-check.sh@e18980a7:1868`.

**What is wrong:** The comment says `Staged against a door recording no process, the row reds`.
The fixture plants `pid.door` by hand, so check_dir_lock_stale reads the planted file.
The door's own record, `write_dir_lock_pid "$CARD_LOCK_DIR" door "$$"`, is read by no fixture or suite.

**Consequence:** Deleting line 1868 leaves every plant held.
The changed behaviour, a crashed card writer's lock broken at once, is certified by a row that cannot red for it.
Without the record the lock still breaks at its CARD_LOCK_HOLD deadline (20 s default), so the effect is contained.

**Fix (the finder's fix was REJECTED by the skeptic; this is the skeptic's corrected fix):** Correct the comment at line 1164 to say AC11 stages the seam's staleness rule over a planted pid file.
List the door's own pid record under WHAT THIS DOES NOT CHECK.
To observe it instead, first add a seam that holds the engine inside the lock; none exists, since budget-delay sleeps before the door.
Then kill that engine's own pid and assert the next append exits 0 with `card-lock-broken` in health.log.

**Left-shift gate:** class `rule-stated-with-no-check-that-fails`. The bug-class checklist entry: a comment naming a staged red is true only when the staged break was run and seen red.

### 6. MEDIUM — Five new refusal arms of the door have no row (finding 11)

**Where:** `skills/session-kickoff/manifest-check.sh@e18980a7:1727` (replay), with `:1528` (write_card), `:3197` (pointers), `:3198` (the `absent` arm) and `:3318` (lookup).

**What is wrong:** The lock refusal is exercised for the append alone (tail-lock AC10).
The lock arms of the four other writers match no fixture or suite.
print_card_unwritten's new `absent` arm is unexercised too.

**Consequence:** A replay, lookup, boundary or `--card --write` under a live lock can exit wrong, write past the lock, or print a stale card, and no plant reds.
The replay runs from the SessionStart hook, the path the incident lost its route on.
No wrong result was shown; this is missing coverage of reachable refusal paths.

**Fix (the finder's fix was judged INSTANCE-ONLY; this is the skeptic's class-level fix):** Extend tail-lock: with the live lock planted and CARD_LOCK_WAIT=1, run a replay (after moving the view key), a lookup, a boundary and `--card --write`.
Assert the stored card byte-identical to `$S/before` for each, and grep each verb's own lock line.
Besides those four lock rows, add a row for the `absent` arm: a `--card --pointers` (or boundary) run with no stored card, asserting `card — pointers not written: no card is stored at` and that no card file was created.
Every CARD_DOOR_WHY arm of every door caller then has a row that reds.
Probe the build must run: stage against a door that skips write_dir_lock_wait and see each lock row red.
The finder's proposal, the four lock rows alone, cures the cited instance only.

**Left-shift gate:** class `rule-stated-with-no-check-that-fails`. The existing `harness arms (fail branches armed or pinned)` leg is the place a door caller's unarmed refusal branch should red.

### 7. LOW — The help page states a precondition the list does not check (findings 5, 8, 14)

**Where:** `help/orientation-card.md@c986e66b:192`.

**What is wrong:** The page lists the route precondition as `a route naming a buildable unit`.
The `route` row in readCardPreconditions (`tools/hooks/scratch-guard.js@22267786:1350`) is met by any `- unit:` line.
The function's doc comment and tools/hooks/README.md both say the list does not check that a unit is buildable, and KICK-aKeptRoute-2 names that test a non-goal.

**Consequence:** A reader takes a list with no `route` row as evidence the routed unit is buildable.
The write gate can still refuse the next write for a closed or spec-less unit, the sequence this build set out to remove.
Documentation only, no effect on behaviour.
Finding 14 was graded medium by its finder and low by the skeptic; the binding low stands.

**Fix (judged SOUND by the skeptic, for all three findings):** Reword the parenthesis to `(a real READY line, the card's tree, a route naming one unit or more, an item held)`.
Add the README's sentence that whether a routed unit is buildable is asked at write time.
AC4's grep for `every card precondition` still prints 1.

**Left-shift gate:** class `two-answers-to-one-question`. The `help reference pages` leg could hold the list's precondition wording single-sourced from the README.

### 8. LOW — The `scratch-guard self-test` budget row was not re-priced for the new plants (finding 9)

**Where:** `tools/run-gates/selftest-budgets.txt@1127ec3c:138`.

**What is wrong:** KICK-aKeptRoute-2 adds four actions-free plants and five check_free_line rows, and raises FLOOR_ASSERTIONS 884 to 889.
The row stays at 370 and still ends at KICK-dKeptSession-43's reading.

**Consequence:** Each new plant builds a scratch repository and spawns the hook, and a refused commit now makes a second card read.
That cost is unpriced, so the row's margin shrinks unseen.
The amount is a few seconds against 370 s; the finder graded it medium, the skeptic low, and the binding low stands.

**Fix (the finder's fix was judged INSTANCE-ONLY; this is the skeptic's class-level fix):** Read by direct CLI every actions-free plant whose commit is refused: the four `commit-` plants and the existing `probes-none`, whose refusal now makes the added card read.
Add the four plants' sum and `probes-none`'s growth to the row's proxy at x1.5, name KICK-aKeptRoute-2 in the row, and confirm it stays under the leg's ceiling in tools/gate-legs.json.
The finder's proposal, pricing the four new plants alone, cures the cited instance only.

**Left-shift gate:** class `budget-row-not-remeasured-after-added-arms`. A check that a FLOOR_ASSERTIONS move in a held suite comes with a move of its budget row would catch the class.

### 9. LOW — The `Card preconditions not listed:` fallback is matched by no row (finding 12)

**Where:** `tools/hooks/scratch-guard.js@22267786:3340` and `tools/hooks/scratch-guard.js@22267786:1446`.

**What is wrong:** The commit message and tools/hooks/README.md state that a list that throws leaves the refusal standing with one line.
No fixture row matches that line, and no WHAT THIS DOES NOT CHECK note declares it unobserved.

**Consequence:** Contained. The refusal stands either way, since exit 2 is outside the try.
A regression that drops the line reds nothing.

**Fix (the finder's fix was judged INSTANCE-ONLY; this is the skeptic's class-level fix):** Cover both sites.
For 3340, add one check_free_line row over a commit the actions.free arm refuses with an injected throw through the module export, asserting exit 2, the arm's refusal and `Card preconditions not listed:`.
For 1446, add either a row or a WHAT THIS DOES NOT CHECK line stating that the orientation refusal's fallback line is unobserved.
The finder's proposal, the one row for 3340, cures the cited instance only.

**Left-shift gate:** class `rule-stated-with-no-check-that-fails`. The row joins the `scratch-guard self-test` leg.

### 10. LOW — KICK-aKeptRoute-1 AC9 has no observation in the tail-race plant (finding 15)

**Where:** `skills/session-kickoff/card-store.fixture.sh@f8e88adf:1145` (the plant spans 1122-1159).

**What is wrong:** AC9 says any plant of AC4 to AC8 that holds also compared the card file's body to the stored card.
tail-race, the AC8 plant, never calls check_card_kept and never reads `$R/.claude/orientation-card.md`.
Both of its held lines test the stored card alone.

**Consequence:** A stale card-file render in the one plant with two concurrent writers would still print held.
The hook's actions.free arm and item row read that file.
This is a coverage gap against the spec's stated criterion, with no behaviour effect shown.

**Fix (judged SOUND by the skeptic):** After `wait "$bp"` in the staged round, and after each unstaged round, also require the card file's body to equal the stored card.
Use the comparison check_card_kept's third clause makes, folded into the two existing held lines so FLOOR_ASSERTIONS does not move.
The skeptic judged the finder's staged break weak: moving remove_dir_lock above write_card_file would likely not red the row, since the two renders do not overlap in the staged round.
A break that does red is the door skipping write_card_file in one mode, which is AC9's own red case.

**Left-shift gate:** class `rule-stated-with-no-check-that-fails`. The comparison joins the `manifest-check self-test` leg.

## Unverified findings

None.

## Refuted findings and twins

No refuted finding was shown, and no same-address pair. No twin is flagged.

review-shape kind=diff-review round=1 intensity=full at=synth raw=15 confirmed=14 refuted=0 merged=1 unverified=0 blocker=0 high=0 medium=8 low=6 agents=11 out-tokens=131343 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=0 state=CONVERGED
## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/hooks/scratch-guard.js:3333 | medium | medium | confirmed | Read both sites at 0b37e146e in tools/hooks/scratch-guard.js. checkOriented (line 1425) resolves the toplevel from path.resolve(cwd, ...extractCommitTarget targets), so a `git -C W commit` or `cd W && git commit` is judged against W. runFreeAction (lines 3333-3337) resolves the list's toplevel from resolveRoleRoot(data.cwd) alone and never reads the command, so its `tree` row compares the card's tree cell with the payload cwd's tree P and prints `the card names tree W and this commit targets P: cd P && /session-kickoff`. The list is new in this diff (the base runFreeAction printed only free.deny), so the false row is introduced here. Reachable but narrow: the arm refuses only when P's .claude/orientation-card.md names this session as card-owner at `item — none`, while the stored card's tree cell is W, which needs the same session to have rendered a card in P and then kicked off again in W; the live tree shows card files are per tree with different owners in the normal case. The refusal itself predates the diff (checkFreeAction already judged the cwd tree); the new consequence is a false row whose command moves the card off the passing tree. Judged from source, no run. Fix is unsound as written: passing the commit target's toplevel to readCardPreconditions also moves the `item` row to W's card file (readItemPointer(toplevel)), while checkFreeAction refused on P's card file. In the fix's own proposed fixture the other worktree holds no card file, so the item row reads unjudged and the asserted item row never prints; where W does hold one, the item row answers for a file the arm did not read. It trades one two-answers row for another. | unsound | two-answers-to-one-question | class:two-answers-to-one-question |
| 2 | security | skills/session-kickoff/card-store.fixture.sh:1193 | medium | medium | confirmed | Observed in tools/gate-legs.json at HEAD: the `manifest-check self-test` leg's guard is exactly `skills/session-kickoff/` and `{prefix}/lib/`, and the range's diff stat lists no gate-legs.json. manifest-check.test.sh (lines 2470-2492) loops every card-store plant, and the new `incident` plant resolves the hooks kit's scratch-guard.js from GOVROOT (card-store.fixture.sh:1193) and runs it via run_card_hook (line 345). At the base the fixture held no hook call (grep of the base file finds no scratch-guard or run_card_hook), so this sibling read is introduced by the diff. run-gates.sh's `changed()` (line 629) skips a guarded leg when no guarded path differs from BASE, so an edit to scratch-guard.js alone does not select this leg on a scoped run; this is the shape memory/gotchas/held-suite-guard-misses-a-sibling-kit.md records. Contained: GATE_FULL in remote CI and the pre-push hook's forced total run bound the stale window (run-gates.sh lines 618-628), so it costs an early signal, not a merge verdict. The fix cures the cited file but not the class the gotcha names (the module and what it loads): on the plant's path the hook also loads ./leak-rows.js for the Bash calls (line 3490) and the policy kit's policy-mirror.js for the `actions.free` read behind step 4's refusal (resolvePolicyHelper, line 3567), and neither is in the guard. | instance | held-suite-guard-misses-a-sibling-kit | class:held-suite-guard-misses-a-sibling-kit |
| 3 | security | skills/session-kickoff/card-store.fixture.sh:1232 | medium | medium | confirmed | Read the plant at skills/session-kickoff/card-store.fixture.sh:1179-1233. Steps 6 to 10 each call run_card_hook on a Write/Edit under src/ and only require rc 0; the only rc 2 the plant requires is step 4's `git commit`, which checkOriented/runFreeAction answer, not checkRouted. No step requires a write-gate refusal, and no step reads the hook's stderr on an admit. checkRouted (scratch-guard.js:2203-2325) has several silent or witness admits that exit 0 whatever the card routes: a session/target common-dir key mismatch returns null (line 2223), an absent conf returns a witness (line 2233), and the red-fix lane admits the main loop. So the row `every later hook call is admitted` would read green with the gate not deciding. The acceptance ledger (line 35) states the plant was not run against the base engine or hook in this pass and defers the RED-first observation to the close; the build folder holds no reviews directory and no record of that red in the range. Contained as the finder says: row 3 counts the units on both cards after each step and catches a swapped route independently. The fix is sound from source: for a Write, main runs checkRouted before runFreeAction, and after step 2 the card routes only the CLOSED unit with no run-state file and no open red, so the control meets step 9b's deny; requiring the write gate's refusal text keeps it from passing on another arm's exit 2. | sound | fixture-passes-by-finding-nothing | class:fixture-passes-by-finding-nothing |
| 4 | correctness | tools/hooks/scratch-guard.js:3337 | medium | medium | confirmed | Read tools/hooks/scratch-guard.js. checkOriented (1422-1437) resolves the commit's cd/-C target via extractCommitTarget and passes hit.toplevel of that target to readCardPreconditions; runFreeAction (3333-3337) passes the toplevel of resolveRoleRoot(data.cwd), which (2821-2835) walks only from cwd and CLAUDE_PROJECT_DIR and never reads the command's target. main runs checkOriented at 3447 and, on its admit, runFreeAction at 3498, so with cwd A, a stored card naming B and `git -C B commit`, the orientation check admits (tree met for B), checkFreeAction (3275-3277) arms on A's card file at item none and refuses, and the tree row (1346-1348) compares the card's B with here=A and prints `the card names tree B and this commit targets A: cd A && /session-kickoff`. That row is false for this commit and its command moves the card off the tree the commit targets. The mirror also holds: the list at 1444 reads the item row from the target tree via readItemPointer(toplevel) while the arm reads the cwd tree. In scope: readCardPreconditions and both call sites are absent at the base (grep of the base file shows only extractCommitTarget). The path is narrow (a session with an owned item-none card file in A and a stored card naming B, committing into B from A) and the refusal itself stands, so the effect is a wrong remedy line, contained. | sound | - | class:two-answers-to-one-question |
| 5 | correctness | help/orientation-card.md:192 | low | low | confirmed | help/orientation-card.md line 192 reads `a route naming a buildable unit` and the diff added that line. The route row at tools/hooks/scratch-guard.js 1350-1357 is met by extractRouteUnits(c.text).units.length > 0 alone; the function's doc comment (1303-1304) and tools/hooks/README.md line 483 both state the list does not check that a unit is buildable. The help page therefore states a precondition the code does not judge. Documentation only, no effect on behaviour. | sound | - | class:two-answers-to-one-question |
| 6 | seams | tools/hooks/scratch-guard.js:3333 | medium | - | refuted | duplicate of id=4: the same two call sites of readCardPreconditions (runFreeAction 3333-3337 over the cwd tree, checkOriented 1422-1444 over the commit target), the same false `tree` row on `git -C <other-worktree> commit`, and the same mirrored item-row mismatch. The defect is real and is confirmed under id=4. | sound | - | - |
| 7 | seams | skills/session-kickoff/manifest-check.sh:1722 | medium | medium | confirmed | Read skills/session-kickoff/manifest-check.sh at the head. print_rekeyed_card sets the global CARD_TMP=$sd (line 1698) and calls write_session_card "$sd/rekeyed" keep (1722); the door takes `t=$CARD_TMP` (1861), sends write_card_file's output to $t/door.now (1924) and appends to $t/door.said (1928-1930), so those lines land in $sd, which line 1732 removes. print_replay restores CARD_TMP (1651) and the dispatcher's `replay) print_replay; write_session_card - render; print_card_said` (3576) reads only the main scratch's door.said. write_card_file prints `took over:` only when the owner line names another session (1781-1793, 1815); after the re-key's render the file is owned by CARD_SID, so the dispatcher's render sets no `took` and prints nothing. The line is lost whenever the re-key is the first door call: view key moved, a card file owned by a dead session, and resolve_build_card made no door call. Skipped lines are re-said by the later render, so only the took-over line is lost. In scope: at the base print_rekeyed_card made no write_card_file call and the dispatcher ran `replay) print_replay; write_card_file` straight to stdout, so the line printed once. It contradicts the unit 1 spec lines 190-192, which name the replay's re-key as a carried case. card-store.fixture.sh holds no `took over` assertion, so nothing catches it. Not run: judged from source. Consequence is one lost informational line on a narrow path; the card and the card file themselves are written correctly. | sound | - | class:global-set-and-never-read |
| 8 | seams | help/orientation-card.md:192 | low | low | confirmed | help/orientation-card.md lines 190-192, added by this diff, say a refused commit lists 'a route naming a buildable unit'. tools/hooks/scratch-guard.js readCardPreconditions' route row is met by `extractRouteUnits(c.text).units.length > 0` (1353-1354), and its header says it does not check that the unit is buildable (1303-1304); tools/hooks/README.md in the same diff says the same. The help text overstates the row. Documentation wording only, no effect on behaviour. The diff's help text has no second place making the claim, so the reword cures it. | sound | - | class:two-answers-to-one-question |
| 9 | verification | tools/run-gates/selftest-budgets.txt:138 | medium | low | confirmed | The range's diff of tools/run-gates/selftest-budgets.txt changes only the `manifest-check self-test` row; the `scratch-guard self-test` row (line 138) still reads 370 and ends at KICK-dKeptSession-43. The same diff adds four plants to actions-free.fixture.sh, puts them in the suite's plant loop, adds five check_free_line rows and raises FLOOR_ASSERTIONS 884 to 889. The row's own history re-prices for additions as small as 1s (KICK-dKeptSession-43's two plants at 1.4s), and 370 is the sum of every earlier proxy (354 plus main's move of 16), so it holds no slack for the new cost. Unit 2's spec and ledger hold no mention of a budget, while unit 3 of the same build did re-price its row. Graded low, not the finder's medium: by the row's own precedent these plants cost about a second each, so the unpriced amount is a few seconds against 370s and nothing is graded differently unless the suite is already at its budget. The fix prices only the four new plants: the actions.free deny site (scratch-guard.js 3329-3337) calls readCardPreconditions with no `card`, so the pre-existing refused-commit plant probes-none (test row 2640) now also pays a spawned card read that the fix leaves unpriced. | instance | budget-row-not-remeasured-after-added-arms | class:budget-row-not-remeasured-after-added-arms |
| 10 | verification | skills/session-kickoff/card-store.fixture.sh:1164 | medium | medium | confirmed | Observed: card-store.fixture.sh:1173-1174 builds the AC11 lock by hand, writing owner, until and pid.door itself with an ended pid. The engine's own record, manifest-check.sh:1868 `write_dir_lock_pid "$CARD_LOCK_DIR" door "$$"`, has no reader in any fixture or suite: a tree-wide git grep for `pid.door` matches fixture lines 1163 and 1174 only, and `write_dir_lock_pid` has the single call site at 1868. Deleting 1868 leaves AC11 green, because check_dir_lock_stale (467-481) reads the planted file. The comment at 1164, `Staged against a door recording no process, the row reds`, is therefore false. Introduced by this diff: the base has no CARD_LOCK or door code under skills/. Consequence is contained: without the record a crashed writer's lock still breaks at its CARD_LOCK_HOLD deadline (20 s default, line 326), so medium. Fix judged unsound: its primary route cannot hold the lock. The stub's budget-delay sleeps inside run_item_boundary, called from write_pointers before the door is entered at manifest-check.sh:3210, so the sleep is outside the lock (which is why tail-race's append lands during it). `kill -9 once the lock dir exists` would race a millisecond window, and $! there is the wrapping subshell, not the engine whose $$ is recorded. | unsound | rule-stated-with-no-check-that-fails | class:rule-stated-with-no-check-that-fails |
| 11 | verification | skills/session-kickoff/manifest-check.sh:1727 | medium | medium | confirmed | Observed: the lock refusal arms exist at manifest-check.sh:1528 (write_card), 1727 (replay), 2571 (append), 3197 (print_card_unwritten) and 3318 (lookup). A git grep of HEAD for `lock stayed held` matches manifest-check.sh and help/orientation-card.md only, never a fixture or suite. The tail-lock plant (card-store.fixture.sh:1160-1178) runs only run_card_route, the append, under the live lock and greps `nothing was appended`. `no card is stored at` (the new `absent` arm, 3198) matches no fixture either; the fixture's only `pointers not written` rows (794, 812) are the cap case. All of this is new in the diff (the base has no such strings under skills/). Consequence is missing coverage of four reachable refusal paths, not a shown wrong result, so medium. Fix judged instance: it adds rows for the four lock arms but none for the `absent` arm the finding also names. | instance | - | class:rule-stated-with-no-check-that-fails |
| 12 | verification | tools/hooks/scratch-guard.js:3340 | low | low | confirmed | Observed: `Card preconditions not listed:` is emitted at scratch-guard.js:1446 and 3340 and documented at tools/hooks/README.md:482. A git grep of HEAD for `not listed:` under tools/ and skills/ matches only those three places; no row in actions-free.fixture.sh, scratch-guard.test.sh or card-store.fixture.sh matches it. The four new commit-* plants (commit-item, commit-tree, commit-unoriented, commit-unreadable) all go through the listed path, and no WHAT THIS DOES NOT CHECK note declares the fallback unobserved. Both sites are added by this diff. The refusal still stands either way (exit 2 is outside the try), so the effect is one uncovered line of message: low. Fix judged instance: its one row covers 3340 and leaves the identical fallback at 1446 with no row and no declared gap. | instance | - | class:rule-stated-with-no-check-that-fails |
| 13 | intent | skills/session-kickoff/manifest-check.sh:1698 | medium | medium | confirmed | Read skills/session-kickoff/manifest-check.sh at 0b37e146e; not run. print_rekeyed_card sets CARD_TMP=$sd (1698) and calls write_session_card (1722), which binds t=$CARD_TMP at entry (1861) and appends write_card_file's lines to $t/door.said (1925-1930), i.e. $sd/door.said. Line 1732 then runs rm -rf "$sd" and print_replay restores CARD_TMP=$keep (1651). The dispatcher's `write_session_card - render; print_card_said` (3576) reads $keep/door.said. By then write_card_file finds osid == CARD_SID, so `took` stays empty and no line prints. Reachable when the re-key is the first door call (no build routed so resolve_build_card is skipped, or its adopt did not write), the view key moved, and the card file has a dead other owner. At the base the dispatcher's single write_card_file (base 2958) was the first render and printed the line, so the diff introduced the loss. Spec KICK-aKeptRoute-1 lines 190-192 state the line is carried for a re-key that wrote before the dispatcher's render. The effect is one lost informational line on a narrow path; the takeover itself still happens. Fix: the second alternative (a path fixed at dispatch) is sound, but the first, a raw append of $sd/door.said into the kept dir's door.said, introduces a duplicate. Where an adopt already put a `card-file — skipped: another live session` line in $keep/door.said and the re-key's render prints the same line into $sd/door.said, the append makes the verb print it twice; today the door's dedupe prints it once. | unsound | - | class:global-set-and-never-read |
| 14 | intent | help/orientation-card.md:192 | medium | low | confirmed | help/orientation-card.md:192, added by this diff, lists the route precondition as 'a route naming a buildable unit'. The route row in tools/hooks/scratch-guard.js readCardPreconditions (1351-1358) is met by extractRouteUnits(c.text).units.length > 0, and its doc comment (1294) says 'one `- unit:` line or more'. tools/hooks/README.md:483 says 'The list does not check that a route's unit is buildable', and the KICK-aKeptRoute-2 spec line 47 names a buildable-unit test on the route row as a non-goal. So the help sentence describes a check the list does not make: a card routing only an unbuildable unit shows no route row in the refused commit's list. Graded low because it is a documentation misstatement with no effect on behaviour. Fix: the reword matches what the reader checks, and a grep for the phrase outside memory/builds found no other instance describing the list (.governance/instructions.toml:101 uses it for the write gate, where it is correct). | sound | - | class:two-answers-to-one-question |
| 15 | intent | skills/session-kickoff/card-store.fixture.sh:1145 | low | low | confirmed | Read skills/session-kickoff/card-store.fixture.sh tail-race (1122-1159). Both held lines test only measure_card_units "$T1" and read_card_section "$T1", the stored card. Neither calls check_card_kept (defined at 319, called only at 725, 1074-1117) nor reads $R/.claude/orientation-card.md. Spec KICK-aKeptRoute-1 AC9 (line 371) says any plant of AC4 to AC8 that holds also compared the card file's body to the stored card, and AC8 is tail-race. So AC9 has no observation in that plant, and a stale card-file render there would still print held. This is a coverage gap against the spec's stated AC with no behaviour effect. Fix: adding the file-to-stored-card comparison (check_card_kept's third clause) to the two existing held lines cures the gap without moving FLOOR_ASSERTIONS, and I see nothing it breaks, since each door call renders the file from the stored card under the lock. The proposed staged break is the weak part: in the staged round the append's door call completes during the boundary's 3 s budget sleep, so the two renders do not overlap, and moving remove_dir_lock above write_card_file would likely not red that row. A break that does red is the door skipping write_card_file in one mode, which is AC9's own red case. | sound | - | class:rule-stated-with-no-check-that-fails |
