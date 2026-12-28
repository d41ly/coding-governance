**Serves:** diff-review TOOL-aHonedEdge-10 TOOL-aHonedEdge-11 TOOL-aHonedEdge-12
**Caused-by:** TOOL-aHonedEdge-10

# aHonedEdge: Tier-2 diff review of the fold of round 1, round 2

Tier-2 · 2026-12-28 · adversarial fan, full: 5 finder lenses (`gov-reviewer`), 5 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). The range holds three units that repair round 1's fifteen items. TOOL-aHonedEdge-10 repairs B1 and H6. TOOL-aHonedEdge-11 repairs H1 to H5 and M3. TOOL-aHonedEdge-12 repairs H7 to H9, M1, M2, M4 and M5. Every line ref in the items is pinned to its blob at the reviewed sha `71c21a7d`. The refs in the appendix are the finders' own.

**Reviewed range:** `8f3fbd1e3690323aba9c30ff0f607fcdd3d92ea3...71c21a7de2b559e03e8318843f7721e67bc08c18`. **ROUND 2.**

## Verdict: CLEAN WITH FIXES

No confirmed finding is a blocker. The 14 confirmed findings make 10 items: 1 HIGH, 8 MEDIUM and 1 LOW.

- **H1 is the one way left to a wrong `proven`.** Round 1's H3 is cured only where a number itself changes. A gate's limit can still be loosened with values that the file already holds.
- **M1 and M2 refuse good work.** Dead code in a gate file can never be proven, and a leg that only imports a gate file can veto a complete proof.
- **M3 makes the record false.** `settle --drop` after `settle --apply` writes that a batch was dropped although it is staged or on the branch.
- **M4 to M8 are missing arms.** The code they name is correct today, and each could break with the suite green.
- **L1 is a wrong reason in a report.** It changes no verdict.

Nine of round 1's fifteen items have no confirmed finding against their repair: B1, H2, H5, H7, H8, H9, M2, M4 and M5.

No finding says that `settle`, `--apply` or `--drop` loses work. No finding says that the driver's change alters a build that owes no step.

## Review shape

Intensity full, raw 15, confirmed 14, refuted 0, merged 1, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 4 | 3 | 0 | 1 | 0 | 0 | 1.00 |
| seams | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 5 | 5 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 10 items, 0 BLOCKER, 1 HIGH, 8 MEDIUM, 1 LOW.
Adjudicated tally by raw confirmed finding: 14 findings, 0 blocker, 3 high (ids 1, 7, 13), 10 medium (ids 2, 3, 4, 6, 8, 9, 10, 11, 12, 14), 1 low (id 15).
Every finding keeps its binding grade. An item takes the highest grade among its findings.
One raw finding is a duplicate counted as merged: 5 of finding 6 (in M3).
No refuted finding was shown, so no twin is flagged.

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 5/5 returned, 0 DIED.
- Demotions and discards: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 1 duplicate refutation counted as a merged confirmation, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 5 judged sound (findings 8, 9, 10, 11 and 12), 4 judged UNSOUND (findings 2, 3, 6 and 14), 5 judged INSTANCE-ONLY (findings 1, 4, 7, 13 and 15, each curing the cited instance and leaving its class standing), 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 2 RE-GRADED by the skeptic (finding 6 from high to medium, finding 7 from medium to high).
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none were supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: no spec was supplied; `context` was the caller's statement.
- Checklist: 81 items acquired by the harness from `--for-diff 8f3fbd1e3690323aba9c30ff0f607fcdd3d92ea3..71c21a7de2b559e03e8318843f7721e67bc08c18`, each assigned to exactly one of 5 lenses: security 17, correctness 16, seams 16, verification 16, intent 16.
- By design: 1 invariant from the checklist's by-design block.
- Refuted findings shown: 0. Same-address pairs shown: 0.
- Dispositions: unclassed is refuse; 81 class slugs were handed as this run's checklist, and 261 leg names were read from `tools/gate-legs.json`.

No lens or skeptic batch died and no finding is outstanding.

This synthesis ran no gate, no self-test, no grading and no probe. It read the cited code at the reviewed sha. The probe results in the items are the finders' and the skeptics'.

## Notes for the fold

- **H1, M1, M2 and L1 all change what `prove.py` answers.** The trial's kept commits are being graded again with the proof as it stands at this head. H1's fix can turn a kept commit into `does-not-apply`. M1's and M2's can turn an `unproven` one into a proven one.
- **M2, M4 and L1 meet in one place**, the loop over reaching legs in `run_steps`. Fold them together, or M4's arm will be written against words that L1 changes.
- **M3 and M6 both touch the landing step** and share the arm `check_applies`.
- **The left-shift home is the existing leg `improve selftest`.** It is held and waits for the owner's typed opt-in, so an arm there protects nothing on the ordinary bar.

## Items

### H1 (HIGH, findings 1, 4, 7 and 13): a gate's limit can still be loosened with values the file already holds

**Where:**

- `tools/improve/prove.py@4fbe70c2:532`: the values bound to a target are compared as an unordered set, and a target whose values hold no literal and no collection is skipped.
- `tools/improve/prove.py@4fbe70c2:541`: every other number is compared by how often it occurs in the file.
- `tools/improve/prove.py@4fbe70c2:32`: the list of what is not seen in a gate file's constants.
- `help/improve.md@0b85101b:155`: "A commit that changes a limit, a list or a pattern of a check reads `does-not-apply`".
- `tools/improve/README.md@b9872b2a:56`: the same promise, for each target "whose values differ".

**What is wrong:** `scan_constant` was added to refuse a commit that changes a limit or an exemption list of a gate file. It asks which values occur and how often. It does not ask where a value stands or which name a rule uses. The finders and skeptics called it on these edits, and each gave `None`, which means "no constant changed":

- `LIMIT = HARD` becomes `LIMIT = SOFT`, with both constants already in the file; the same for an exemption list.
- `return n > LIMIT_A` becomes `return n > LIMIT_B`.
- `n > 3 or m > 200` becomes `n > 200 or m > 3`.
- `X = 3` then `X = 9` changes places, or the two values of an `if` and its `else` do.
- `from lim import CAP as LIMIT` becomes `from lim import SOFT as LIMIT`.

The control, one number changed to another, was seen.

**Consequence:** A commit that loosens a gate this way goes on to grading. The few altered trees catch it only if one of them falls between the two limits. The planted red can come from another rule on a tree where the changed line ran. With one code line saved, the commit reads `proven-smaller`, and under the default `improve.gates=auto` the weaker gate lands with no owner turn. No list of limits names these edits, and both pages promise the opposite. The path is narrow, so this is no blocker.

Finding 4 keeps its binding grade, medium. The item is high through findings 1, 7 and 13.

**Fix:** All four finders' proposals were judged INSTANCE-ONLY: each cures its own cited edits and leaves the class standing. The skeptics' class-level fixes agree, and together they are:

1. **Outside functions**, compare the values of each target as a sequence in source order, with repeats. Count a rebinding to another name or attribute, and a changed import source of a kept alias, as a changed constant.
2. **Inside each function**, keyed by its qualified name, compare the ordered sequence of numbers together with every loaded name or attribute that resolves to a module-level, class-level or imported binding. Do this wherever the operand stands: comparison, call argument, keyword, default, return or assignment. Key each one by its role and leave local names out of the key.
3. **Keep two exemptions:** a 0 or a 1 that only comes or only goes, and a use that only goes.
4. **Report the first position that differs**, with `itertools.zip_longest`, since a changed order leaves no value that is missing on one side.
5. **State what remains unseen** in the module head, the README and `help/improve.md`, and narrow line 155 of the help page to match.

**Left-shift gate suggestion:** Extend the table of `scan_constant` cases at `tools/improve/selftest.py@f775bcea:1217`, under the leg `improve selftest`. Add every pair above, two named limits exchanged between two comparisons, `lim.CAP` to `lim.SOFT` inside a function, a constant swapped in a call argument, one swapped through a local assignment, and two values exchanged inside one function. Each has to give `None` before the fix.

**Disposition:** `new:values-compared-without-their-place` for all four findings. The class: a change detector compares values as a set or a count, so exchanging two of them, or pointing a rule at another one, reads as no change.

### M1 (MEDIUM, findings 2 and 14): removing dead code from a gate file can never be proven

**Where:**

- `tools/improve/prove.py@4fbe70c2:909`: `derive_red_fault` wants every changed old code line to have run on the one red tree.
- `tools/improve/prove.py@4fbe70c2:1297`: `changed_lines` hands it all of those lines.
- `tools/improve/prove.py@4fbe70c2:1145`: `measure_reach` excuses the lines of an unused definition through `check_unnamed`, and only there.

**What is wrong:** Two rules judge the same line and disagree. The reach rule lets the lines of a removed, unused definition go without a run. The planted-red rule asks that those same lines ran, and the body of an unused definition runs on no tree. So the walk never finds a planted red. A commit that changes both the pass branch and the finding branch of a gate has the same end, because one tree does not run both.

**Consequence:** Every such commit reads `unproven: no planted red`, after all twelve altered trees were tried for each command. Unused definitions are the first thing the improver is asked for. The new closure marks most of this repository's gradable code files as gate files, so the case is ordinary. Before this range any failing exit counted as the red, so these repairs brought the refusal in. It refuses good work and lets nothing wrong through. `help/improve.md@0b85101b:152` gives another cause for the message, and no page says that such a commit cannot be proven.

**Fix:** Both finders' proposals were REJECTED. Finding 2's would let a red of an earlier rule stand for the changed one. Finding 14's would also let off a live helper that the commit inlined in a looser form. This is the skeptics' corrected fix:

1. Before the search for a planted red, leave out an old line only where two things hold. `check_unnamed` excuses its outermost definition. That definition was already dead at the parent: its name stands nowhere in the old tree outside itself, and no line of its body ran in the old readings.
2. Where other old lines remain, keep the rule that all of them ran on the one red tree.
3. Where all were left out as dead, ask for a tree that meets the other conditions: exit 1, a file that is not gone or halved, and output that differs from the run without the file. Keep `the commit changes no old line of it` for a commit that truly changes none.
4. Say in the module head, the README and `help/improve.md` that a commit which changes both the pass branch and the finding branch of a gate cannot be proven and has to be split.

The correction given for finding 2 leaves out whatever `check_unnamed` excuses. Step 1 takes finding 14's narrower condition, because `check_unnamed` asks only whether the name is gone from the new tree.

**Left-shift gate suggestion:** Three plants under `improve selftest`: an unused definition removed from a gate file, wanted `proven-smaller`; a live helper inlined with a looser rule, which must not be proven; and the plant `a red of another rule` with one more edit to an earlier line that runs on that tree, wanted `unproven`.

**Disposition:** `class:two-guards-one-question-two-answers` for both findings.

### M2 (MEDIUM, finding 3): a leg that only imports a gate file can veto a complete proof

**Where:**

- `tools/improve/prove.py@4fbe70c2:1279`: a leg becomes a grading command as soon as it ran any line of the gate file.
- `tools/improve/prove.py@4fbe70c2:1320`: one command that moved fewer than two altered trees settles the whole commit `unproven`.

**What is wrong:** Importing a module already runs its `def` lines. So a leg that imports the gate file and calls nothing in it becomes one of its commands, and is held to the same bar as the file's own command. It also fills one of the two places for reaching legs.

**Consequence:** Suppose the file's own `--check` moves two trees and gives a planted red. If a near leg imports the file and its output ignores the altered data, the commit still reads `unproven: <leg> · 0 of 12 altered trees changed the old output`. A later leg that does run the changed lines may be left out because the place is taken. The spec says that such a leg is graded like the others, and neither it nor the pages say that the leg can veto. It refuses good work and proves nothing wrong.

**Fix:** The finder's proposal was REJECTED, because it chooses legs by whether they ran the changed line on the unaltered tree. A changed line in the finding branch never runs there, so the right leg would be turned away. This is the skeptic's corrected fix:

1. Keep the lines, and not only the file names, in `read_run_files`.
2. Rank the reaching legs by whether they ran a line in the body of the innermost definition that holds a changed old line. Where no leg did, or the change is in the module's own body, fall back to the legs that ran any line of the file.
3. Compare every chosen leg on both sides, so a difference still settles `behaviour-changed`.
4. Where a reaching leg moves too few trees, record it in `passed_over` and `owed`, do not count its place as taken, and settle `unproven` only where no command of that file meets the bar.

**Left-shift gate suggestion:** Two plants under `improve selftest`: a leg that only imports the module beside a sufficient command of its own, wanted proven; and one whose changed line stands in the finding branch of an imported module.

**Disposition:** `new:added-witness-vetoes-a-sufficient-one`. The class: a second witness is added to strengthen a proof and is held to the full bar, so one that shows too little overrides one that shows enough.

### M3 (MEDIUM, finding 6): a drop after an apply records a batch as dropped that is staged or on the branch

**Where:**

- `tools/improve/improve.py@df15d0ea:928`: the batch's row is overwritten with `dropped: <why>` for every unit that is not CLOSED.
- `tools/improve/improve.py@df15d0ea:926`: the only refusal, which needs every unit ended and one of them CLOSED.
- `tools/improve/improve.py@df15d0ea:517`: the printed steps put CLOSED in the next records commit, after the batch's own.
- `tools/improve/README.md@b9872b2a:179`: "each batch that did not land says why".

**What is wrong:** Round 1's M1 was repaired for one order, drop and then apply. In the other order `run_drop` reads the statuses of the specs alone. It looks at neither the index nor the branch, while `run_apply` checks both. Two states reach it:

- **The batch is staged and not committed.** The drop retires the unit and leaves the batch in the index. The printed steps then hold only the retire line.
- **The batch is committed and its spec is not CLOSED yet.** Every landing passes through this state.

**Consequence:** In the first state the next records commit carries the dropped batch onto the branch under `Pass: none`. In the second the record says that a landed batch was dropped, its unit reads WONTDO, and `owed` answers done. The closing review is then told that code on the branch is not there. The code was graded as proven and no work is lost, so the effect is a false record.

**Fix:** The finder's proposal was REJECTED. It would refuse for ever once a batch's commit was made, even after the user reverted that commit as the refusal asks. This is the skeptic's corrected fix. Before `run_drop` writes anything, check each batch of the record whose unit is not CLOSED:

1. If the index holds any of its files, refuse and name both ways out: commit it, or `git restore --staged --worktree` those files.
2. Among the commits since the record's start, find the latest whose patch id over the batch's files equals the recorded one, either forward (landed) or as its reverse by `git show -R` (reverted). Refuse only where the latest match is the forward one, with `its batch has landed: set its spec to CLOSED, or revert its commit`.

This needs no clone and no state file, so a drop still works without them.

**Left-shift gate suggestion:** Four arms in `check_applies` under `improve selftest`: apply then drop, refused; apply, commit, drop, refused; apply, commit, revert, drop, which must succeed; and a landed ordinary batch set to CLOSED with the gate batch dropped, which must succeed. Each refusal leaves the record as it was.

**Disposition:** `class:invariant-held-on-one-admission-path`.

### M4 (MEDIUM, finding 8): no arm holds the two caps on reaching legs

**Where:** `tools/improve/prove.py@4fbe70c2:1276`, the test of `reaching_legs` (2) and `legs_asked` (12); and `:1283`, the entry `it runs no line of <path>`.

**What is wrong:** In the self-test every gate module has at most one reaching Python leg, and that leg runs it. So the cap test, the passed-over entry and the case of a leg that fails or changes the copy are never exercised.

**Consequence:** The caps are all that keeps the grading of a gate file from running every leg that reaches it. The skeptic counted 279 gradable Python gate files here, 266 of them with more than twelve reaching legs and at most 85. If the count or the test were lost, one grading would run up to 85 legs, PINNED at `71c21a7de2`, with every arm green. The code is correct today.

**Fix** (the finder's, judged SOUND): Add a gate module to the fixture that at least four repo legs import, one of which runs no line of it. Assert that exactly two become commands, that the third stands in `passed_over` as `it runs no line of`, and that `owed` reads `legs: N more reach`. Set `PARAMS["legs_asked"]` to 1 for one grading and assert that only one leg was asked. The leg that runs no line has to sort before the second one taken.

**Left-shift gate suggestion:** That arm, under `improve selftest`, seen red with the cap test removed.

**Disposition:** `class:refusal-branch-with-no-arm`.

### M5 (MEDIUM, finding 9): no arm times a command that prints its own duration

**Where:** `tools/improve/prove.py@4fbe70c2:1192`, the third argument of `scan_difference` in `measure_speed`.

**What is wrong:** Since the repair of round 1's H6, a printed duration counts as output unless the old runs showed it to vary. A timed run therefore repeats itself only because `kept["clocks"]` is passed here. The only plants that reach timing run `wait.py`, which prints no duration. The one that prints a clock, `stamp.py`, claims `size` and is never timed.

**Consequence:** If the argument were dropped or passed wrongly, every speed claim on a command that prints its own time would read `behaviour-changed`, with every arm green. The code is correct today.

**Fix** (the finder's, judged SOUND): Add a plant over `stamp.py` with the shorter edit and `Claims: speed`, or call `measure_speed` on that bench with a fixed clock. Assert that it is timed and does not read `behaviour-changed`.

**Left-shift gate suggestion:** That plant, under `improve selftest`, seen red with the third argument removed.

**Disposition:** `new:rule-driven-below-its-call-site`. The class: an arm drives a rule directly with the right argument, and none drives the caller that has to pass it, so the caller can lose the argument with every arm green. M8 is the second instance.

### M6 (MEDIUM, finding 10): no arm reaches the refusal of a batch whose unit has no readable spec

**Where:** `tools/improve/improve.py@df15d0ea:864`, the `"no spec"` half of the test.

**What is wrong:** `check_applies` deletes a spec, or makes its status unreadable, only just before a drop. The drop takes the unit out of the record, so the later apply is refused by an earlier line and never comes to this one.

**Consequence:** S5 of `memory/builds/aHonedEdge/spec/2026-12-28-spec-TOOL-aHonedEdge-12.md@723cab49:40` promises that a batch is staged only where its unit's spec is readable and open. Without this half, `--apply` would stage a batch for a unit that can never read CLOSED, so the step would stay owed after its code landed. Every arm would stay green. The code is correct today.

**Fix** (the finder's, judged SOUND): In `check_applies`, over a settled case `two` with no drop, delete the unit's spec, call `check_refused` with the words `reads no spec`, and put the spec back. Repeat with the unreadable status line.

**Left-shift gate suggestion:** That arm, under `improve selftest`, seen red with `"no spec"` taken out of the tuple.

**Disposition:** `class:refusal-branch-with-no-arm`.

### M7 (MEDIUM, finding 11): the arm on grading order never builds the state it is about

**Where:** `tools/improve/selftest.py@f775bcea:1177`, the arm `a planted red does not depend on the plants graded before`.

**What is wrong:** Kept readings are stored per command. The plant graded first runs `check_calm.py` and the red plant runs `check_rows.py`. So the red plant finds no kept reading, on the used bench as on the fresh one, and the arm compares two fresh walks.

**Consequence:** AC2 of TOOL-aHonedEdge-11 rests on this arm for the case that a kept side carries the red of another commit. `settle` grades several commits of one gate on one bench. If verdicts came to depend on their order, this arm would still be green. The code does not depend on the order today.

**Fix** (the finder's, judged SOUND): On `benches[0]`, grade first another commit of `check_rows.py` whose changed line needs a longer walk or never finds a red. Then grade `a gate that goes red` and compare it with the fresh bench. Assert that the first plant tried more trees than the fresh walk, by the length of `tried` in its kept reading.

**Left-shift gate suggestion:** That arm, under `improve selftest`, seen red with `read_old_side` building `trees` from all of `kept["tried"]`.

**Disposition:** `class:fixture-passes-by-finding-nothing`.

### M8 (MEDIUM, finding 12): no arm shows that the grader passes the memory root it reads

**Where:**

- `tools/improve/prove.py@4fbe70c2:1239` and `:1344`: `measure_commit` reads the memory root at the parent and passes it to `check_judging_file`.
- `tools/improve/prove.py@4fbe70c2:94`: the rows of `JUDGE_NOTHING`.
- `tools/improve/selftest.py@f775bcea:1213`: the direct arm, which passes `docs/memory` by hand.

**What is wrong:** The grader's half of the repair of round 1's M3 is unchecked. The direct arm never goes through `measure_commit`, and the range `another memory root` goes through `measure.py`, which reads the root by itself. No plant edits a path that a `JUDGE_NOTHING` row lets off, and no arm at all covers the second row, for data files under a build's own `build/` folder.

**Consequence:** If the argument were dropped, a repository with another memory root could prove no improvement that carries its regenerated map. A file under a plain `memory/map/generated/` there would be let off as judging nothing. Every arm would stay green. The code is correct today.

**Fix** (the finder's, judged SOUND): Add a graded commit on the `another memory root` parent that shortens a script and edits `docs/memory/map/generated/x.json`, and assert that its reason is not `it edits a file that judges it`. Add a twin that edits `memory/map/generated/x.json` there, and assert that it is. Add a direct assertion for the second row, with a near miss such as a `.tsv` outside `build/`.

**Left-shift gate suggestion:** Those arms, under `improve selftest`, seen red with the `memory` argument removed and again with the second row broken.

**Disposition:** `new:rule-driven-below-its-call-site`, the class M5 names.

### L1 (LOW, finding 15): a leg that failed is reported as one that does not use the file

**Where:**

- `tools/improve/prove.py@4fbe70c2:839`: `read_run_files` returns an empty set for a leg that failed, ran past the limit or changed the copy.
- `tools/improve/prove.py@4fbe70c2:1283`: the caller writes `it runs no line of <path>` for all of them.
- `tools/improve/README.md@b9872b2a:113`: the same wrong reason.

**What is wrong:** The caller cannot tell a leg that did not qualify from one that really ran none of the file.

**Consequence:** `passed_over` states something false. Where the file has no command of its own, the verdict reads `no command exercises <path>` although a leg does exercise it and only failed. The author then looks for a missing command and not for the failing leg. The verdict is `unproven` either way.

**Fix:** The finder's proposal was judged INSTANCE-ONLY: it corrects `passed_over` alone and leaves the reason a person reads. This is the skeptic's class-level fix:

1. Return the files together with a reason: `exit code n`, `it ran past n s` or `it leaves the copy changed`. Put it in `passed_over`, and keep `it runs no line of` for a run that qualified.
2. Where a file is left with no command and one of its asked legs did not qualify, let the verdict's reason at line 1288 name that leg and its reason.
3. Correct the `passed_over` row of the README to match.

**Left-shift gate suggestion:** One arm under `improve selftest` with a reaching leg that exits 1, asserting its reason in `passed_over` and in the verdict line.

**Disposition:** `class:swallowed-delegate-reads-as-clean`.

review-shape kind=diff-review round=2 intensity=full at=synth raw=15 confirmed=14 refuted=0 merged=1 unverified=0 blocker=0 high=3 medium=10 low=1 agents=11 out-tokens=109945 trigger=owed shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=17 count=3 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/improve/prove.py@4fbe70c2:532 | high | high | confirmed | I called scan_constant on all five pairs. Each returned None, and the control `L=5` to `L=6` returned (1, 1). The code explains it. A target whose old and new values hold neither a literal nor a collection is skipped, names used inside functions are never compared, and numbers are only counted per file. The stated limits in the module head and help/improve.md name texts, patterns, signs, turned comparisons and a lone 0 or 1. They do not name a rebinding or an exchange. help/improve.md says flatly that a commit that changes a limit or a list of a check reads does-not-apply. The equality runs still have to miss the loosening on at most 12 small alterations, so the path is narrow, which makes it high and not blocker. The fix cures the five cited pairs but not the class. Exchanging two named limits between two comparisons (`n > A or m > B` to `n > B or m > A`) keeps the multiset of uses in (b) unchanged. An imported limit or an attribute (`lim.CAP` to `lim.SOFT`) used inside a function is not a module-level name bound to a literal, so (b) misses it too. | instance | - | new:values-compared-without-their-place |
| 2 | correctness | tools/improve/prove.py@4fbe70c2:909 | medium | medium | confirmed | I re-ran derive_red_fault on a tree with exit 1. A dead definition's lines gave 'a changed line did not run'. One line of the finding branch with one of the pass branch gave the same words. The finding line alone gave None. measure_commit hands every changed old code line to read_old_side, with no exclusion for what check_unnamed excuses. So the excuse in measure_reach can never lead to a proven verdict for a gate file. At the base, check_planted_red asked only for a non-zero exit, so this diff introduced it. read_gates at the head marks 297 .py files by my probe, so the case is ordinary. The README states the one-tree condition, but no page says that removing an unused definition from a gate file can never be proven, and the README section on removed definitions suggests it can. The effect is a false refusal and wasted runs, so medium. The fix is unsound in its second half. With coverage by the union and only one changed line on the red tree, a commit that also edits an early setup line passes on a red of an earlier rule. The loosened later rule then ran only on the unaltered tree, where it does not fire. That opens H1 again, the case behind the plant 'a red of another rule'. | unsound | two-guards-one-question-two-answers | class:two-guards-one-question-two-answers |
| 3 | correctness | tools/improve/prove.py@4fbe70c2:1279 | medium | medium | confirmed | read_run_files returns the set of files the leg ran any line of, and an import runs a module's `def` lines, so `path in read_run_files(...)` holds for a leg that only imports it. The leg is then appended to `own`. In the loop over candidates[path], any one command with moved < trees_moved, or fewer than three trees, sets settled['unproven'] for the whole commit, whatever the file's own command proved. A slot of reaching_legs is also spent on it. At the base only the file's own legs and its --check were commands, so this diff made it reachable. The spec says such a leg is 'graded like the others', but neither it nor the pages state that the leg can veto a complete proof. The result is a false refusal of an ordinary improvement and no false proof, so medium. The fix is unsound in how it chooses legs. read_run_files runs on the unaltered tree, where the gate passes, so a changed line in the finding branch never runs there. A leg that reaches it on an altered tree would be turned away, and an imported module without a command of its own would read 'no command exercises'. | unsound | - | new:added-witness-vetoes-a-sufficient-one |
| 4 | correctness | tools/improve/prove.py@4fbe70c2:532 | medium | medium | confirmed | I re-ran the probe with scan_constant from tools/improve/prove.py, which is unchanged since 71c21a7de2. `n > LIMIT` changed to `n > HUGE` gives None. `a>5 and b>900` changed to `a>900 and b>5` gives None. The control, 900 changed to 901, gives (2, 2). The code explains it: inside a function only numeric literals are counted, as a multiset over the whole file, and Name operands are never compared. Neither form is a stated limit. The module head, the help page and spec 11 list a text or pattern in a function, a changed sign, a comparison turned round and a lone 0 or 1. help/improve.md:155 promises that a commit changing a limit of a check reads does-not-apply. The effect is contained: both constants must stay in the file, the changed line must still give a matching planted red, no altered tree may fall between the two limits, and the commit must also show a gain. The fix looks at comparison nodes only. The same swap in `range(LIMIT)`, `min(n, LIMIT)`, a call argument, a default value, or a local alias that is compared later would still pass. | instance | - | new:values-compared-without-their-place |
| 5 | correctness | tools/improve/improve.py@df15d0ea:929 | medium | - | refuted | duplicate of id=6. It is the same defect at the same write in run_drop: a batch whose unit is not CLOSED is recorded as dropped although it is committed or staged. The claim itself holds and is confirmed under id 6. | sound | - | - |
| 6 | seams | tools/improve/improve.py@df15d0ea:928 | high | medium | confirmed | I read run_drop at 71c21a7de2:914-937. It decides by spec status alone, with no `diff --cached`, no HEAD blob comparison and no patch id check. Its only refusal needs every unit in DONE with one CLOSED. render_steps prints `--apply, then commit` and then `set the status to CLOSED in the next records commit`, so a committed batch whose unit is not CLOSED is a normal intermediate state. A drop in that state calls write_batch_end with `dropped: <why>`, retires the spec to WONTDO, and derive_answer then says done. The batch-row overwrite is new in this diff; the base run_drop left the rows alone. It makes the README sentence `each batch that did not land says why` false. With a staged batch, the index is left as it is and only the retire line is printed. The selftest covers only drop then apply. The effect is contained: the code involved was graded as proven, no work is lost, and the damage is a false record and a retired unit. The proposed fix has a dead end. Its example test, a commit since the start with the recorded patch id, still matches after the user has reverted that commit as the refusal tells them to, so --drop would refuse forever and break `ends the step from any state`. The reused words also do not name the ordinary way out, setting the spec to CLOSED. | unsound | - | class:invariant-held-on-one-admission-path |
| 7 | seams | tools/improve/prove.py@4fbe70c2:532 | medium | high | confirmed | Re-run by importing prove.py: scan_constant returns None for `X = 3 / X = 9` against `X = 9 / X = 3`, and None for the if/else exchange, while `X = 9` to `X = 3` returns (1, 1). The code agrees: each target holds a dict keyed by value dump, `a.keys() == b.keys()` ignores order, and the later number count compares only how often each number occurs. The function is new in this diff. Neither the module head's limits nor the README names an exchange or a reorder. Nothing else catches it unless an altered tree lands between the two values, so a gate threshold can move and still read as proven. That is a wrong certification on a narrow path, since one name must be bound twice. On the fix: ordered sequences cure the module-level and class-level cases. The same exchange inside a function (`if s: lim = 3 else: lim = 9`, swapped) also returned None in my probe, because values in a function are only counted, and the fix leaves that open. | instance | - | new:values-compared-without-their-place |
| 8 | verification | tools/improve/prove.py@4fbe70c2:1276 | medium | medium | confirmed | The grep over selftest.py finds no `legs_asked`, `reaching_legs`, `runs no line` or `read_run_files`. In the fixture LEGS, the only gate module reached by a Python repo leg that is not its own command is rows_rule.py, through check_uses.py, and that leg runs it. rules.py is reached by a bash leg, which is skipped before the cap. So the cap test, the passed-over branch, and the failing or changed-copy branch of read_run_files are never exercised. My read-only probe with resolved prefixes gave the claimed figures: 279 gradable .py gate files, 266 over 2 reaching Python repo legs, 266 over 12, at most 85. The code is correct today, so the effect is a coverage gap over a cost bound that the spec states. The fix covers both caps and the branch, provided the leg that runs no line sorts before the second one taken. | sound | refusal-branch-with-no-arm | class:refusal-branch-with-no-arm |
| 9 | verification | tools/improve/prove.py@4fbe70c2:1192 | medium | medium | confirmed | measure_speed compares each timed run through `scan_difference(kept["runs"][0], run, kept["clocks"])`, and this diff made that third argument necessary. In selftest.py the only plants that reach timing are `faster` and `slower`, both over wait.py. Every stamp.py plant claims `size`, and the other plants that claim `speed` settle behaviour-changed before timing. The `clocks` checks at lines 1339-1343 call scan_difference directly and never go through measure_speed. If the argument were lost, stamp.py's `took {:.6f} s` line would differ on the first timed run and read behaviour-changed, with every present arm green. The code is correct today, so this is a contained coverage gap. The proposed plant takes the same path as the existing control `a status and a clock` and then gets timed, so it would go red without the argument. | sound | - | new:rule-driven-below-its-call-site |
| 10 | verification | tools/improve/improve.py@df15d0ea:864 | medium | medium | confirmed | The check at tools/improve/improve.py@df15d0ea:863-865 is new in this range; the base has no such status test in run_apply. Every check_refused call in check_applies uses a unit whose spec is readable and open, a WONTDO unit, or a unit already taken out of the record by run_drop. The spec-deleted and unreadable-status cases call run_drop first, so the later apply is refused by the earlier 'gives <unit> a batch' line. check_refusals covers only 'reads CLOSED'. No string 'reads no spec' stands in selftest.py. Taking "no spec" out of the tuple would leave every arm green, although spec S5 and row 2 of its table promise the refusal. The shipped code is correct, so this is a contained coverage gap. | sound | refusal-branch-with-no-arm | class:refusal-branch-with-no-arm |
| 11 | verification | tools/improve/selftest.py@f775bcea:1177 | medium | medium | confirmed | read_old_side keeps readings in bench['kept'][tuple(argv)]. The calm plant edits check_calm.py, whose only leg is check_calm.py. The red plant edits check_rows.py, whose only leg is check_rows.py. On benches[0] the red grading therefore starts with no kept entry, exactly as on benches[1], and both sides compare fresh walks. AC2 names 'a kept side carries the red of another commit' as its red condition, and that per-argv state is never built. No other arm compares it: the later read_old_side call on benches[1] only checks that a commit with no changed lines gives red False, and the shared-bench plants are checked by verdict. Only state global to the bench could turn the arm red. The code itself is order-independent today, so the effect is a check that does not exercise its rule. | sound | - | class:fixture-passes-by-finding-nothing |
| 12 | verification | tools/improve/prove.py@4fbe70c2:1239 | medium | medium | confirmed | measure_commit reads the root at tools/improve/prove.py@4fbe70c2:1239 and passes it at :1344. check_judging_file defaults memory to 'memory', and the plants' fixture has no .memory-tree.conf, so dropping the argument changes no plant. The only memory path a plant edits is memory/project/waivers.txt, which judges in either case. The direct arm at tools/improve/selftest.py@f775bcea:1213 passes 'docs/memory' by hand and covers only the map/generated row. The range 'another memory root' goes through measure_range, which has its own read of the root. Nothing in selftest.py exercises the builds/*/build/*.(tsv\|txt\|...) row. The grader's half of the M3 repair and the second JUDGE_NOTHING row are therefore unguarded, while the shipped code is correct. | sound | - | new:rule-driven-below-its-call-site |
| 13 | intent | tools/improve/prove.py@4fbe70c2:543 | high | high | confirmed | I read scan_constant (tools/improve/prove.py@4fbe70c2:488-553) and called it directly. Swapping 40 and 900 between two comparisons in a function, with one line saved, gives None. Pointing `x > LOW` at `HIGH` gives None. Reordering `m = 900; m = 5` gives None. The control, 5 changed to 6, gives (1, 1). The code compares the set of values bound per target and the count of each number per file, so position and the constant's name are never compared. The module head (lines 32-33) lists texts, truth values, patterns, signs, turned comparisons and a lone 0 or 1, and none of these three routes. help/improve.md says a commit that changes a limit of a check reads does-not-apply. The function is new in this diff, as the repair of H3, so this is an incomplete cure and no duplicate. The remaining defence is the few altered trees, which only catch the loosening if one falls between the two limits, so the path to a false proven is real but narrow. The fix covers the three cited routes. It looks at module constants only inside comparisons, so `min(n, LOW)`, `range(LOW)` or `limit = LOW` pointed at HIGH stays open. It also does not say that the exemption for a lone 0 or 1 is kept, and without it ordinary edits would be refused. | instance | - | new:values-compared-without-their-place |
| 14 | intent | tools/improve/prove.py@4fbe70c2:910 | medium | medium | confirmed | changed_lines (tools/improve/prove.py@4fbe70c2:1291-1297) holds every changed old code line of the gate file, and derive_red_fault (908-910) wants all of them to have run on the one red tree. check_unnamed is asked only in measure_reach (1145), after the search. A direct call with the body lines of an unused function, on a tree with exit 1 and a digit changed, returned `a changed line did not run`. No tree can run the body of an unused definition, so the walk never finds a red and spends its tries, and line 1333 settles unproven. At the base any non-zero exit counted as the red, so such a commit could be proven there, and this diff introduced the refusal. The spec states the condition but not this consequence, and neither the module head nor the help page names it. It fails safe, by refusing a valid improvement, so its effect is contained. The proposed fix opens a hole: check_unnamed only asks that the name be gone from the new tree. A live helper that held the rule and was inlined in looser form also meets that, so its lines would be left out and the red would no longer have to run them. | unsound | - | class:two-guards-one-question-two-answers |
| 15 | intent | tools/improve/prove.py@4fbe70c2:1283 | low | low | confirmed | read_run_files (tools/improve/prove.py@4fbe70c2:839) returns an empty frozenset where the run changed the copy or its exit is truthy, which includes TIMEOUT. The only caller (1279-1283) then writes `it runs no line of <path>` for every one of these, so a red or slow leg gets a false reason in passed_over. README line 113 describes the entry the same way. The verdict stays unproven in each case, so only the diagnosis is wrong. Both the function and the text are new in this diff. The fix has one caller to change and corrects passed_over. It leaves the reason a person reads: with no own command, line 1288 still settles `no command exercises <path>`, although a leg exercises the file and only failed to qualify, and the printed line does not show passed_over. | instance | - | class:swallowed-delegate-reads-as-clean |
