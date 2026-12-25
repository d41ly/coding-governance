**Serves:** diff-review TOOL-dMendedShelf-1 TOOL-dMendedShelf-2 TOOL-dMendedShelf-3 TOOL-dMendedShelf-4 TOOL-dMendedShelf-5 TOOL-dMendedShelf-6 TOOL-dMendedShelf-7 TOOL-dMendedShelf-8 TOOL-dMendedShelf-9 TOOL-dMendedShelf-10 TOOL-dMendedShelf-11
**Caused-by:** TOOL-dMendedShelf-1

# Closing diff review, round 2: dMendedShelf, the cumulative diff landing on main

Tier-2 · 2026-12-24 · on `branch/kits-adopter-highs-3f4bb4` · adversarial fan: 5 finder lenses (`gov-reviewer`), 5 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). The subject is the round-1 fix passes of units TOOL-dMendedShelf-1, TOOL-dMendedShelf-5 and TOOL-dMendedShelf-10 and their records, in the build's cumulative diff landing on main. Each line ref below is pinned to its blob at the reviewed sha `dd2a2585`.

**Reviewed range:** `508e6f37837fb2093c9b33b06ee866089ada987a...dd2a258503727e403b1fe3e866decbed199dd497`. **ROUND 2.**

## Verdict: BLOCKED

One confirmed finding is a blocker. B1: the three `-2` step ids have no row in the `landed-steps` ledger, so the `ratchet (both ways)` leg is red on the landing tree. H1 is the most serious item behind it. The `-2` successor steps write their before-image under the predecessor's id, so `update --write` stages none of what they write. The four remaining items are missing checks, a rollback refusal the spec does not state, and an acceptance criterion the records do not mark as broken.

## Review shape

Intensity **full** · raw **9** · confirmed **7** · refuted **2** · merged **0** · unverified **0** (0 uncertain) · precision **0.78**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 0 | 1 | 0 | 0 | 0 | 0.00 |
| correctness | yes | 1 | 0 | 1 | 0 | 0 | 0 | 0.00 |
| seams | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |

The 7 confirmed findings form **6 items**. Ids 3 and 7 describe one defect, the before-image keyed to the predecessor's id, which the seams and intent lenses each found.

Adjudicated, by item: **1 BLOCKER · 1 HIGH · 3 MEDIUM · 1 LOW** (6 items).
Adjudicated, by raw confirmed finding: **1 BLOCKER · 2 HIGH · 3 MEDIUM · 1 LOW** (7 findings).

Every confirmed finding keeps its binding grade.

### Run integrity

- Lenses: 5/5 returned, 0 died.
- Skeptic batches: 5/5 returned, 0 died.
- Verdict handling: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 5 judged sound, 2 judged UNSOUND, 0 judged INSTANCE-ONLY, 0 with no proposal, 0 NOT JUDGED.
- Severity on confirmed findings: 0 left ungraded by the skeptic, 0 re-graded by the skeptic.
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none were supplied, so every lens ran on the kit's generic brief.
- Roles: the finders were gov-reviewer, the skeptic batches gov-skeptic, and the synthesis gov-synthesizer.
- Intent: 6 spec documents were supplied as `specs`, beside the range's commit messages.
- Checklist: 60 items, acquired by the harness from `--for-diff 508e6f37837fb2093c9b33b06ee866089ada987a..dd2a258503727e403b1fe3e866decbed199dd497`, each assigned to exactly one of the 5 lenses: security 12, correctness 12, seams 12, verification 12, intent 12.
- By design: none was supplied, with no caller byDesign and a block of 0.
- Refuted findings shown: 2. Same-address pairs shown: 0.
- Dispositions: unclassed findings are refused. 60 class slugs were handed, and 258 leg names were read from tools/gate-legs.json.

Every count above is zero where it must be, so this run is complete.

## Items

### B1 · BLOCKER · the `-2` step ids have no `landed-steps` row, so the bar is red (id 4)

**Where:** `memory/project/landed-steps.txt@85b769c2:15`. The ledger holds only the un-suffixed ids, at lines 15, 16 and 21.

**What is wrong:** The diff adds three upgrade step ids to the kit descriptors: `memory-tree/row-duplicate-pin-to-ledger-2`, `memory-tree/record-unbound-pin-to-ledger-2` and `codebase-map/dossier-decisions-empty-pin-to-ledger-2`. It adds no row for any of them to the append-only `landed-steps` ledger. That population's seed, `python tools/govkit/upgrade_steps.py list --ids`, measures all three. `run_both_ways` (`tools/memory-tree/ratchet.py@6d6364e5:493`) passes the measured and declared sets to `compare_counts`, which emits `undeclared site` for each measured key the ledger lacks and sets red.

**Consequence:** The `ratchet (both ways)` leg is red on the landing tree. The merge bar this fold was meant to turn green stays red. The earlier spawn-guard `-2` succession did add its ledger row (commit 3bcccdfcad), which confirms the ledger expects one.

**Fix (judged SOUND by the skeptic):** Append three rows to `memory/project/landed-steps.txt`, one for each `-2` id, each `1 <sha> seeded` in the shape of the existing rows. The file is append-only, so add rows and change nothing else. The main loop then runs `python3 tools/memory-tree/ratchet.py both-ways` and sees it green.

**Left-shift gate:** Add a check that a commit adding an `[[upgrade]]` id also adds its `landed-steps` row, so the miss reds at the commit and not first at the bar. Otherwise, add an entry to the bug-class checklist.

### H1 · HIGH · the `-2` successor writes its before-image under the predecessor's id, so the walk stages none of its writes (ids 3, 7)

**Where:** `tools/govkit/steps/conf_pins_home_dir.py@ea40b267:52`, which returns `pre.cmd_up(...)`. The image is written at `tools/govkit/steps/conf_pins_to_ledger.py@3f2c3ea1:193` through `derive_step_id`, at `:89` of the same blob. The walk reads it at `tools/govkit/upgrade_steps.py@8fbdc4c6:2329`.

**What is wrong:** The three `-2` rows run `conf_pins_home_dir.py up`. That program ends in the frozen predecessor's `pre.cmd_up`, which writes the before-image through `STEPS.write_before_image(target, derive_step_id(key), ...)`. `derive_step_id` returns `<entry>/<pin>-pin-to-ledger` with no `-2`. The step walk keys every image read off the row's own id. `run_step_walk` calls `write_step_staged(target, row.id, read_image_paths(target, row.id), then)` with `row.id = ...-pin-to-ledger-2`. `read_image_paths` looks for `<slug>-2.before.json`, finds nothing and returns `[]`. The same empty read reaches three other places: the forward walk's killed-up recovery (around `upgrade_steps.py@8fbdc4c6:2306`), the `image_present` input of `derive_down_verdict`, and the reverse walk's staging of what it restored (`:2471` to `:2477`). At the base, the predecessor's image id equalled its row id. The precedent successor `spawn_guard_pack.py` keeps `STEP_ID` at its own `-2` id for both its up and its down.

**Consequence:** This reaches every adopter whose `.memory-tree.conf` or `.codebase-map.conf` still assigns `ROW_DUPLICATE_PIN`, `RECORD_UNBOUND_PIN` or `DOSSIER_DECISIONS_EMPTY_PIN`, which is exactly the population the fix targets. `update --write` records the step `applied` but leaves four writes unstaged: the conf edit, the drained `conf-scalar-pins.txt` row, the seeded `memory/project` home and the image itself. That breaks the walk's S11 contract, "update stages what it writes", and the brief's non-goal that the pass moves where the change lives, never what it does. An operator who commits the index commits a receipt saying `applied` over a conf that still holds the key. A rollback's restores go unstaged in the same way. A witness stop names an absent `-2.before.json` while the real image exists. The working-tree bytes are correct, so this is high rather than blocker.

**Fix (both finders' proposals were judged UNSOUND, and this is the skeptics' corrected fix):**

1. Key the before-image to the `-2` id, so the image lands at `.governance/steps/<entry>/<pin>-pin-to-ledger-2.before.json`. The skeptics name two routes. Id 3's skeptic patches `pre.derive_step_id` inside `conf_pins_home_dir.py`. Id 7's skeptic builds the predecessor's `derive_after` through the frozen module's helpers (`render_conf_rest`, `render_pins_rest`, `derive_seeded_home`, `read_registration`) and writes the image with `STEPS.write_before_image(target, '<entry>/<pin>-pin-to-ledger-2', ...)`.
2. Ship a `conf_pins_home_dir.py down` verb that restores with `STEPS.write_from_before_image` from the `-2` image. Id 3's skeptic adds a fallback: when that image is absent, restore from the predecessor's un-suffixed image. M2's fix proposes the opposite, a no-op when the `-2` image is absent. The spec has to choose between the two.
3. Point the `down` argv of the three `-2` rows at that verb, in `tools/memory-tree/kit.toml` and `tools/codebase-map/kit.toml`.
4. Add a walk fixture and a rollback fixture whose conf assigns the key. After `update --write`, `git diff --cached --name-only` must list the conf, `conf-scalar-pins.txt`, the seeded home and the `-2` before-image. The rollback fixture must find the restored paths staged. Run both for a fresh adopter and for one whose receipt already records the predecessor's row as `applied`. As a staged break, both fixtures must go red against the current program.

**Left-shift gate:** Add a step census check that a step's up writes its before-image at `derive_image_path(row.id)`, the id of the row that runs it. Successors that reuse a predecessor's program are the case to cover.

### M1 · MEDIUM · no check in the merge bar runs `conf_pins_home_dir.py` (id 5)

**Where:** `tools/govkit/selftest.py@02d05d9f:6101`, the STEP_RUN_EXEMPT row. The program it exempts is `tools/govkit/steps/conf_pins_home_dir.py@ea40b267:117-122`.

**What is wrong:** The diff adds `conf_pins_home_dir.py` and a STEP_RUN_EXEMPT row for it, so the step census passes even though no arm spawns the program. The row's reason says the upgrade walk's up case runs it. However, `upgrade-walk` is a held leg of subject `kit` (chunk e2e), and run-gates.sh holds kit legs unless `GATE_SELFTESTS` is set. The unit-5 acceptance ledger (`build/2026-12-23-build-TOOL-dMendedShelf-5-1-acceptance-ledger.md:21-22`) records the walk's `--case up` and `--case down` as OWED. One manual probe at the tip did create `memory/project`, but no gate repeats it. The program's own arms are checked nowhere, not even by the walk: a key that is not counted exits 2, and a conf without the key gets no directory and no write.

**Consequence:** With every leg green, the bar would pass any of three regressions: the `mkdir` moved after `pre.cmd_up`, the `check_assigned` guard dropped so that an unpinned conf grows `memory/project`, or the COUNTED test in `main` loosened. This round's fix for unit 5 (bar row B, the `step-rows-frozen` red) ships with no check that has been seen red.

**Fix (judged SOUND by the skeptic):**

1. Add a govkit selftest arm that spawns `python <gov>/govkit/steps/conf_pins_home_dir.py up <scratch> --key ROW_DUPLICATE_PIN` over a scratch target whose `.memory-tree.conf` assigns the key and that has no `memory/project`. Assert that `memory/project` exists afterwards and that stderr does not name `no directory`.
2. Add two twin arms. `--key ORPHAN_ID_PIN`, a folded pin, must exit 2. A conf with no key line must exit 0 with no `memory/` created.
3. Delete the STEP_RUN_EXEMPT row, so the census's `stale` line keeps the exemption from coming back.
4. Run the red-first probe: in a copy, move the `mkdir` line after `pre.cmd_up(...)` and confirm the arm fails.
5. Until that arm exists, run the walk's `--case up` and `--case down` at the tip before claiming the fix, as AC1 and AC2 require.

**Left-shift gate:** Make the step census refuse a STEP_RUN_EXEMPT row whose named runner is a leg the default bar holds.

### M2 · MEDIUM · retiring the three predecessor rows refuses some rollbacks, and spec 5 does not say so (id 8)

**Where:** `tools/govkit/registry.toml@ad9da1dc:265`, the `[[retired]]` rows at lines 265 to 276. The refusal is raised in `derive_reverse_steps`, at `tools/govkit/upgrade_steps.py@8fbdc4c6:2385-2390`.

**What is wrong:** The diff retires `memory-tree/row-duplicate-pin-to-ledger` and its two siblings. Take an adopter whose receipt records one of them as `applied`, and who runs `govkit update --rollback --to <a commit before the predecessor landed>`. `derive_reverse_steps` finds the retired id recorded `applied` and not introduced at an ancestor of the target. It raises "its down is owed and no row declares one; nothing was rolled back". At the base, the predecessor's own row ran its down normally. Spec 5's S1, S2 and Non-goals do not state this refusal, and deviations 28 and 29 discuss only walk ordering.

The finder also cited a second case: a rollback to a commit between the two landings runs the predecessor's down over the predecessor's image. The skeptic found that case specified behaviour, because S2 states it and the program's docstring names the limit. Only the refusal case is confirmed.

**Consequence:** For those adopters, rollback past the predecessor's landing fails closed, and no record states the loss. The working tree is never damaged, so the effect is contained.

**Fix (judged SOUND by the skeptic):** Do one of the following.

- Give the `-2` rows a down that reads only an image the `-2` up wrote and no-ops otherwise (see H1). Then state the refusal in spec 5 §3 and in the memory-tree README as a refused rollback, with its remedy.
- Record the refusal in a deviation against spec 5's S2.

Either way, add a govkit selftest fixture: a receipt recording `memory-tree/row-duplicate-pin-to-ledger` as applied, rolled back to its parent commit, asserting the outcome the spec chooses.

**Left-shift gate:** Make the `[[retired]]` check require that each retirement of a landed step names its rollback outcome in the spec or in a deviation.

### M3 · MEDIUM · the closing-fix brief's F3 is broken, and no record departs from it (id 9)

**Where:** `memory/builds/dMendedShelf/spec/2026-12-23-spec-TOOL-dMendedShelf-1.md@2f2e1466:244`, which is AC4 at lines 244 to 247. The brief is `memory/builds/dMendedShelf/prompts/2026-12-23-prompt-TOOL-dMendedShelf-1-closing-fix-brief.md`, where F3 is at line 50.

**What is wrong:** The brief's F3 still reads "No command of the node's recorded replay that the scratch verdict admits at 6a242d2483 is refused at the build tip." Spec-1 rev-4 AC4, deviation 26 and commit cbac46b375's message all record that the replay moves one admitted command to refused at the tip: `bash scripts/unattended-bar.sh > /tmp/bar6.txt`. Deviation 26's only Departs-from is `TOOL-dMendedShelf-1@rev-3 [6. Acceptance criteria, AC4]`. No deviation or record under `memory/builds/dMendedShelf` names the brief's F3.

**Consequence:** The build reports the brief as done, yet no record shows F3 green. A reader of the brief cannot tell that F3 was broken on purpose. Refusing that write may well be the right verdict, and it is documented in the spec. The effect stays in the records.

**Fix (judged SOUND by the skeptic):** Record the move against the brief. Either amend F3 in the brief, or add a deviation whose Departs-from names the brief's F3. Keep the pinned replay counts as they are. In the unit's closing record, mark F3 as met with a recorded exception rather than met.

**Left-shift gate:** Add a records check that a deviation against a spec's acceptance criterion also names the brief criterion it implements, when one exists.

### L1 · LOW · no check covers the unread arm for an unterminated `"` run (id 6)

**Where:** `tools/hooks/scratch-guard.js@6a253203:486`, which reads `if (held && j >= cmd.length) unread = true`.

**What is wrong:** This is one of the two `unread` arms the closing fix added. It handles a substitution that closes inside a `"` run that never closes. The suite's only unread row (tools/hooks/scratch-guard.test.sh@35d5f9f1:2111-2115) reaches the other arm instead, `if (stop) unread = true` at line 544. With line 486 deleted from a copy of the hook, that row still reads `unread=true`, while `x="$(date); echo x > p` flips from true to false. The R2 mutation rows at tools/hooks/scratch-guard.test.sh@35d5f9f1:3019-3021 change a different disjunct.

**Consequence:** Deleting the arm keeps the scratch-guard suite and its floor green, so a behaviour the README and the comment at `scratch-guard.js@6a253203:426` promise has no check. The effect is contained, because bash refuses to run an unterminated quote.

**Fix (judged SOUND by the skeptic):** Add one SW94 row next to the existing unread row. It calls `checkShellWrites` with ``x="$(date); echo x > ${target}`` for gov-researcher and requires a throw whose message includes `left open`. Observe it red by deleting line 486 in a copy of the hook, then raise `FLOOR_ASSERTIONS` by 1.

**Left-shift gate:** Give each new `unread = true` site in `readCommandWalk` a mutation row that blanks it and requires a row to go red.

## Refuted findings, and twins

Ids 1 and 2 claimed that `readSpan`'s `)` depth counter (`scratch-guard.js@6a253203:541`) closes a quoted `$( )` at a case-pattern or `${ }` `)`. The skeptics refuted both as pre-existing: the same inputs give the same result at the base. They are not counted or graded here. Neither is a twin of a confirmed finding. L1 is an untested arm at line 486, a different defect from the depth counter at line 541.

review-shape kind=diff-review round=2 intensity=full at=synth raw=9 confirmed=7 refuted=2 merged=0 unverified=0 blocker=1 high=2 medium=3 low=1 agents=11 out-tokens=84777 trigger=- shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=- count=3 state=-

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/hooks/scratch-guard.js@6a253203:541 | high | - | refuted | Pre-existing: the diff did not introduce this and did not make it reachable. I ran the finding's input at HEAD dd2a2585 and got view `x="                     "'    ...` and scanWriteTargets []. The mechanism is as described: readSpan returns at the case-pattern `)` at tools/hooks/scratch-guard.js@6a253203:541. bash prints x=["], so bash does read the case correctly. I then loaded the base 508e6f3783 scratch-guard.js and ran the same input, the `${y%)}` variant and even the plain `x="$(echo '"')"; echo x > protected/f.txt`. All three give the same blanked view and [] at base. The only commit in range that touches the file is cbac46b375, and it narrowed the class: the plain input is now caught. The case and `${ }` inputs behave exactly as they did at base. Under the round's SCOPE rule, a defect present unchanged at the base is refuted. | instance | - | - |
| 2 | correctness | tools/hooks/scratch-guard.js@6a253203:541 | high | - | refuted | Pre-existing, as with id=1. Both of this finding's inputs, the case input and `x="$(echo ${y%)} '"')"; echo x > protected/f.txt`, give scanWriteTargets [] at HEAD dd2a2585. They give the identical view and [] when I run the base 508e6f3783 scratch-guard.js, loaded from `git show`. So cbac46b375 neither introduced nor exposed this. It left a pre-existing hole of the B1 class unchanged while closing the plain-substitution instance, which goes from [] at base to caught now. Under the round's SCOPE rule this is refuted as pre-existing. | sound | - | - |
| 3 | seams | tools/govkit/steps/conf_pins_home_dir.py@ea40b267:52 | high | high | confirmed | Confirmed by reading the code. conf_pins_home_dir.py cmd_up ends in `pre.cmd_up(cr, target, key)`. That writes the image through `STEPS.write_before_image(target, derive_step_id(key), ...)` (tools/govkit/steps/conf_pins_to_ledger.py@3f2c3ea1:193), and derive_step_id (:89) returns `<entry>/<pin>-pin-to-ledger` with no `-2`. The rows' ids in memory-tree/kit.toml and codebase-map/kit.toml are now `...-pin-to-ledger-2`. In upgrade_steps.py, run_step_walk's move 5 (:2329) calls `write_step_staged(target, row.id, read_image_paths(target, row.id), then)`. read_image_paths builds the path from derive_image_path(row.id), which is `<slug>.before.json` from the id itself. The `-2.before.json` file is never written, so it returns [] and nothing is staged, but the step is still recorded applied. The rollback walk at :2477 reads paths as [] in the same way. That changes the test_up_unrecorded mark and the derive_down_verdict input, and a witness failure names an absent `-2` image. The predecessor's down still restores, because it uses the old id, but its restores go unstaged except through the index fallback, which also looks for the `-2` image. This diff introduced the defect by renaming the row ids and swapping the up, and it is reachable for adopters whose conf still assigns the key. The working-tree writes are correct and only the staging and receipt bookkeeping are wrong, so it is graded high rather than blocker. | unsound | - | class:a-spelling-change-strands-its-readers |
| 4 | seams | memory/project/landed-steps.txt:15 | blocker | blocker | confirmed | Confirmed by re-running the evidence. `python tools/govkit/upgrade_steps.py list --ids` prints the three `-2` ids, `memory-tree/row-duplicate-pin-to-ledger-2`, `memory-tree/record-unbound-pin-to-ledger-2` and `codebase-map/dossier-decisions-empty-pin-to-ledger-2`. That command is the landed-steps seed registered in registry.toml (population landed-steps, leg `ratchet (both ways)`). memory/project/landed-steps.txt holds only the un-suffixed ids at lines 15, 16 and 21 and has no `-2` row. run_both_ways (tools/memory-tree/ratchet.py@6d6364e5:493) passes the measured and declared sets to compare_counts (tools/memory-tree/legacy_ledger.py@af0f4873:392). Each measured key in compute_coverage's unclaimed set becomes an `undeclared site` and sets red=1. So the leg is red on the landing tree. The diff introduced this by adding the `-2` ids. The earlier spawn-guard `-2` succession did add its landed-steps row in commit 3bcccdfcad, which confirms the ledger expects one. | sound | - | gate:ratchet (both ways) |
| 5 | verification | tools/govkit/selftest.py@02d05d9f:6101 | medium | medium | confirmed | The claim holds. tools/govkit/steps/conf_pins_home_dir.py is new in this diff. Outside the program itself, grep turns up only the kit.toml up rows (memory-tree:1104 and 1112, codebase-map:235), the registry.toml comment and the STEP_RUN_EXEMPT row at tools/govkit/selftest.py@02d05d9f:6101-6102. That row exempts its `up` from the step census and names the upgrade walk as the thing that runs it. The upgrade-walk row in gate-legs.json has subject `kit` and chunk e2e, and the HOLD block in run-gates.sh holds a subject-kit leg unless GATE_SELFTESTS is set, so the default bar never spawns the program. The unit-5 acceptance ledger (build/2026-12-23-build-TOOL-dMendedShelf-5-1-acceptance-ledger.md:21-22) records the walk's --case up and --case down as OWED. The finder's 'nothing that has run' overstates it slightly: the ledger records one manual probe of the up at the tip, which created memory/project. That probe is not repeatable and no gate holds it, so moving the mkdir, dropping the check_assigned guard or loosening the COUNTED test in main would all leave the bar green. Graded medium because the effect is limited to an upgrade step the bar leaves unchecked. | sound | - | class:observed-by-claim-no-arm-discharges |
| 6 | verification | tools/hooks/scratch-guard.js@6a253203:486 | low | low | confirmed | I re-ran the probe. I copied the hook into the scratchpad, exposed readCommandWalk, and blanked line 486 (`if (held && j >= cmd.length) unread = true`) in a mutant. The suite's only unread row, `x="$(cat <<EOF\nsay hi\n"; echo x > p` (tools/hooks/scratch-guard.test.sh@35d5f9f1:2111-2115), reads unread=true in both the original and the mutant, because the readSpan arm at line 544 (`if (stop) unread = true`) also fires on it. `x="$(date); echo x > p` reads true in the original and false in the mutant. The R2 mutation rows at tools/hooks/scratch-guard.test.sh@35d5f9f1:3019-3021 change the depth/unread disjunct and not this arm, so nothing in the suite catches the deletion. The comment at tools/hooks/scratch-guard.js@6a253203:426 and the README promise this behaviour. Graded low because bash will not run an unterminated quote, so the effect is contained. | sound | - | class:rule-stated-with-no-check-that-fails |
| 7 | intent | tools/govkit/steps/conf_pins_home_dir.py@ea40b267:52 | high | high | confirmed | I checked this against the code and it holds. tools/govkit/steps/conf_pins_home_dir.py@ea40b267:52 returns pre.cmd_up. That function, at tools/govkit/steps/conf_pins_to_ledger.py@3f2c3ea1:193 (the frozen BASE blob, restored by this diff), calls STEPS.write_before_image(target, derive_step_id(key), ...). derive_step_id (line 89) returns '<entry>/<pin>-pin-to-ledger' with no -2 suffix. derive_image_path (tools/govkit/upgrade_steps.py@8fbdc4c6:1204) builds the path from the step id, so the image lands at .governance/steps/<entry>/<pin>-pin-to-ledger.before.json. The walk then calls write_step_staged(target, row.id, read_image_paths(target, row.id), then) at tools/govkit/upgrade_steps.py@8fbdc4c6:2329, with row.id = '...-pin-to-ledger-2' (tools/memory-tree/kit.toml@bb836a3f:1103/1111 and tools/codebase-map/kit.toml@621c1e05:234). read_image_paths returns [] when no image exists at that id (line 2214), so nothing the up wrote gets staged. The killed-up recovery at line 2306/2311 reads the -2 image path and finds nothing. On the reverse walk, the paths read at line 2477/2515 come back empty for the -2 id, so what the down restores is not staged either. At BASE, the edited predecessor row's image id equalled its row id, so this diff introduced the gap. The precedent spawn_guard_pack.py keeps STEP_ID at its own -2 id (line 54) for both up and down (lines 235 and 250). Every adopter whose conf holds the pin reaches this path. The working-tree bytes are correct, but the S11 staging contract fails, which makes this high. | unsound | adopter-migration-sweep | class:a-spelling-change-strands-its-readers |
| 8 | intent | tools/govkit/registry.toml@ad9da1dc:265 | medium | medium | confirmed | Case (a) holds. derive_reverse_steps (upgrade_steps.py, around lines 2372-2387) collects receipt ids that HEAD no longer declares but that a [[retired]] row names. When a retired id's introduction is not an ancestor of to_commit, it raises 'its down is owed and no row declares one; nothing was rolled back'. tools/govkit/registry.toml@ad9da1dc:265-276 retires the three landed predecessor rows, so an adopter whose receipt records one as applied can no longer roll back past the commit that landed it. At BASE, the predecessor's own row downed normally. Spec 5's S1, S2 and Non-goals do not state this refusal, and deviations 28 and 29 only discuss walk ordering. Case (b) is weaker than the finding says. S2 explicitly specifies that 'Each successor's down and witness are the predecessor's verbs, over the predecessor's before-image', and the docstring states the limit, so (b) is specified behaviour. I confirm the finding on (a): a real but fail-closed, contained loss of rollback that nothing in the spec states. | sound | adopter-migration-sweep | class:adopter-migration-sweep |
| 9 | intent | memory/builds/dMendedShelf/spec/2026-12-23-spec-TOOL-dMendedShelf-1.md:244 | medium | medium | confirmed | Line 50 of the closing-fix brief still reads 'F3 No command of the node's recorded replay that the scratch verdict admits at 6a242d2483 is refused at the build tip.' The diff did not amend it. Spec-1 AC4 (around lines 244-247) now says the closing fix's replay moves one command, 'admitted at BASE and at 6a242d2483', to refused: the unattended-bar.sh redirect to /tmp/bar6.txt. Commit cbac46b375's message reports the same move. Deviation 26's only Departs-from is `TOOL-dMendedShelf-1@rev-3 [6. Acceptance criteria, AC4]`. A grep under memory/builds/dMendedShelf finds no deviation or record that names the brief's F3 or departs from it. So F3 is broken by the build's own pinned count, and nothing records that against the brief. This diff introduced both the brief and the move, so the defect is in scope. The effect stays in the records: the stricter verdict is reasonable and is documented in the spec and in deviation 26. Only the link back to the brief's acceptance is missing. | sound | - | class:amendment-leaves-its-other-half-standing |
