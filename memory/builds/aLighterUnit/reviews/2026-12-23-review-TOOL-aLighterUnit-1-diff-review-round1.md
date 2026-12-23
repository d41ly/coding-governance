**Serves:** diff-review TOOL-aLighterUnit-1 TOOL-aLighterUnit-2 TOOL-aLighterUnit-3 TOOL-aLighterUnit-4
**Caused-by:** TOOL-aLighterUnit-1

# Diff review, round 1: TOOL-aLighterUnit-1 to 4, a lighter way to run a build

Tier-2 · 2026-12-23 · on `branch/fix-method-cf69d4` · adversarial fan through `tier2-review.js`: 5 finder lenses (`gov-reviewer`), 5 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). The range holds four changes to how a build is run:

- **Unit 1:** a repair of a just-built unit, or a closing-review finding below a blocker, is a fix pass with a short record and no spec. A blocker still gets a unit.
- **Unit 2:** the build harness writes specs only for units whose parents are built or being built. It hands the rest out as `later`.
- **Unit 3:** a unit takes two commits, its pass and one records commit between passes. The bug-class checklist runs before the pass commit.
- **Unit 4:** four corrected texts, and `attribution.commit` rendered into `.claude/settings.json`.

Line refs are pinned to blobs at the reviewed sha `ab3694db`.

**Reviewed range:** `2199c446a025c1c1743a60dfb45e5780cb695556...ab3694db786dfa7274255d6c8b0429204daf9326`. **ROUND 1.**

## Verdict: CLEAN WITH FIXES

No confirmed finding is a blocker. One item is HIGH and should be fixed before the build closes.

- H1: once a unit is deferred, the build harness never writes a spec for the units ordered after it.

Eight items are MEDIUM. Five of them (M1, M3, M4, M5 and M6) come from one change in unit 4: the main loop, and no longer the builder, sets a unit's CLOSED status. Some texts still state the old rule, and some routes lost the order to set the status.

Four items are LOW: one incomplete prompt clause and three missing checks.

## Review shape

Intensity **full** · raw **17** · confirmed **16** · refuted **0** · merged **1** · unverified **0** (0 uncertain) · precision **1.00**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 2 | 1 | 0 | 1 | 0 | 0 | 1.00 |
| seams | yes | 6 | 6 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |

The 16 confirmed findings form **13 items**. Ids 2 and 14 are one defect, as are ids 1 and 7, and ids 8 and 17.

Adjudicated, by item: **0 BLOCKER · 1 HIGH · 8 MEDIUM · 4 LOW** (13 items).
Adjudicated, by raw confirmed finding: **0 BLOCKER · 1 HIGH · 10 MEDIUM · 5 LOW** (16 findings).

Every finding keeps its binding grade.

### Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 5/5 returned, 0 DIED.
- Verdict hygiene: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 1 duplicate refutation counted as a merged confirmation (id 3, a duplicate of id 1), 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 11 judged sound, 2 judged UNSOUND, 3 judged INSTANCE-ONLY (each cures the cited instance and leaves its class standing), 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 1 RE-GRADED by the skeptic (id 2, high to medium).
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: 4 spec documents supplied as `specs`, beside the range's commit messages.
- Checklist: 66 items, acquired by the harness from `--for-diff` over the range, each assigned to exactly one of 5 lenses: security 14, correctness 13, seams 13, verification 13, intent 13.
- By design: the caller's byDesign.
- Shown to synthesis: 0 refuted findings and 0 same-address pairs, so there is no twin to flag.
- Dispositions: unclassed is `refuse`. 66 class slugs were handed, and 258 leg names were read from `tools/gate-legs.json`.

No lens or batch died, and no verdict was demoted or discarded.

## HIGH

### H1. A deferred unit holds back every unspecced unit after it, on every call (ids 2, 14)

- **Where:** `tools/workflows/unattended-build.template.js@81da3bf1:1356` (`deriveLaterUnits`) and `tools/workflows/unattended-build.template.js@81da3bf1:1381`, where its list of started units is built.
- **What is wrong:** a unit with no spec waits in `later` until each of its parents has started. Without its own `parents` list, its parents are all units of a lower `order`. A parent counts as started only when its `planState` opens with DONE or its id is in `inFlight`. The driver prints DONE only for CLOSED and WONTDO (`tools/unattended/unattended.sh@ad830ba9:10410`), so a unit set aside as DEFERRED never counts.
- **The driver decides the opposite:** its dispatch order gate skips a deferred sibling and says that it `does not hold back` the unit (`tools/unattended/unattended.sh@ad830ba9:20916`). Its `start:` line skips it too.
- **Seen:** the function was cut from the rendered harness and run over three units: a deferred one with a spec, a DONE one, and an unspecced one ordered last. The last came back as waiting for the deferred one.
- **Consequence:** a run that defers a unit with `--rescope --act defer` gets no spec for any later unit that relies on `order`. That includes a unit added at the end for a closing-review blocker. The verbs guide says such a unit simply waits, and names no way out. `build-complete` then refuses the close. The stall is visible and no wrong result ships, but it blocks landing a partial build. The harness before this diff specced those units.
- **Grades:** id 14 is high and id 2 is medium. Id 2's skeptic noted that a caller can get past the stall by passing an explicit `parents` list.
- **Fix** (id 14's proposal was judged INSTANCE-ONLY, and this is the skeptic's class-level fix):
  1. Add an optional `deferred` id list to the build harness, checked like `inFlight`. Leave those ids out of parents derived from `order`. Keep an explicit `parents` id blocking.
  2. State in `tools/unattended/VERBS.template.md`, `tools/roles/SKILL.template.md`, `tools/memory-tree/BUILD-METHOD.template.md` and `help/parallel-passes.md` that a deferred unit does not hold back a unit whose parents come from `order`.
  3. Have the verbs guide, the Skill and the help page say where the caller reads the `deferred` ids. `--plan` already prints the DEFERRED status.
  4. Name `deferred` in the harness's `laterAction` text beside `inFlight`, then render the copies.
- **What the finder's proposal covers:** id 14's finder proposed the harness change with one test row. That cures the cited instance alone, because no text would tell a caller to pass the new input.
- **Where the two fixes differ:** id 2's fix was judged SOUND. It joins the deferred ids into the started list, which also releases a unit that names the deferred one in `parents`. The fix above keeps that unit held. The driver's comment supports holding it: `a consumer of a deferred unit stays refused`. Id 2's fix also lists `tools/workflows/README.md` among the texts to correct.
- **Left-shift gate:** two LU2 rows in `tools/workflows/unattended-build.test.sh` (leg `unattended-build self-test`). With order 2 deferred and order 3 unspecced, order 3 gets a writer. With an explicit `parents` naming the deferred unit, it stays held. The first is red on today's harness.

## MEDIUM

### M1. The builder role says a hook blocks its spec edits, and the hook admits the one that matters (ids 1, 7)

- **Where:** `tools/roles/agents/gov-builder.agent.md@db659343:15`, rendered at `.claude/agents/gov-builder.md@bd87cc6b:104`.
- **What is wrong:** the first `never` was widened from `edits a spec beyond its status header` to `edits a spec`, and still names `scratch-guard.js role arm` as its enforcer. That arm admits a builder's status-and-date edit on a spec its card routes (`tools/hooks/scratch-guard.js@67d4cc4e:2172`), and `scratch-guard.test.sh` pins the admission. A later clause on the same line says `the role arm admits a status edit`.
- **Consequence:** the label is false for exactly the edit unit 4 withdrew. A builder that sets its own unit to CLOSED is not refused, and `--plan` then reads the unit as DONE. A reader who trusts the label will not look for that. The builder's prompt still forbids the edit, so this is a false label and not an open hole.
- **Fix** (judged SOUND for both ids): split the clause so each label is true. Use `edits a spec beyond its status header — scratch-guard.js role arm` and `sets its own unit's status header — unenforced — the role arm admits a status-only edit on a routed spec, and the main loop sets CLOSED in its records commit`. Re-render `.claude/agents/gov-builder.md` and `.claude/roles.json`. If the role's byte budget needs it, drop the matching half of the fourth `never`. The hook needs no change.
- **Merged:** id 3 is a duplicate of id 1 and is counted there.
- **Left-shift gate:** a case in the roles render self-test that reds when a role that writes product code claims `edits a spec` without the status-header exception and names the role arm as enforcer.

### M2. The order to call the harness again leaves out what an audited build must pass (id 4)

- **Where:** `tools/workflows/unattended-build.template.js@81da3bf1:1407` (`laterAction`).
- **What is wrong:** when units are held, the hand-out tells the caller to call the harness fresh with `inFlight`. Under a declared spec audit, that call also needs the next `round` and the new units' ids as `auditIds`. Only `tools/workflows/README.md@53cab3db:374` says so. The verbs guide (`tools/unattended/VERBS.template.md@d2839a44:1477`) and `help/parallel-passes.md@fc9c003a:95` leave it out as well.
- **Consequence:** a caller who obeys gets `round` 1 again, so the audit's subject is the one already finished, and it covers every unit in the roster, built ones included. The specs are written and committed and the full audit runs. Then the driver refuses the finished subject and the harness throws. The throw points at promoted units and not at the new ones. The run can recover, but one whole audit is wasted.
- **Fix** (the finder's proposal was judged INSTANCE-ONLY, and this is the skeptic's class-level fix):
  1. When `specAudit` is set, have `laterAction` tell the caller to pass as `round` the next round no call of this build has used yet. That is at least `roundNo + 1`, and comes after the promoted units' round where `promotedIds` is not empty.
  2. Have it also say to pass, as `auditIds`, the units of `later` that are due and get their specs in that call, and to pass no `subjectRound` and no `subjects`.
  3. State the same condition in the DUE paragraph of `tools/unattended/VERBS.template.md` and in the `later` paragraph of `help/parallel-passes.md`, then render.
- **What the finder's proposal covers:** it adds a fixed `roundNo + 1` to `laterAction` and the verbs guide. That cures the cited instance alone. It leaves the help page incomplete, and its round could be the one the promoted units already use.
- **Left-shift gate:** two arms in `unattended-build self-test`. With `specAudit` and a held unit, `nextAction` contains `auditIds`. With the audit off, it does not.

### M3. An untyped builder that finds its unit should be dropped now stops the whole run (id 5)

- **Where:** `tools/workflows/instructions.toml@e4b1cc0e:4636` (`close-untyped`), rendered into `tools/workflows/unattended-unit.js@5f7ec26b:720`.
- **What is wrong:** an untyped builder is one spawned without the roles kit. For a unit that should be WONTDO, its prompt now says `commit nothing and say why in why`. That returns `committed: false` with no recognisable opening. The verbs guide says any other `committed:false` stops the loop (`tools/unattended/VERBS.template.md@d2839a44:1566`), and the build Skill says to stop.
- **Consequence:** before this change the builder wrote WONTDO in its pass commit and the run went on. Now one dropped unit halts an unattended run on such an install. No text says who writes the WONTDO status. The reason stays visible and nothing wrong ships.
- **Fix** (the finder's proposal was REJECTED, and this is the skeptic's corrected fix):
  1. Give the return a recognisable opening in `close-untyped`, for example a `why` that opens `WONTDO:`.
  2. In the sources of the verbs guide and the build Skill, before the text on any other `committed: false`, say what the main loop does on such a return. It writes the WONTDO status, with its reason and tail pointer, in the next records commit. It then goes on to the next unit and does not dispatch this one again.
  3. Render the harness, the guide and the Skill.
- **Left-shift gate:** pin the opening in the harness suite, so the prompt and the routing texts cannot drift apart unseen.

### M4. The untyped builder's prompt gives two orders that cannot both be obeyed (id 6)

- **Where:** `tools/workflows/instructions.toml@e4b1cc0e:4636` (`close-untyped`), against `tools/workflows/instructions.toml@e4b1cc0e:4373` (`craft-untyped`). `tools/workflows/unattended-unit.js@5f7ec26b:700` and `:720` send both in one prompt.
- **What is wrong:** the new text says `Leave this unit's status header alone`. The older one says to `CHANGE THE SPEC FIRST as a rev-N bump`, and the rev is a cell of that header.
- **Consequence:** a builder that must diverge and follows the new text changes the spec and leaves its rev unmoved, so the change is not marked. The finder also expected a refused commit. The skeptic found that overstated, because that refusal applies to a spec already CLOSED. The typed prompt has no such conflict, because its builder edits no spec.
- **Fix** (judged SOUND): narrow the text to the status word, for example `Leave the status word of this unit's header alone; a rev bump for a divergence is still yours`. Render `unattended-unit.js`.
- **Left-shift gate:** a suite row on the untyped prompt that wants the rev-bump order and refuses a ban on the whole status header beside it.

### M5. Texts across the repo still say a spec is closed in its own pass commit (ids 8, 17)

- **Where:** the rule changed at `tools/workflows/instructions.toml@e4b1cc0e:4625`. These readers still state the old one:
  - `tools/memory-tree/gen_build_index.py@e4d9ed8c:4117` and `:4155`; the second is printed by check 29
  - `tools/unattended/.unattended.conf.example@8767e7a9:183`, which adopters copy, and `.unattended.conf@eb0ba74f:172`
  - `tools/unattended/VERBS.template.md@d2839a44:319`
  - `tools/check-spec-tokens.py@1b87dc32:131` and `:234`
  - `tools/hooks/README.md@94d362ef:559` and `tools/hooks/scratch-guard.js@67d4cc4e:2429`
  - `tools/unattended/unattended.sh@ad830ba9:13040`, `:20014` and `:20203`
  - `tools/workflows/unattended-unit.js@5f7ec26b:58`, the header comment (id 8)
- **What is wrong:** a spec is now committed as INPROGRESS in the records commit that dispatches its unit, and CLOSED in the records commit after its pass. Unit 4's inventory of what relied on the old rule missed these places.
- **Consequence:** check 29 prints a false reason, that it `grades attended builds only`. The guard and driver comments explain a protection that no longer holds as written. Between the pass commit and the next records commit, the guard keeps admitting product writes for a finished unit, and `read_open_passes` releases the unit's paths later than before. The next person to change either will reason from the wrong rule. No wrong verdict was shown.
- **Grades:** id 17 is medium. Id 8 is low, because it is one comment with no effect at run time.
- **Fix for id 17** (the finder's proposal was REJECTED, and this is the skeptic's corrected fix):
  1. In this build's fix pass, correct the printed line and the docstring in `gen_build_index.py`. Correct the arm that pins that line at `tools/memory-tree/check-memory-hygiene.test.sh@383e7725:5897` with them, or it goes red.
  2. In the same pass, correct both conf files, `VERBS.template.md` with its render `memory/guides/UNATTENDED-VERBS.md`, and `check-spec-tokens.py`.
  3. For the files other sessions own, file an ask that names the `tools/hooks/` and `unattended.sh` lines above and the window between the two commits. Their owners then decide whether a unit whose pass has landed should still admit writes.
- **Fix for id 8** (the finder's proposal was judged INSTANCE-ONLY): reword the comment to `the builder edits no part of the spec, its status header included, and returns why opening DIVERGENCE:`. That cures the cited instance alone. The skeptic's class-level fix also corrects the `tools/hooks/` texts in this build, and the driver comments through the session that owns the driver.
- **Where the two fixes differ:** this report sends the `tools/hooks/` lines to the ask, as id 17's fix does. The build's brief gives `scratch-guard.js` to a sibling session.
- **Left-shift gate:** a check that reds on a tracked source file outside the records which says a spec closes in its own pass or build commit. The search `(its|own|the) (build|pass|own) commit` found these sites. It also matches lines that are correct, so the check needs a narrower pattern.

### M6. The build Skill never says to close the last unit, or a unit reopened by a fix pass (id 15)

- **Where:** `tools/roles/SKILL.template.md@a80d648c:142` (step 1 of `Hosted build`), `:159` (step 5), and the fix-pass text under `Hosted closing review and bar`.
- **What is wrong:** the main loop now sets CLOSED. The Skill orders that only in step 1, for `the unit before it`, so only when another unit follows. Step 5 covers the end of the build for the fold alone. The fix-pass text sets a unit back to INPROGRESS and never says to close it. The unit harness's return does not mention the status either.
- **Consequence:** in an attended build, the last unit and any unit reopened by the closing review can stay INPROGRESS. The Skill then runs the merge bar `after the last unit is terminal`, a state no step produces. The build stays listed as live, asks its units close stay open, and the guard keeps admitting writes. The verbs guide states the rule for unattended runs, and the method's general sentence on the records commit makes a miss less likely.
- **Fix** (judged SOUND): in step 5, order the main loop to set the returned unit's spec to CLOSED, with the date and nothing else, once its return is read. That goes in the next records commit, or in the build's closing records commit where no dispatch follows. Repeat it in one clause after the fix pass. Render `.claude/skills/build/SKILL.md`.
- **Left-shift gate:** a row in the roles render self-test that wants the CLOSED order in step 5 and in the fix-pass text of the rendered Skill.

### M7. No test runs the hold-back in attended mode (id 10)

- **Where:** `tools/workflows/unattended-build.template.js@81da3bf1:3614`. The missing row belongs in the LU2 block of `tools/workflows/unattended-build.test.sh@52434513:4497`.
- **What is wrong:** in attended mode the harness refuses a unit whose `planState` is MISSING. It reads the filtered roster, so held units are skipped. That is right today, but no test covers it: the LU2 rows never set `mode`, and every attended test roster gives each unit a spec.
- **Consequence:** if the loop went back to reading `allUnits`, a fresh attended build with an unspecced later unit would throw after its spec agents had run, and the suite would stay green. The skeptic made that change in a stubbed run and saw the throw.
- **Fix** (judged SOUND): add an LU2 row with `"mode":"attended"` and three MISSING units, whose writer double authors `A-tBFix-1`. Assert no throw, a roster of unit 1 alone, `later` naming units 2 and 3, and `nextAction` naming `inFlight`. The double must also answer the commit agent, as `LU3_R` does. See it red with the loop reading `allUnits`, and raise `FLOOR_ASSERTIONS` by the rows added.
- **Left-shift gate:** that row, in the leg `unattended-build self-test`.

### M8. Unit 4 closes an ask that still has two items open (id 16)

- **Where:** `memory/builds/aLighterUnit/spec/2026-12-23-spec-TOOL-aLighterUnit-4.md@bc33b43f:3`, which says `closes TOOL-aCountedHours-20`.
- **What is wrong:** that ask also lists a `check-spec-tokens --help` that prints usage, and forked or deferred specs named by `--check-specs`. It is accepted only when `each named text is corrected`. Section 3 of the spec leaves both to other sessions. At the reviewed commit, `--help` still prints gate output and no usage line.
- **Consequence:** the diff removes the ask from `memory/backlog/TOOL.md`, so it reads as finished. The spec's hand-off names two sessions and no ask, and no other ask tracks either item. If a session does not deliver its half, no record shows it is owed. Leaving the items out of the unit was by design. Closing the ask was not covered by that.
- **Fix** (judged SOUND): change the verb to `advances TOOL-aCountedHours-20`. Or first file one ask for the two remaining items, name its id in the `hands-off external` edge, and keep `closes`. Then re-render the build index and the backlog.
- **Left-shift gate:** a check in the leg `edges (every declared edge parses, is registered and resolves)` that reds when a spec closes an ask while a `hands-off external` edge names no id.

## LOW

### L1. The spec writers' prompt omits the usual case of who commits the specs (id 9)

- **Where:** `tools/workflows/unattended-build.template.js@81da3bf1:642`, from its source `tools/workflows/instructions.toml@e4b1cc0e:2753`.
- **What is wrong:** the prompt says the specs are committed by `this program's commit stage, or the caller when it pinned subjects`. This diff added a third case, `commitSpecs: false`, and did not add it here.
- **Consequence:** on every un-audited run that follows the guide, each writer is told something untrue about who commits. Its own order, to write and not commit, still holds, so no wrong commit follows.
- **Fix** (judged SOUND): end the clause with `or the caller when it pinned subjects or passed commitSpecs: false`, and render both harness files.
- **Left-shift gate:** a row in `unattended-build self-test` that wants `commitSpecs: false` in the writer's prompt.

### L2. No test places a repair on a held unit (id 11)

- **Where:** `tools/workflows/unattended-build.template.js@81da3bf1:3385`.
- **What is wrong:** when an audit promotes a finding to a unit, the harness checks that the new unit sits beside the one it repairs. This diff made that check read `allUnits`, so a held unit is found. The LU2 rows only place repairs of `none`, which return one line earlier.
- **Consequence:** putting `ordered.some` back would keep the suite green. It would also stop an audited build whose promoted unit repairs a held one. The finder saw this in a stubbed run, and the skeptic confirmed it from the code.
- **Fix** (judged SOUND): beside the row at `tools/workflows/unattended-build.test.sh@52434513:4561`, add a run with the placement `{"unit":"A-tBFix-4","repairs":"A-tBFix-3","order":4}` over the held third unit. Assert that the output lacks `was not placed beside the unit it repairs`. See it red with `ordered.some` restored.
- **Left-shift gate:** that row, in the leg `unattended-build self-test`.

### L3. Nothing checks that the settings file renders after the charter (id 12)

- **Where:** `tools/policy/kit.toml@1667d0e0:79`.
- **What is wrong:** `.claude/settings.json` takes its commit line from `AGENTS.md`, which the playbook kit writes in stage 1. This diff moved the settings row to stage 2 for that reason. No test asserts the order, and `check_stage` accepts any positive integer.
- **Consequence:** with the row back in stage 1, the two files render at the same time. A landing that changes the commit trailer could then write the old one into the settings. The later `settings --check` would catch that, but only when the race is lost.
- **Fix** (judged SOUND): add a small arm to `tools/policy/check_policy.py` that reads both kit descriptors. It reds unless the settings row's stage is greater than the stage of the playbook row that writes `AGENTS.md`. See it red with the row set to 1.
- **Left-shift gate:** that arm, in the leg `policy fixtures`.

### L4. No test reads the list of skipped units on the running-review return (id 13)

- **Where:** `tools/workflows/unattended-build.template.js@81da3bf1:2896`.
- **What is wrong:** when the roster is handed out beside a running review, the return now lists finished units in `skippedTerminal`. Before, it was always empty. The test of that route reads `roster`, `later` and `nextAction` only.
- **Consequence:** putting the empty list back would keep the suite green, and a finished unit would leave the roster with no field saying it was skipped. The value is right today.
- **Fix** (judged SOUND): after `tools/workflows/unattended-build.test.sh@52434513:4556`, add one `has` row asserting `"skippedTerminal":["A-tBFix-1"]` on the same output. See it red with the constant `[]`, and raise `FLOOR_ASSERTIONS` by one.
- **Left-shift gate:** that row, in the leg `unattended-build self-test`.

review-shape kind=diff-review round=1 intensity=full at=synth raw=17 confirmed=16 refuted=0 merged=1 unverified=0 blocker=0 high=1 medium=10 low=5 agents=11 out-tokens=103963 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=1 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/roles/agents/gov-builder.agent.md:15 | medium | medium | confirmed | The diff changed the first `never` from `edits a spec beyond its status header` to `edits a spec` and kept the label `scratch-guard.js role arm`. The render .claude/agents/gov-builder.md prints `edits a spec — enforced by scratch-guard.js role arm`. In checkRoleWrite, for class 'spec', `builder` is true for a product role on a routed target, and the function returns null when checkStatusOnlyEdit holds. checkStatusOnlyEdit accepts a one-line change of the status word and date. So the one spec edit this unit newly forbids is admitted while the role file calls it enforced. A later clause on the same line says `the role arm admits a status edit`. The builder prompt does tell the builder to leave the header alone, so the effect is a false enforcement label and not an open hole. The proposed split makes both labels match the hook. | sound | rule-stated-with-no-check-that-fails | class:rule-stated-with-no-check-that-fails |
| 2 | correctness | tools/workflows/unattended-build.template.js@81da3bf1:1381 | high | medium | confirmed | I cut deriveLaterUnits from the rendered harness and ran it over A (order 1, spec, READY), B (DONE) and C (order 3, no spec) with started=[B]. It printed C waiting for A. `started` holds only `inFlight` plus units whose planState opens with DONE, and --plan prints DONE only for CLOSED or WONTDO, so a deferred unit reads READY. print_start_line skips a deferred unit through check_unit_deferred, so it is no blocker there and never appears as in flight. The function is absent at the base, so this diff introduced the defect. By the documented rule, an unspecced unit behind a deferred one is held on every repeat call. I grade it medium: the run stalls visibly, `later` names the blocker, build-complete refuses a false close, and a caller can still pass an explicit `parents` list to get past it. No wrong result ships. Passing the deferred ids and joining them into `started` cures both default and named parents, and --plan already prints the DEFERRED status the caller needs. | sound | - | class:two-answers-to-one-question |
| 3 | correctness | tools/roles/agents/gov-builder.agent.md:15 | low | - | refuted | duplicate of id=1: same line, same clause, same admitted status-only edit in the role arm, and the same proposed split. The underlying claim is true and is confirmed there. | sound | - | - |
| 4 | seams | tools/workflows/unattended-build.template.js@81da3bf1:1407 | medium | medium | confirmed | laterAction says only to read --plan and `call this harness fresh with inFlight`; it has no branch on specAudit. It is appended to the final hand-out and to the CONVERGING-alongside return. Without the arguments, `round` defaults to 1, the subject is `<slug>-spec-set-r1`, and auditUnits is all of `ordered`. The driver refuses a round on a terminal subject (fail 37), and the harness throws on terminalSubject only after the audit has run. That throw points at `promotedIds` or `--chain-verdict` ids, not at the newly specced units. The VERBS DUE paragraph and help/parallel-passes.md omit the condition too; only tools/workflows/README.md states it. The cost is one wasted audit and a recoverable throw, so medium. The fix covers laterAction and VERBS but leaves the help page, which the claim itself names, giving the same incomplete order. Its fixed `roundNo + 1` is also the round the promoted-units sentence of the same nextAction names, so the two calls could share one subject. | instance | - | class:two-answers-to-one-question |
| 5 | seams | tools/workflows/instructions.toml@e4b1cc0e:4636 | medium | medium | confirmed | The new close-untyped text (tools/workflows/instructions.toml@e4b1cc0e:4636, rendered in unattended-unit.js and sent at :720) says 'commit nothing and say why in `why`' and names no prefix. The return sets `diverged` only when `why` opens `DIVERGENCE:`, so this one is a bare committed:false. UNATTENDED-VERBS.md:1566 says 'Any other `committed:false` stops the loop', and build SKILL step 6 says to stop and bring the why to the owner. The base text had the builder write WONTDO itself in its pass commit, so the loop went on. No guide or Skill text names a WONTDO return or who writes that status. The effect is contained: the run halts with the reason visible, and nothing wrong ships. On the fix: its first option sets `diverged`, but that route has the spec-writer role revise the spec through a rendered handoff and then dispatches the same unit again. An install with no roles kit has no such role, and a WONTDO unit must not be dispatched again. Only its second option cures the case. | unsound | - | class:amendment-leaves-its-other-half-standing |
| 6 | seams | tools/workflows/instructions.toml@e4b1cc0e:4636 | medium | medium | confirmed | unattended-unit.js sends craft-untyped (:700) and close-untyped (:720) in the same untyped prompt. The first orders 'CHANGE THE SPEC FIRST as a rev-N bump with its section 9 line'; the second now says 'Leave this unit's status header alone'. The rev is a cell of the `**Status:**` line, as in unit 4's own spec: 'CLOSED · rev-3 · date'. The base text ordered a header edit, so this diff introduced the conflict. One claimed consequence is overstated: the refusal in help/deviation-close.md fires for a spec already CLOSED at HEAD or its first parent, and this spec is INPROGRESS during the pass. The unmoved rev, with a spec change not marked by it, remains a reachable result. Narrowing the text to the status word removes the conflict; the typed prompt has none, because its builder edits no spec. | sound | - | class:amendment-leaves-its-other-half-standing |
| 7 | seams | tools/roles/agents/gov-builder.agent.md:15 | medium | medium | confirmed | The diff changed the first `never` from 'edits a spec beyond its status header' to 'edits a spec' and kept `scratch-guard.js role arm` as enforcer. .claude/agents/gov-builder.md:104 renders it as 'enforced by scratch-guard.js role arm'. In tools/hooks/scratch-guard.js@67d4cc4e:2172-2180, a product-writing role editing a spec its card routes gets `return null` when checkStatusOnlyEdit holds, so a status-and-date edit is admitted. tools/hooks/scratch-guard.test.sh@b158dffb:1277 pins that admission for gov-builder. The fourth `never` on the same line also says the arm admits a status edit. The label is therefore false for exactly the edit unit 4 withdrew. The effect is contained, since the prompt still tells the builder not to make it. The proposed split uses the `unenforced — <why>` form that R13 accepts, and it matches what the arm does. | sound | - | class:rule-stated-with-no-check-that-fails |
| 8 | seams | tools/workflows/unattended-unit.js@5f7ec26b:58 | low | low | confirmed | tools/workflows/unattended-unit.js@5f7ec26b:58-59 still reads 'the builder makes one spec edit, the status flip, and returns `why` opening `DIVERGENCE:`'. The same file's close-typed now says to leave the spec alone, its status header included, and craft-recorded says 'you do not edit it'. The diff made the comment stale; it is a comment with no run-time effect. The fix cures only this comment. The same retired contract, that a spec goes terminal in its own pass commit, still stands at tools/hooks/scratch-guard.js@67d4cc4e:2429-2430, tools/hooks/README.md:559, and tools/unattended/unattended.sh@ad830ba9:13040 and :20014. | instance | - | class:retirement-inventory-misses-readers-by-value |
| 9 | seams | tools/workflows/unattended-build.template.js@81da3bf1:642 | low | low | confirmed | The spec-each prompt at line 642, and its source at tools/workflows/instructions.toml@e4b1cc0e:2753, name only 'this program's commit stage, or the caller when it pinned `subjects`'. The header at line 112 has the third case, `commitSpecs: false`. Line 2000 takes that route with no commit agent, and UNATTENDED-VERBS.md:1482 tells un-audited runs to pass it. This diff added the argument, so it made the clause incomplete. AUTHOR ONLY still holds, so no behaviour changes. The fix edits the source and renders both harness files; a grep found no other prompt carrying the clause. | sound | - | class:amendment-leaves-its-other-half-standing |
| 10 | verification | tools/workflows/unattended-build.template.js@81da3bf1:3614 | medium | medium | confirmed | The LU2/LU3 block never sets `mode`, and `build_args_lu2` leaves it out. Every other roster with mode attended carries `specAudit` and pinned subjects, and the finder's list of them matches my grep. I ran the built harness in node with a stub agent, attended, with three MISSING units. It returned roster [A-tBFix-1], `later` naming units 2 and 3, and text naming `inFlight`. With the attended loop changed to read `allUnits`, the same call threw 'attended mode refuses A-tBFix-2 — `--plan` grades it MISSING'. The LU2 rows run unattended and skip that loop, so none would go red. Behaviour today is right; the gap is in the check of a path this diff introduced. The proposed row tells the two versions apart, provided its double also answers the commit agent, as `LU3_R` does. | sound | - | gate:unattended-build self-test |
| 11 | verification | tools/workflows/unattended-build.template.js@81da3bf1:3385 | low | low | confirmed | Line 3385 reads `allUnits.some`, and the diff changed it from `ordered.some`. The only LU2 rows with placements over the new rosters use `repairs: none` (orders 3 and 4), and that case returns one line earlier, so they never reach this read. With `ordered.some` restored, a repair of the held A-tBFix-3 returns true at that line and is reported as misplaced. With `allUnits`, order 4 equals 3 + 1 and is accepted. I read this from the code and did not run the mutant. The current behaviour is right and only the check is missing. The other changed read, the `orderById`/`maxOrder` loop, is covered by the order 3 row, so the proposed row closes the remaining one. | sound | - | gate:unattended-build self-test |
| 12 | verification | tools/policy/kit.toml@1667d0e0:79 | low | low | confirmed | The diff moves the row from stage 1 to stage 2 because playbook/kit.toml writes AGENTS.md at `stage = 1`. `run_writes` in regen.py runs one stage's items in a ThreadPoolExecutor, so the order matters. `check_stage` accepts any positive integer. My grep of check_policy.py found no assertion on a descriptor's stage, and its settings cases call the verb directly. A revert would therefore be caught only when the race is lost, by the row's `settings --check`. That check contains the effect, so this is a small gap in checking and not a wrong result. The proposed arm compares the two descriptors directly and goes red at stage 1. Of the kit.toml stage comments I read, this row is the only one that states a dependency on a stage 1 output. | sound | - | gate:policy fixtures |
| 13 | verification | tools/workflows/unattended-build.template.js@81da3bf1:2896 | low | low | confirmed | Template line 2896 now returns `skippedTerminal: alongside ? skippedDone : []`; the base had the constant `[]` on that return. A grep of unattended-build.test.sh finds the field read only at 903, 1368, 4347, 4523 and 4526, all on other returns. The LU2 run of the CONVERGING route with `blocks: no` asserts `roster`, `later` and the nextAction text only, so restoring `[]` would leave those rows green. The gap is in test coverage; the shipped value is right. Judged from source, the suite was not run. The fix's row reads the field on the output that produces it, with unit 1 DONE. | sound | - | gate:unattended-build self-test |
| 14 | intent | tools/workflows/unattended-build.template.js@81da3bf1:1356 | high | high | confirmed | `deriveLaterUnits` defaults parents to every unit of a lower `order`, and drops only ids in `inFlight` or with a DONE planState. In unattended.sh, `--plan` maps only CLOSED\|WONTDO to DONE, so a DEFERRED spec keeps its bare grade and still counts as not started. The dispatch order gate does the opposite: `check_unit_deferred` lets a deferred sibling through as one that `does not hold back` the unit. So after `--rescope --act defer`, a later unspecced unit with no explicit `parents` stays in `later` on every call. The verbs guide tells the run that such a unit waits, and gives no way out for a deferred parent. The base harness specced it. Unit 2's spec does not name the case. The stall is loud, since build-complete refuses, but it blocks the partial-landing route. The proposed fix corrects the harness default, but the new input works only if callers are told to pass it. The rule `terminal or in flight` also stands in the verbs guide, the /build Skill, the method and the help page, and the fix leaves those texts unchanged in its main form. | instance | parser-drops-rows-it-cannot-place | class:two-answers-to-one-question |
| 15 | intent | tools/roles/SKILL.template.md:142 | medium | medium | confirmed | The builder prompt now says to leave the status header alone because the main loop sets CLOSED, where the base had the builder set it in the pass commit. In tools/roles/SKILL.template.md the only order to do so is step 1 of `Hosted build`, `the fold and CLOSED status of the unit before it`, which runs only when another unit is started. Step 5 covers the case with no next dispatch for the fold alone. The fix-pass text in `Hosted closing review and bar` sets a unit back to INPROGRESS and never says to close it. The return in unattended-unit.js carries no status order in `nextAction`. The verbs guide does state it (`the last unit's fold and status ride the build's closing records commit`), but in the unattended text, and the Skill does not repeat it. The method's general sentence about the records commit `between passes` makes a miss less likely, so the effect is contained. I did not trace the position engine's reading of trailers; the finding stands without it. The fix covers both places where the order is missing. | sound | - | class:amendment-leaves-its-other-half-standing |
| 16 | intent | memory/builds/aLighterUnit/spec/2026-12-23-spec-TOOL-aLighterUnit-4.md:3 | medium | medium | confirmed | The ask in aCountedHours/BACKLOG.md names `a check-spec-tokens --help that prints usage, and forked or deferred specs named by --check-specs`, and accepts only when `each named text is corrected`. Section 3 of the unit 4 spec leaves both out, yet its header says `closes TOOL-aCountedHours-20`, and the diff removes that row from memory/backlog/TOOL.md. TEMPLATE-SPEC.md defines `closes` as resolving the ask and `advances` as moving it without finishing it. I ran `check-spec-tokens.py --help` in the worktree: it printed BUDGET WARN gate lines, and a search of its output for `usage:` found none. The `hands-off external` edge names two sessions and no ask id, and my searches of the build's records and the BACKLOG files found no other ask that tracks either item. Leaving the two items out is by design; the closing verb is not covered by that. Either form of the fix keeps the open items on record. | sound | - | class:orchestrator-hand-off-owed-a-disposition |
| 17 | intent | tools/workflows/instructions.toml@e4b1cc0e:4625 | medium | medium | confirmed | Introduced here. At the base, instructions.toml's close-typed.p1 and close-untyped.p1 ordered the builder to set CLOSED 'IN THAT SAME COMMIT'. The diff replaces both with 'the main loop sets it to CLOSED in its next records commit'. None of the cited readers was touched (diff --stat over tools/hooks, gen_build_index.py, unattended.sh and .unattended.conf.example shows no change). At the tip I read the old rule as still-true fact at tools/memory-tree/gen_build_index.py@e4d9ed8c:4117 and 4155 (the latter printed by check 29 when nothing is graded), .unattended.conf.example:183, hooks/README.md:559, tools/hooks/scratch-guard.js@67d4cc4e:2429, and tools/unattended/unattended.sh@ad830ba9:13040 and 20014. The third driver site's stale sentence is at 20203, a few lines above the cited 20210. The printed reason is wrong: VERBS.template.md now puts the next unit's INPROGRESS status in the records commit, and this build's own history shows specs committed INPROGRESS at e66813fe6f, 75958e1a3d, a380ddc358 and eb3bc2ce05, each closed only in a later records commit. The guard admits on INPROGRESS and does not ask whether the pass committed, so it keeps admitting product writes until the next records commit. The impact is slightly overstated for read_open_passes: its status release is delayed to the records commit, not lost. The effect is contained: one misleading line, stale rationale and a longer window, with no wrong verdict shown. FIX: unsound as written. tools/memory-tree/check-memory-hygiene.test.sh@383e7725:5897 greps the printed sentence verbatim, including 'goes OPEN to CLOSED in its build commit, so this check grades attended builds only', so correcting gen_build_index.py alone turns that arm red. It also leaves the same claim in VERBS.template.md:319-320 (a file this diff edits) and its render, .unattended.conf:172, and tools/check-spec-tokens.py@1b87dc32:131-132 and 234. | unsound | retirement-inventory-misses-readers-by-value | class:retirement-inventory-misses-readers-by-value |
