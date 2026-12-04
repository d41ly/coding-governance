**Serves:** diff-review TOOL-aHonedLegs-3 TOOL-aHonedLegs-4 TOOL-aHonedLegs-5
**Caused-by:** TOOL-aHonedLegs-3

# aHonedLegs — Tier-2 diff review of the cumulative diff landing on main, round 1

*2026-12-03. Five finder lenses ran, then skeptic batches prompted to refute each finding, then this synthesis. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer.*

**Range reviewed: `d10208f4aacb6bbcfb6c7197bc0572c9ad7f4859...4adfae3cb9d7296d751f4b2b58a81b31883bccf0`**

**Round: 1.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER or a HIGH.
Seven confirmed findings are MEDIUM and five are LOW, in ten items.
No item ships a wrong verdict, a wrong exit or wrong stripped bytes.
The mediums share one theme: the build's speed-ups and its new branches rest on one-off probes, and a standing arm either is absent or cannot tell the fast path from its fallback.
M1 is the one to fold first: the join's whole speed-up can regress to one awk process per text with every gate green.
The lenses had no spec and no context, only the range's commit messages.

## Review shape

Intensity full, raw 15, confirmed 12, refuted 3, merged 0, unverified 0 (0 uncertain), precision 0.80.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 1 | 0 | 1 | 0 | 0 | 0 | 0.00 |
| seams | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 5 | 5 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 6 | 4 | 2 | 0 | 0 | 0 | 0.67 |

Adjudicated tally by item: 10 items (0 blocker, 0 high, 5 medium, 5 low).
Adjudicated tally by raw confirmed finding: 12 (0 blocker, 0 high, 7 medium, 5 low).
The two tallies differ because M1 holds three findings of one defect (1, 3, 5); the harness counted no merge, and the skeptic marked 3 a duplicate of 1.
Every confirmed finding keeps its binding grade.

### Run integrity

- Lenses 5/5 returned, 0 died. Skeptic batches 5/5 returned, 0 died.
- 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 9 judged sound, 1 judged UNSOUND (finding 11), 2 judged INSTANCE-ONLY (findings 5 and 9), 0 none proposed, 0 not judged.
- Severity on confirmed findings: 0 ungraded by the skeptic, 0 re-graded by the skeptic.
- Unverified findings: 0 answered uncertain, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Intent: neither `specs` nor `context` was supplied, so the lenses had only the range's commit messages.
- Checklist: 36 items, acquired by the harness from `--for-diff d10208f4aacb6bbcfb6c7197bc0572c9ad7f4859..HEAD`, each assigned to exactly one of 5 lenses: security 8, correctness 7, seams 7, verification 7, intent 7.
- By design: none supplied, no caller byDesign and a block of 0.
- Refuted findings shown: 3. Same-address pairs shown: 0.
- Dispositions: unclassed refuse; 36 class slugs handed; 233 leg names read from tools/gate-legs.json.

Every integrity count that would mark the run incomplete is zero.

### Twins

Refuted finding 14 is a twin of confirmed finding 4 (item L1).
Both cite the design record's lines 124 and 161 and the `memory/DECISIONS.md` row at line 286 as stale.
Finding 14 was refuted because a dated record and an append-only row are not claims about now.
It stays refuted and uncounted, and it changes no grade.
Finding 4 stands on the build README's authored lines, which finding 14 did not cite.
Refuted findings 2 and 12 describe defects no confirmed finding describes, so neither is flagged.

## Items

### M1 — MEDIUM — the strip-parity arm cannot tell the one-process batch from its per-text fallback (findings 1, 3, 5)

**Where:** `tools/memory-tree/deviation_join.py@ba7b2224:1683` (the arm's predicate), fallback at `:538-541`, the one call site at `:719`.

**What is wrong:** `extract_authored_set` stores the batch only under `len(cuts) == len(batch) and not lines`, then runs `extract_authored(t)` for every text still unstored.
A batch whose output does not cut into one segment per text is therefore refilled silently by the per-text path.
`check_strip_parity` reads only the store afterwards and holds on `single == batch`, so it then compares the per-text path with itself.
Three probes reproduced it: with `STRIP_WRAP = ''`, and with `STRIP_WRAP = '$0 == dj_mark { g = 0; next } '`, the set call started one awk per text and the arm returned True.
Deleting the call at `:719` leaves every arm green too, because `check_material` strips lazily.
The batch's non-zero-exit `Unmeasured` branch (`:534`) and its token-in-text branch (`:505`) are reached by no arm.

**Consequence:** stripped bytes and verdicts stay right.
A regression to one awk process per text, the 1635 s wall (PINNED, the TOOL-aHonedLegs-3 ledger) this unit removed, lands with the suite green.
The only process count is spec AC5, a one-time main-loop observation.
The arm does still red on the spec's named case (the wrap kept, `g = 0` removed).

**Fix (the skeptic's class-level fix; finding 5's fix was judged INSTANCE-ONLY, findings 1 and 3's were judged SOUND and are contained in it):**
- In `check_strip_parity`, count awk starts around the set call and hold only on exactly one start for the 8 texts and zero fallback starts.
- Count them also across one fixture population read that compares revisions (the gen-text plant, through `read_population`), and hold only when that read starts one awk process, so a dropped or bypassed call at `:719` reds too.
- Keep the token-in-text and non-zero-exit drives.
- The finder's proposal (count inside the arm alone, or have `extract_authored_set` return its stored count) cures the cited instance and leaves the `:719` instance standing.
- Seen-red the build must run: `d.STRIP_WRAP = ''` and the `{ g = 0; next }` wrap without `print` must each turn `check_strip_parity()[0]` False.

**Left-shift gate:** the widened arm runs in the `routed-commits selftest` leg.
Class entries `fixture-passes-by-finding-nothing` and `observed-by-claim-no-arm-discharges` gain this instance: a parity arm over a path with a silent fallback must assert which path produced the value.

### M2 — MEDIUM — the spawn-counter lock is declared observed, and no arm reads the counter (finding 6)

**Where:** `tools/memory-tree/routed_commits.py@2b6e96da:177` (the locked increment); the arm's predicate at `tools/memory-tree/deviation_join.py@ba7b2224:1707`.

**What is wrong:** spec TOOL-aHonedLegs-3 S4 says the lock around `GIT_SPAWNS[0] += 1` is "Observed by AC2".
AC2 is a one-off `python -c` probe.
The standing arm `check_pickaxe_parity` holds on `serial == pooled` and never reads `GIT_SPAWNS`.

**Consequence:** removing the lock, or counting outside it, leaves every arm green.
The counter feeds the self-test's constant-spawn arms (`tools/memory-tree/routed_commits.py@2b6e96da:1128-1133`, `:1524-1526`, `:1597-1599`), so a lost increment under the eight-worker pool would show as a flaky or wrongly green spawn-count arm with nothing pointing at the cause.
Grading is unaffected.

**Fix (judged SOUND by the skeptic):** in `check_pickaxe_parity`, read the counter around the pooled call and require `GIT_SPAWNS[0] - before == len(asks)`, and the same delta for the serial loop.
Seen-red: replace `GIT_SPAWN_LOCK` with a no-op context manager and `run_git`'s increment with a read, a `time.sleep(0)`, then the write; the arm must return False.

**Left-shift gate:** the arm runs in `routed-commits selftest`.
Class `observed-by-claim-no-arm-discharges`: a spec's "Observed by ACn" must name a standing arm, never a one-off probe.

### M3 — MEDIUM — the concurrent plant-row runner has no re-runnable check (finding 7)

**Where:** `tools/playbook/adopt-playbook.sh@434d77e8:239` (`init_plant_rows` and `run_plant_rows`, `:225-262`).

**What is wrong:** TOOL-aHonedLegs-5's AC1 to AC4 ran in a scratch harness (`plant-probe.sh`, `stub.py`) that the diff does not commit, and the unit "adds no arm".
A grep of `tools/` for `plant-probe`, `init_plant_rows` and `_pj` names only `adopt-playbook.sh` itself.

**Consequence:** nothing fails if the job bound stops being capped at 8 or falls to 0 (`$((_pn % _pj))` would then divide by zero), if the `trap 'rm -rf "$_pd"' EXIT` is dropped and every run leaks a temp directory, or if a child that wrote no exit code stops grading as a failed row.
The existing plant tables catch a mispaired row only.
No wrong result ships today; the divide-by-zero is a regression path, not a present defect.

**Fix (judged SOUND by the skeptic):** commit the probe as an arm of the kit's own self-test, sourcing the two functions against a stub script, and assert:
- (a) table-order grading with later rows ending first;
- (b) `_pj` is 8 under a shadowed `nproc` printing 64, and 1 when every source fails;
- (c) `_pd` is gone after an `exit 1`;
- (d) a row with no `.rc` file prints `arm FAIL`. The skeptic notes the file cannot be removed between the function's own `wait` and its grading loop, so reach it with a stub `PY_BIN` that kills its wrapping subshell.

Each needs its seen-red line: remove the cap line, the trap, and the rc check in turn.

**Left-shift gate:** `harness arms (fail branches armed or pinned)` should see the runner's fail branches once the arm exists.
New class `acceptance-probe-left-uncommitted`: an acceptance criterion met by a scratch harness that is not committed leaves the behaviour with no standing check.

### M4 — MEDIUM — the kit README row states one awk process per text, the behaviour the unit removed (finding 10)

**Where:** `tools/memory-tree/README.md@bb13aa36:26`.

**What is wrong:** the `routed_commits.py` row reads "armed, it starts one awk process for every revision text it strips, and one `git log -S` for each ledger line and each rescope row".
Beside the per-item `git log -S` clause this says one awk per text.
The code feeds every unstored text to one awk process and falls back per text only for a text holding the token or a segment-count mismatch.
Spec AC6's `grep -c "one awk process"` prints 1 on this wording, so the criterion is green on a sentence stating the opposite of the mechanism built.

**Consequence:** the kit's only prose account of the armed join's spawn cost tells the next reader that awk spawns still grow with the texts.
No behaviour is affected.

**Fix (judged SOUND by the skeptic):** reword to, for example, "armed, it strips every revision text through one awk process in all (one per text only for a text holding the batch token or when the batch output does not cut cleanly), and starts one `git log -S` for each ledger line and each rescope row, ...".
Keep the literal "one awk process" so AC6 stays green.

**Left-shift gate:** class `criterion-asserts-what-its-own-command-cannot-show`: a wording criterion greps a phrase that only the right sentence contains, or also greps the wrong one to zero (here `one awk process for every`).

### M5 — MEDIUM — the design record says the parity arm plants a sentinel-holding text, and it does not (finding 11)

**Where:** `memory/builds/aHonedLegs/build/2026-12-02-build-TOOL-aHonedLegs-3-2-two-leg-design.md@3fea237f:42`; the arm at `tools/memory-tree/deviation_join.py@ba7b2224:1658`, the token drawn near `:501`.

**What is wrong:** the record says of the built alternative "Test it could lose: a text containing the sentinel, or awk state leaking across texts; the parity arm plants both."
The arm plants only the state leak.
Its eight fixed texts cannot hold the token, which `extract_authored_set` draws per call with `secrets.token_hex(16)`, and nothing patches `secrets`.

**Consequence:** the `token not in t` filter and the `len(cuts) == len(batch) and not lines` fallback have no check behind them, while the record claims one of them is planted.
The skeptic narrowed the impact: with the filter dropped the count mismatches, nothing is stored and every text is stripped singly, so the result stays correct and only the batch saving is lost.
No path to a mis-stored segment was found.

**Fix (the finder's fix was REJECTED by the skeptic; this is the skeptic's corrected fix):**
- In `check_strip_parity`, patch `secrets.token_hex` to a fixed letter-led value for the set call and add a text holding that value on a line of its own.
- Count the awk processes the set call starts (wrap `subprocess.Popen` and `subprocess.run` for the call) and assert `single == batch` AND exactly two awk processes, one for the batch and one for the token text.
- Removing the `token not in t` filter then starts one process per text plus the batch, and reds.
- Correct the design record's line 42 to name what is planted.
- Add the segment-count fallback to the arm's NOT CHECKED sentence unless a stand-in awk output is planted for it too.

This fix shares its process count with M1's; build them together.

**Left-shift gate:** the arm runs in `routed-commits selftest`.
Class `observed-by-claim-no-arm-discharges`: a record's "the arm plants X" names the plant's text in the arm, so a reader can grep it.

### L1 — LOW — the build README still says unit 5 is unwritten and that nothing lands (finding 4)

**Where:** `memory/builds/aHonedLegs/README.md@dcde3b47:34` (`:32-34` and `:40`); also `memory/DECISIONS.md@b891c578:286` and the design record `@3fea237f:124` and `:161`.

**What is wrong:** the README's authored lines say TOOL-aHonedLegs-5 is "MISSING, to be authored" and "Nothing lands. Commits stay on branch/two-leg-speed-design-d51d7c".
The same file's generated table shows unit 5 CLOSED at rev-1, its acceptance ledger records the built run (2463.8 s to 612.6 s), and this diff is the one landing on main.
The DECISIONS row says "two fixes are built on the branch and one is specced", and the design record says the shell half is "specced and not built".
The skeptic found no record of an owner instruction lifting "Nothing lands".

**Consequence:** the records contradict the tree they land with, and "Nothing lands" reads as a standing rule this landing breaks.
No behaviour changes.

**Fix (judged SOUND by the skeptic):** before landing, update the README's authored "Spec set" and "Nothing lands" lines to the closed state, or record the owner's instruction that lifts the rule.
That recorded instruction also covers the three specs' "this build lands nothing" restatements (spec-3:57, spec-4:51, spec-5:47).
For the append-only DECISIONS row and the dated design record, add a superseding row or a dated note naming unit 5's build and its measured wall; do not edit them.

**Twin:** refuted finding 14 cited the dated record and the DECISIONS row alone and was refuted as a record of a moment.
The README lines are this item's standing core; the superseding note is the harmless half.

**Left-shift gate:** `build README slot contract` or `memory hygiene` could refuse an authored "MISSING" line for a unit the generated table shows CLOSED.
Class `amendment-leaves-its-other-half-standing`.

### L2 — LOW — `run_fixture_children`'s duplicate-command refusal and order contract have no arm (finding 8)

**Where:** `tools/playbook/render_playbook.py@a4acbdbc:2648` (definition `:2642-2653`, one call at `:3350`).

**What is wrong:** TOOL-aHonedLegs-4's AC1 and AC2 were one-off `python -c` probes, and the unit "adds no arm".
No arm of `run_selftest` calls the function with a repeated command.

**Consequence:** deleting the `keys.count(key) > 1` check keeps the suite green, and a later table that repeats a row would then be graded twice from one child with no red.
Today's four tables hold no duplicate, so the branch never runs.
Mispairing of distinct commands is covered indirectly: the reversed-futures break reds 65 of 212 arms.

**Fix (judged SOUND by the skeptic):** add one `check_arm` in `run_selftest` that calls `run_fixture_children` with one cheap command listed twice and holds on `ValueError`, plus the spec's four-sleeper probe asserting results come back by argv.
Seen-red: delete the `keys.count(key) > 1` check.

**Left-shift gate:** the arm runs in `playbook render selftest`.
Class `acceptance-probe-left-uncommitted`, as M3.

### L3 — LOW — two docstrings and one COST paragraph still give the old account of the armed join's spawns (finding 9)

**Where:** `tools/memory-tree/routed_commits.py@2b6e96da:100` and `:785`; the third account at `tools/memory-tree/deviation_join.py@ba7b2224:105-109`.

**What is wrong:** the diff rewrote the README's account of the armed join's cost and left "armed, its spawns grow with the chain-build specs' revisions" standing twice in the module it touched.
The diff made that sentence stale: the strip is now one awk process for the whole set.
AC6 greps the README alone.

**Consequence:** the file and its README give two accounts of one behaviour.
Comment only, no effect on a verdict or an exit.

**Fix (the skeptic's class-level fix; the finder's fix was judged INSTANCE-ONLY):**
- Reword all three accounts to what the code now does: `tools/memory-tree/routed_commits.py@2b6e96da:100` and `:785`, and the COST paragraph of `tools/memory-tree/deviation_join.py@ba7b2224:105-109` (one awk process for the whole set of texts, one `git log -S` per ledger line and rescope row under at most eight workers).
- Widen AC6's probe to fail on a match of `spawns grow with` in `routed_commits.py` or `one strip per revision` in `deviation_join.py`.
- The finder's proposal (reword the two docstrings, grep `spawns grow with`) cures the cited instance and leaves the `deviation_join.py` paragraph standing.

Word these to agree with M4's corrected README row.

**Left-shift gate:** class `amendment-leaves-its-other-half-standing`: a unit that rewords one account of a behaviour greps the tree for every other account before it closes.

### L4 — LOW — the layer table's comment documents three fields, and the reader now takes four (finding 13)

**Where:** `tools/playbook/adopt-playbook.sh@434d77e8:281` (comment `:280-282`; reader at `:241`).

**What is wrong:** the comment gives the row shape as `<plant>|<exit>|<a line it must print>`.
The table is now read by `run_plant_rows` with `read -r _tp _trc _twant _tnot`.
The old loop's last variable took the rest of the line, pipes included; now a `|` inside an expected line ends it and the remainder becomes the must-not-print line.

**Consequence:** a future layer row whose expected line holds a `|` fails as `printed <rest>`.
The failure is loud, and none of the 23 current rows has it.

**Fix (judged SOUND by the skeptic):** update the layer block's comment to the function's four-field shape, stating that a fourth field is a line the child must not print and that an expected line cannot hold a `|`.

**Left-shift gate:** class `a-folded-field-leaves-its-row-shape-docs-behind`: folding a table into a shared reader greps every block comment that states a row shape.

### L5 — LOW — an unasked whitespace edit inside a plant table the unit holds fixed (finding 15)

**Where:** `tools/playbook/render_playbook.py@a4acbdbc:3245`.

**What is wrong:** the first row-kind plant row changed from `(['add'], 0, ['state ...` to `(['add'], 0,['state ...`.
TOOL-aHonedLegs-4 states "No change to any plant row", and commit 3b4af4e31's message says the plant rows are unchanged.

**Consequence:** cosmetic only; the tuple's value is identical.

**Fix (judged SOUND by the skeptic):** restore the space: `(['add'], 0, ['state fixture.alpha · unchanged', ...`.

**Left-shift gate:** new class `unasked-edit-inside-a-held-fixed-table`: where a spec holds a table fixed, the close diffs the table's rows against the base and expects no changed line.

## Outstanding

No finding is unverified.

review-shape kind=diff-review round=1 intensity=full at=synth raw=15 confirmed=12 refuted=3 merged=0 unverified=0 blocker=0 high=0 medium=7 low=5 agents=11 out-tokens=103050 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/memory-tree/deviation_join.py@ba7b2224:1683 | medium | medium | confirmed | Read tools/memory-tree/deviation_join.py@ba7b2224:490-541 and 1658-1689. extract_authored_set stores the batch only under `len(cuts) == len(batch) and not lines` (538) and then runs `for t in todo: extract_authored(t)` (540), so a miscut batch is refilled by the per-text path; check_strip_parity (1681-1683) reads only the store afterwards, so it then compares the per-text path with itself. Re-ran a read-only probe counting subprocess.run calls over three texts (closed region, open region, plain): shipped wrap gave 0 single-awk fallbacks; STRIP_WRAP = '' gave 3 fallbacks and check_strip_parity()[0] True; the wrap without `print` gave 3 fallbacks and True. Introduced by this diff (the base has no extract_authored_set or check_strip_parity). Graded medium: the stripped bytes and so the verdicts stay right, and the arm still reds on the spec's named case (wrap kept, `g = 0` dropped); what is lost is only the one-process speed-up, with no standing gate red. The fix is sound: having the arm observe the batch path (a returned stored count, or counting awk starts in the arm) and hold only when all eight texts came from the one process makes both probes red; the one other caller (line 719) ignores the return value, none of the eight texts can hold the hex token, and the arm is already skipped under the identity strip, so nothing else breaks. | sound | fixture-passes-by-finding-nothing | class:fixture-passes-by-finding-nothing |
| 2 | correctness | tools/memory-tree/deviation_join.py@ba7b2224:498 | medium | - | refuted | Pre-existing and not reachable as claimed. read_population's first act is an unconditional `read_gen_strip()` (tools/memory-tree/deviation_join.py@ba7b2224:614 now, line 533 of the base file at d10208f4), documented as 'Its first act resolves the strip, before the view is read, so the CLI's armed join ... refuse an unresolved kit whatever the history holds (TOOL-dTrueNorth-12 S2)'. So an armed join with an unreadable strip raised Unmeasured (exit 2) at the base whatever the population held, and still raises at line 614 long before line 719 is reached. The claim that the pre-change code never touched the strip in that state is false. extract_authored_set has only two callers (line 719 inside read_population, and check_strip_parity with a non-empty set), so the finder's probe calling extract_authored_set([]) directly with a stubbed read_gen_strip exercises a path no caller takes. No verdict changes. The fix is unsound as a cure for the claimed consequence: reordering `todo` ahead of the strip read leaves the armed join exiting 2 at line 614 exactly as before, and that exit is the documented contract, so there is nothing to correct. | unsound | vacuous-any-over-an-empty-input | - |
| 3 | seams | tools/memory-tree/deviation_join.py@ba7b2224:1681 | medium | medium | confirmed | duplicate of id=1. Same defect at the same site: check_strip_parity (1681-1683) reads the store after extract_authored_set's silent per-text refill (538-541), so a dead batch path leaves it green. Re-ran this finding's own probe: with STRIP_WRAP = '$0 == dj_mark { g = 0; next } ' extract_authored_set over 3 texts made 3 single awk runs (0 with the shipped wrap) and check_strip_parity()[0] was True. Medium for the same reason: verdicts are unaffected and only the speed-up can regress unseen. The fix is the same as id=1's and sound for the same reasons: counting the fallback inside the arm and requiring every text to come from the one process reds this probe without touching the caller at line 719. | sound | - | class:fixture-passes-by-finding-nothing |
| 4 | seams | memory/builds/aHonedLegs/README.md:34 | low | low | confirmed | Observed at HEAD 4adfae3cb: memory/builds/aHonedLegs/README.md:32-34 still reads 'TOOL-aHonedLegs-5 ... MISSING, to be authored' and :40 'Nothing lands. Commits stay on branch/two-leg-speed-design-d51d7c', while the same file's generated table at :70 shows TOOL-aHonedLegs-5 CLOSED rev-1 2026-12-03 and build/2026-12-03-build-TOOL-aHonedLegs-5-1-acceptance-ledger.md exists. memory/DECISIONS.md:286 says 'two fixes are built on the branch and one is specced'; the design record's lines 124 and 161 say the shell half is 'specced and not built' and 'Its builder returned without a commit'. All of these files are added by this diff (README +109, DECISIONS +1, design record +167), so the stale state is introduced by the range, and the range is the cumulative diff landing on main. I found no record in the build folder or memory/LIVE.md of an owner instruction lifting 'Nothing lands'. Records only, no behaviour changes, hence low. Fix: editing the authored README lines and superseding the append-only row and the dated record with a new row or dated note cures the cited places; the recorded lifting instruction also covers the three specs' 'this build lands nothing' restatements (spec-3:57, spec-4:51, spec-5:47), so I see no instance left standing. | sound | - | class:amendment-leaves-its-other-half-standing |
| 5 | verification | tools/memory-tree/deviation_join.py@ba7b2224:1683 | medium | medium | confirmed | Read tools/memory-tree/deviation_join.py@ba7b2224:490-541 and :1658-1689. extract_authored_set stores the batch only when `len(cuts) == len(batch) and not lines` (:538), then runs `extract_authored(t)` for every text of todo (:540-541), so a batch that never cuts is silently replaced by one awk per text. check_strip_parity's predicate (:1683) is `single == batch and any(differs)` and reads no process count. I re-ran the evidence with my own read-only probe that counts subprocess.Popen around extract_authored and extract_authored_set over four texts (not the arm, no selftest): unmodified -> equal, set call 1 process; STRIP_WRAP = '$0 == dj_mark { g = 0; next } ' -> still equal, set call 5 processes (1 failed batch + 4 fallbacks); the spec's AC1 break '{ print; next }' -> not equal. So the arm separates a wrong reset from a right one but not the one-process batch from its fallback. Grep shows extract_authored_set has one call site (:719) and one arm; check_material strips lazily through extract_authored, so removing the :719 call also leaves output identical. The spec's S1 is 'Observed by AC1 and AC3', both byte-parity; AC5's process count is a one-time main-loop observation. The function and the arm are new in this diff. Consequence is a wall-time regression landing green with output still correct, so the effect is contained: medium. Fix: counting awk starts inside check_strip_parity cures the function-level case and the proposed '{ g = 0; next }' probe would red it (my count: fallback raises the starts), and the token-in-text and non-zero-exit drives are reachable as described; but the finding's own second instance, the call at :719 being dropped or bypassed in read_population, is not touched by an arm that only calls extract_authored_set directly, so one instance of the class stays green. | instance | observed-by-claim-no-arm-discharges | class:observed-by-claim-no-arm-discharges |
| 6 | verification | tools/memory-tree/routed_commits.py@2b6e96da:177 | medium | medium | confirmed | The diff adds GIT_SPAWN_LOCK and `with GIT_SPAWN_LOCK: GIT_SPAWNS[0] += 1` (tools/memory-tree/routed_commits.py@2b6e96da:163,177-178). The spec's S4 (spec-TOOL-aHonedLegs-3.md:38-40) says 'Observed by AC2'. AC2 (:201-204) is a one-off `python -c` probe that prints `r.GIT_SPAWNS[0] - n` and asks for the same count twice; its 'Red when' and the spec's 'New arm ... covers AC2' line (:233) are only about reversed answers. The standing arm check_pickaxe_parity (tools/memory-tree/deviation_join.py@ba7b2224:1692-1712) computes `held = serial == pooled and len(serial) >= 3 and None not in serial and len(set(serial)) >= 2`; grep for GIT_SPAWNS in deviation_join.py returns nothing, so no arm reads the counter around the pooled call. The counter does feed equality arms in routed_commits' self-test (:1128-1134 and the windows at :1239-1291, :1524-1526, :1597-1599), and run_check reaches the join's pooled read_row_commits (tools/memory-tree/deviation_join.py@ba7b2224:769) through check_deviation_join (:776-794), so a lost increment is on a path those arms count. Removing the lock leaves every arm's predicate unchanged. The effect is a possible rare miscount in a self-test counter, not in grading: contained, medium. Fix: read_row_commit starts exactly one git per call (:383), so requiring a delta of len(asks) for both the serial loop and the pooled call is a correct predicate and breaks no caller; the proposed no-op-lock plus read/yield/write probe reds it deterministically. I see no other unlocked increment of the counter (one site, :178). | sound | observed-by-claim-no-arm-discharges | class:observed-by-claim-no-arm-discharges |
| 7 | verification | tools/playbook/adopt-playbook.sh@434d77e8:239 | medium | medium | confirmed | Observed: `init_plant_rows` and `run_plant_rows` are new in this diff (absent at the base; tools/playbook/adopt-playbook.sh@434d77e8:225-262 at head). A grep of tools/ for `plant-probe`, `init_plant_rows` and `_pj` names only adopt-playbook.sh itself, and `git ls-files` holds no plant-probe.sh or stub.py. The unit's spec says the builder 'writes two files in the run's scratch folder and commits neither' (spec TOOL-aHonedLegs-5 line 135) and 'adds no arm' (line 203); the ledger's AC1 to AC4 are each 'the builder's reading at 7980fdfe5'. So the cap at 8 (line 229), the EXIT trap (line 231) and the missing-rc-grades-FAIL path (line 250-258) have no re-runnable check. The existing plant tables exercise pairing and order only, since they run through the runner with distinct expected lines; none shadows nproc, exits early or loses an rc file. The divide-by-zero is a hypothetical regression, not a present defect: line 229 maps every non-1-to-8 value to 1 or 8. Graded medium: no wrong result ships today, and the effect is contained to an unguarded self-test runner. Fix judged sound for the class: arms (a) to (c) are directly buildable by evaluating the two functions' text in a subshell, as the spec's harness did. Arm (d) cannot remove the `.rc` file between the function's own `wait` and its grading loop without a hook; it is reachable instead with a stub `PY_BIN` that kills its wrapping subshell so no rc is written, which holds the same behaviour. | sound | - | new:acceptance-probe-left-uncommitted |
| 8 | verification | tools/playbook/render_playbook.py@a4acbdbc:2648 | low | low | confirmed | Observed: `run_fixture_children` is new in this diff (no match at the base). At head tools/playbook/render_playbook.py holds its definition at 2642 and one call at 3350; the only `listed twice` / duplicate `ValueError` text in the file is the raise at 2648, and no arm of `run_selftest` calls the function with a repeated command. Spec TOOL-aHonedLegs-4 line 182 says the unit 'adds no arm', and the ledger's AC1 and AC2 are 'the builder's reading at 3b4af4e31'. Deleting lines 2646-2648 would leave the suite green, since the dict comprehension at 2650 would silently collapse two equal keys to one child. Today's call builds no duplicate (the selftest would otherwise raise), so the unchecked branch is unreachable now and the effect is contained: low. Fix judged sound: the duplicate check runs before the pool is built, so a `check_arm` holding on `ValueError` starts no child and costs nothing, and the seen-red named (delete the count check) does red it; the order probe adds a second direct hold on the list-order contract with no caller affected. | sound | - | new:acceptance-probe-left-uncommitted |
| 9 | verification | tools/memory-tree/routed_commits.py@2b6e96da:100 | low | low | confirmed | Observed: both sentences stand at head, tools/memory-tree/routed_commits.py@2b6e96da:100 and :785 ('armed, its spawns grow with the chain-build specs' revisions'). The text is unchanged from the base (lines 100 and 781 there), but the diff is what made it stale, so it is in scope: at the base the join started one awk per revision text, and this diff's `extract_authored_set` (tools/memory-tree/deviation_join.py@ba7b2224:490-508) strips the whole set through ONE awk process, leaving the growing spawns as one `git log -S` per ledger line and rescope row. The diff reworded the README row to say so and edited routed_commits.py (the spawn lock) without touching either docstring; spec TOOL-aHonedLegs-3 AC6 greps the README alone. Comment only, no effect on a verdict or an exit: low. Fix judged instance: it rewords the two cited docstrings but leaves a third account of the same behaviour standing, the COST paragraph of tools/memory-tree/deviation_join.py@ba7b2224:105-109 ('one strip per revision past a pass or a pin ... it grows with the chain-build specs' revisions'), which the diff did not touch and which the proposed `spawns grow with` grep does not match. | instance | amendment-leaves-its-other-half-standing | class:amendment-leaves-its-other-half-standing |
| 10 | intent | tools/memory-tree/README.md:26 | medium | medium | confirmed | Read tools/memory-tree/README.md:26 at the tip: the row says "armed, it starts one awk process for every revision text it strips, and one `git log -S` for each ledger line and each rescope row". Set beside the per-item `git log -S` clause this reads as one awk per text. The code does the opposite: deviation_join.py extract_authored_set (line 490) feeds every text not in the store to ONE awk process and falls back to a per-text process only for a text holding the token or when the output does not cut into one segment per text. The base row said "its spawns grow with the chain-build specs' revisions", so the diff introduced this sentence. `grep -c "one awk process" tools/memory-tree/README.md` prints 1, so AC6 (spec TOOL-aHonedLegs-3 line 225) is green on wording that still tells the reader awk spawns grow with the texts, which is AC6's own red case. No behaviour is affected; the effect is a misleading kit README row, so medium. | sound | - | class:criterion-asserts-what-its-own-command-cannot-show |
| 11 | intent | memory/builds/aHonedLegs/build/2026-12-02-build-TOOL-aHonedLegs-3-2-two-leg-design.md:42 | medium | medium | confirmed | The design record line 42 says "a text containing the sentinel, or awk state leaking across texts; the parity arm plants both". check_strip_parity (tools/memory-tree/deviation_join.py@ba7b2224:1658) holds eight fixed texts; the token is drawn per call by secrets.token_hex(16) at line 501, and grep finds no patch of `secrets` or `token_hex` anywhere in the arm or in routed_commits.py, so no text can hold it. Only the state leak (texts three and four) is planted. The arm's NOT CHECKED sentence names only a state beside `g`. So the `token not in t` filter and the `len(cuts) == len(batch) and not lines` branch have no check, and the record claims one. One part of the claimed impact is overstated: with the filter dropped, a text holding the token line yields one extra cut, the count mismatches, nothing is stored and every text is stripped singly, so the result stays correct and only the batch saving is lost; I saw no path to a mis-stored segment. The false statement in the record and the unchecked branches stand. Fix judged unsound because its first option cannot meet its own red condition: with a fixed token and a text holding it on its own line, removing the filter trips the segment-count fallback and `single == batch` still holds, so the arm stays green. | unsound | - | class:observed-by-claim-no-arm-discharges |
| 12 | intent | tools/playbook/adopt-playbook.sh@434d77e8:244 | medium | - | refuted | The facts hold but no path reaches them. I reproduced both edges in a throwaway copy of the loop line: a row opening with a space and no third argument starts with `--fixture` alone, and `none --flag` under control plant `none` drops its flags. Reading the callers at adopt-playbook.sh lines 286, 352, 467, 488, 523 and 610: only the layers table passes a control plant, its only `none` row is `none` alone (line 287), and every row of the unquoted `<<PLANTS` tables opens with a literal word (`none $_tk\|...`), which I probed and it keeps `--plant none`. The finder's own probe says the same. Both wrong results need a future table edit, and a row started without its plant would most likely fail its own expected output and red. The spec-against-code difference is disclosed: the acceptance ledger (2026-12-03-build-TOOL-aHonedLegs-5-1-acceptance-ledger.md line 22) records that the control row is matched on the first word, the one reading that passes AC2, whose control row is `p0 0`; the function comment at lines 234-236 states "plant word" and matches the code. Not reachable on the tree as landed. The fix on its own terms is sound: the `[ -z "${3:-}" ] \|\|` guard closes the empty-word match, and either whole-field comparison or a spec and comment revision settles the flags case. | sound | - | - |
| 13 | intent | tools/playbook/adopt-playbook.sh@434d77e8:281 | low | low | confirmed | Observed at tools/playbook/adopt-playbook.sh@434d77e8:280-282 that the layer block's comment still gives the row shape as `<plant>\|<exit>\|<a line it must print>`, while the table at line 286 is now fed to run_plant_rows, whose reader at line 241 is `IFS='\|' read -r _tp _trc _twant _tnot` and whose line 257 fails a row that prints the fourth field. At the base the layer table had its own loop, `while IFS='\|' read -r _lp _lrc _lwant` (base line 239), where the last variable took the rest of the line, so the diff introduced the changed handling of a `\|` inside an expected line. All 23 current rows hold three fields, so nothing fails today; the effect is a stale comment plus a latent, loud failure for a future row. The function's own header at line 234 does document the four-field shape. Fix: the layer table was the only three-field reader at the base (the other base reader, line 313, already read four fields), and no other block comment states a row shape, so correcting this one comment covers the class. | sound | a-folded-field-leaves-its-row-shape-docs-behind | class:a-folded-field-leaves-its-row-shape-docs-behind |
| 14 | intent | memory/builds/aHonedLegs/build/2026-12-02-build-TOOL-aHonedLegs-3-2-two-leg-design.md:124 | low | - | refuted | Not a defect under the tree's own rules. The cited text is present as quoted (design record lines 93, 124, 161; memory/DECISIONS.md line 286), but both are dated records of a moment that were accurate when written: commit 0e7b1a1ae wrote them on 2026-12-02 23:22, before the owner resolved F1 (6a3f75936, 00:31 on 12-03) and before the unit was built (7980fdfe5, 00:51). The record's opening scopes every reading to 2026-12-02, and the DECISIONS row is dated `agent, 2026-12-02`. memory/HYGIENE.md states that a record of a moment or an append-only file is not a claim about now, and DECISIONS.md is the append-only log. The present state is carried where the tree keeps it: memory/builds/aHonedLegs/README.md line 70 lists TOOL-aHonedLegs-5 as CLOSED 2026-12-03, and the 2026-12-03 acceptance ledger holds AC6 (2463.8 s to 612.6 s) and the F1 resolution. The finder also graded it low with no effect on behaviour. Fix: its superseding-note arm would be harmless and consistent with the append-only convention. | sound | - | - |
| 15 | intent | tools/playbook/render_playbook.py@a4acbdbc:3245 | low | low | confirmed | Observed in the range diff of tools/playbook/render_playbook.py (hunk at 3239): the removed line is `(['add'], 0, ['state fixture.alpha · unchanged', ...` and the added line is `(['add'], 0,['state fixture.alpha · unchanged', ...`, so the space after the comma was dropped when the loop literal became `row_plants = [`. The TOOL-aHonedLegs-4 spec line 36 says `No change to any plant row, expected exit or needle`, and commit 3b4af4e31's message says the plant rows are unchanged. The tuple's value is identical, so the effect is cosmetic only: an unasked whitespace edit inside a table the unit holds fixed. Fix: restoring the space returns the line to its base text; it is the only such row edit visible in the hunk. | sound | - | new:unasked-edit-inside-a-held-fixed-table |
