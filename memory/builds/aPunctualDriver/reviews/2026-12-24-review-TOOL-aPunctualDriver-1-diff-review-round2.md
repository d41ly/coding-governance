**Serves:** diff-review TOOL-aPunctualDriver-1 TOOL-aPunctualDriver-2 TOOL-aPunctualDriver-3 TOOL-aPunctualDriver-4 TOOL-aPunctualDriver-5 TOOL-aPunctualDriver-6
**Caused-by:** TOOL-aPunctualDriver-1

# Diff review, round 2: aPunctualDriver, the fix pass after round 1 and the two commits that close unit 4

Node `a` · 2026-12-24 · Tier-2 · on `branch/focused-bell-ce5720` · adversarial fan through `tier2-review.js`: 5 finder lenses, 5 skeptic batches, then this synthesis. The product changes are in three commits:

- `d5b3944138`: the fix pass. It adds test arms and corrects one preflight line.
- `1d672ac1c1`: closes unit 4. It makes `policy check` a fast leg (one that runs at every unit's pass), on a new cost row, with its ceiling raised from 120 s to 180 s. (PINNED 2026-12-24)
- `2dd9b311a4`: splits the rows of the owner-only list without a tab `IFS`.

Line refs are pinned to blobs at the reviewed sha `2dd9b311`.

**Reviewed range:** `5de7c367ce3a7c4d854d533a616b64de7e940ac8...2dd9b311a4d4e2af5490542dbacdecf84c68c944`. **ROUND 2.**

## Verdict: CLEAN WITH FIXES

**Two items should stop the push until they are fixed: H1 and M1.** M2 should not.

- **H1 (HIGH):** the cost recorded for `policy check` is the fastest of 25 runs, in a file that means the slowest. Three checks pass because of it, and the leg's ceiling is too low.
- **M1 (MEDIUM):** the HIGH ask `TOOL-aCountedHours-12` was closed on that number, and nothing open tracks the debt.
- **M2 (MEDIUM):** the new test arms were added without re-pricing the suites' time budgets.

There is no blocker. No confirmed finding shows an owner-only write admitted, a policy verdict wrong, or a failed read taken as "nothing changed". No finding was confirmed against the new row split of the owner-only list.

The skeptics did not agree on the push. For H1, the skeptic of id 6 (HIGH) said to stop it, and those of ids 2, 3, 4 and 7 (MEDIUM) said it need not stop. For M1, the skeptic of id 5 said to settle it before the push, and that of id 8 said it need not stop. This report says stop for both. The push would publish a measurement its own text contradicts, and a closed HIGH ask that rests on it. Both can be corrected without touching the driver.

## Review shape

Intensity **full** · raw **9** · confirmed **8** · refuted **0** · merged **1** · unverified **0** (0 uncertain) · precision **1.00**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 0 | 0 | 1 | 0 | 0 | 1.00 |
| correctness | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated, by item: **0 BLOCKER · 1 HIGH · 2 MEDIUM · 0 LOW** (3 items).
Adjudicated, by raw confirmed finding: **0 BLOCKER · 1 HIGH · 7 MEDIUM · 0 LOW** (8 findings).

Every finding keeps its binding grade.

### Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 5/5 returned, 0 DIED.
- Verdict hygiene: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 1 duplicate refutation counted as a merged confirmation, 0 spurious verdicts discarded, 0 duplicates.
- The merged one is id 1, from the security lens. The appendix shows it as `refuted` because the skeptic folded it into id 2 as the same defect. The skeptic found its facts to hold.
- Fixes on confirmed findings: 7 judged sound, 0 judged UNSOUND, 1 judged INSTANCE-ONLY (it cures the cited instance and leaves its class standing), 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 3 RE-GRADED by the skeptic (ids 2, 4 and 7, from high to medium).
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: 3 spec documents supplied as `specs`, beside the range's commit messages.
- Checklist: 74 items, acquired by the harness from `--for-diff` over the range, each assigned to exactly one of 5 lenses: security 15, correctness 15, seams 15, verification 15, intent 14.
- By design: the caller's byDesign, and 1 invariant from the checklist's by-design block.
- Shown to synthesis: 0 refuted findings and 0 same-address pairs, so there is no twin to flag.
- Dispositions: unclassed is `refuse`. 74 class slugs were handed, and 258 leg names were read from `tools/gate-legs.json`.

No lens or batch died, so the finding set is not cut short by a lost agent.

## Is each round 1 item closed?

This table is the synthesis's reading of the diff and the build's records, beside the confirmed findings. The breaks "seen red" are the unit 4 ledger's account, and this synthesis did not run them again.

| round 1 item | closed? | what the range does |
|---|---|---|
| M1 · the harness drops the FORKED and DEFERRED lines | **not fixed, tracked** | No code changed. The item is filed as the open ask `TOOL-aPunctualDriver-7`, graded MED. |
| M2 · two card tests could be cut unseen | yes | Two arms use round 1's corrected cards. The ledger says each went red with its own test cut. |
| M3 · "main changed nothing" also passed on a failed read | yes | All four arms go through `check_main_unchanged`, which holds the five assertions round 1 asked for. |
| M4 · no fixture where the added-key check compares nothing | yes | The four sub-cases of `RC_UNCOMPARED`. A kit in no repository stays untested, as round 1's fix allowed. |
| M5 · the hand-off check's failed reads had no arm | yes | Four cases: `unresolved`, `norange`, `nopaths` and `rootless`. |
| M6 · a HIGH ask read as done while half was open | **in form only** | `closes` moved to unit 4, as asked. Unit 4 then closed on the picked reading: M1 below. |
| L1 · the pattern test had no fixture | yes | The sub-case `added-under-own-glob`. |
| L2 · preflight called DEFERRED specs live | yes | The line now says `DEFERRED spec(s), none being live,` and has an arm. |

## HIGH

### H1. The cost row of `policy check` holds the fastest of 25 runs, not the slowest (ids 2, 3, 4, 6, 7)

**Should stop the push.**

- **Where:** `tools/run-gates/ceiling-evidence.txt@3f813fed:128`. The ceiling taken from it is at `tools/gate-legs.json@9e22204d:1821` and `tools/policy/kit.toml@73a8ffb1:96`.
- **What is wrong:** the file's header defines a row as the recorded maximum per gate leg and node. The new row holds 46.8 s and says it was `chosen as the first of 25 completed runs at or under 48.7 s, the other 24 took 53.8 to 171.0 s`. Unit 4's spec gives 48.7 s as the most the leg may cost before another fast leg is dropped, and says a higher reading is recorded as a deviation. So the reading was picked by the answer it had to give. Deviation 11 discloses the slow runs, yet calls 46.8 s the leg's "worst reading".
- **Consequence:** three checks pass on a number that is not the maximum. The skeptics replayed two of them with other costs:

| cost given to `policy check` | what the pass-leg rule answers |
|---|---|
| 46.8 s, as recorded | selected; 29 legs sum to 598.1 s of 600 s (PINNED 2026-12-24) |
| 53.8 s, the next fastest run | selected, but `hook destinations` drops out; the declared legs sum to 605.1 s, a warning |
| 171.0 s, the slowest run | `over-cap`; the budget check fails twice, on the 120 s cap and on 722.3 s against the 690 s limit (PINNED 2026-12-24) |

  - **The ceiling is too low.** The margin rule asks for the maximum plus max(120 s, 1.0 x the maximum). That is 166.8 s for 46.8 s, but 342 s for 171.0 s. The shipped 180 s is 9 s above a healthy run already seen. (PINNED 2026-12-24)
  - **It has already killed runs.** One skeptic found three kills of this leg in the run records of two sibling worktrees, at 181.9, 181.3 and 182.3 s, with 6 to 8 other gate processes running.
  - **A later honest reading can red another build.** A row only rises. If the runner admits a reading above 48.7 s, `pass_legs.py --check` reports drift. The runner sets loaded readings aside, so this needs a run with no other gate work beside it.

  All of these fail closed: a false red or a slow pass, never a false green on policy. The old 120 s ceiling killed the leg more often, so going back to it is no remedy. (PINNED 2026-12-24)
- **The strongest counter-argument:** all 25 runs were on a node other sessions were loading, so 171.0 s may overstate the leg. An older record shows 13.0 s. That calls for a clean measurement and does not justify the lowest of 25.
- **Fix (judged SOUND by a skeptic on all five findings):**
  1. Record a reading that its result did not select. Either take a series on a quiet node and record its maximum, or record 171.0 s with `GOV_NODE=a python tools/run-gates/derive-ceilings.py --write --observed 'policy check=171.0' --how '<conditions>'`.
  2. Set the ceiling to at least 342 s in both `tools/gate-legs.json` and `tools/policy/kit.toml`. That passes `derive-ceilings.py --check` with the row at 46.8 s or at 171.0 s. (PINNED 2026-12-24)
  3. Run `pass_legs.py --apply` and accept its answer. If the leg reads `over-cap` or displaces another leg, leave `policy check` out of the fast legs, mark AC3 as not met, and make the leg cheaper first.
  4. Correct the Reason line of deviation 11 and the AC3 entry of the unit 4 ledger.
  5. Prove it in a scratch copy: with the row at 171.0 s and the ceiling still 180 s, both `derive-ceilings.py --check` and `pass_legs.py --budget` must go red. (PINNED 2026-12-24)

  Two notes from the synthesis's reading of the code and of `HEAD`. A quiet maximum under 46.8 s will be refused, because the file only rises, so lower the row first with `--write --reset 'policy check'`. The row, the ceiling and the deviation's Reason line stand unchanged at `124d06b7d1`, where unit 4's spec (rev-3) also repeats the "worst reading" sentence and needs the same correction.

  One finder offered to keep 46.8 s and add a deviation. The skeptic says that only discloses the problem.
- **Left-shift gate:** make `derive-ceilings.py --observed` take every reading of a series and write the maximum itself. It should also flag, and not refuse, a `--how` text that states a longer time than the reading, since existing texts mention other numbers for good reasons. The leg `leg ceilings clear their evidenced maximum` cannot catch this, because it reads only the row.
- **Grades:** id 6 is HIGH and ids 2, 3, 4 and 7 are MEDIUM, all as bound. The four MEDIUM skeptics weighed that the row discloses the choice and that the effect is a false red.

## MEDIUM

### M1. A HIGH ask is closed on the picked reading, and the raised ceiling points at that closed ask (ids 5, 8)

**Should stop the push, together with H1.**

- **Where:** `memory/builds/aPunctualDriver/spec/2026-12-23-spec-TOOL-aPunctualDriver-4.md@38316eee:3` and `memory/builds/aPunctualDriver/build/2026-12-24-build-TOOL-aPunctualDriver-4-deviation-11.md@6032b8c7:14`.
- **What is wrong:** two records rest on the number in H1.
  - Unit 4 is CLOSED and `closes TOOL-aCountedHours-12`, because `pass_legs.py --report` reads `selected`. It reads so only at the picked cost. At 171.0 s it reads `over-cap`.
  - Deviation 11 is classed `Risk: loosening`, and its follow-through is `ask TOOL-aCountedHours-12`. The same commit closes that ask. The ask also says nothing of this leg's cost or ceiling.
- **Consequence:** the HIGH ask is gone from `memory/backlog/TOOL.md`. Once H1 corrects the row, the leg may leave the fast set. A build that adds an owner-only key would then hear of a missing reader only at the full bar, which is what the ask set out to end. No open ask would say so, or track the raised ceiling and the missing quiet measurement. Correcting the cost row alone does not cure this.
- **Fix (judged SOUND by a skeptic on both findings):**
  1. File a new ask: measure `policy check` on a quiet node, then derive its ceiling and its fast-leg status again. Point deviation 11's follow-through at it.
  2. If the leg does not read `selected` on an honest maximum, do not leave `TOOL-aCountedHours-12` closed on this row. Set unit 4 back to INPROGRESS until it does, or let the new ask carry the fast-leg half and name it in unit 4's spec.
  3. Correct the Reason line of deviation 11, as in H1.
  4. Render the backlog, `memory/LIVE.md` and the build README again.
- **Left-shift gate:** a check over deviation records that refuses a `Follow-through: ask <id>` whose ask is closed or absent from the backlog. The `memory hygiene` leg is a natural home, since it already reads these records.
- **Grades:** ids 5 and 8 are both MEDIUM, as bound. The effect is on tracking, not on what a run may write.

### M2. The new test arms were added without re-pricing the suites' budget rows (id 9)

**Need not stop the push.**

- **Where:** `tools/policy/check_policy.py@fe7fbd46:4884`, the `RC_UNCOMPARED` sub-cases. The rows left as they were are in `tools/run-gates/selftest-budgets.txt@974dbcd3`: line 111 for `policy fixtures` and lines 172 to 174 for driver shards 4, 5 and 6.
- **What is wrong:** the fix pass adds five sub-cases to `policy fixtures`, and each builds a repository. It adds 31 assertions to the driver suite and raises the floors of shards 4, 5 and 6, with four hand-off cases that each build a split repository. The project's rule is that a commit which raises a suite's floor re-measures its budget row or says why not. The range does neither. The unit 4 ledger says the cost added to `policy fixtures` was not checked, and does not mention the shard rows.
- **Consequence:** the rows still price the suites as they stood before these arms. The `policy fixtures` row is 2315 s against a 2420 s ceiling, and an earlier recorded run of that leg timed out at 2420.7 s. A later loaded run can time out at a commit that did not touch the suite. These are held self-test legs, so no shipped behaviour changes. Nobody has measured the added cost. (PINNED 2026-12-24)
- **Fix (the finder's proposal was judged INSTANCE-ONLY; this is the skeptic's class-level fix):**
  1. Time the whole `reader-coverage-added` case by direct call, with every `RC_ADDED` and `RC_UNCOMPARED` sub-case. Add that time x1.5 to the `policy fixtures` row as a `PINNED proxy`, the file's form for a cost not read from a whole run.
  2. For driver shards 4, 5 and 6, time every block this build added since the rows were last written, not only the fix pass's. Add a proxy to each row.
  3. Compare the new `policy fixtures` figure with that leg's ceiling in `tools/gate-legs.json`.
  4. Have the main loop re-price from its first reading of each leg run alone.

  The finder proposed timing only the five new sub-cases and the new shard blocks, or stating in the ledger why each row holds. That cures the cited instance alone: the row also lacks the earlier sub-cases of the same case, added by `68bdc6b03e` after the row's last edit.
- **Left-shift gate:** in the leg `every held leg is budgeted, every budget row resolves`, refuse a commit that raises a `FLOOR_` pin while that suite's budget row is unchanged and no record says why. The class is already on file as `memory/gotchas/budget-row-not-remeasured-after-added-arms.md`.

review-shape kind=diff-review round=2 intensity=full at=synth raw=9 confirmed=8 refuted=0 merged=1 unverified=0 blocker=0 high=1 medium=7 low=0 agents=11 out-tokens=147194 trigger=opt-in shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=- count=1 state=-

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/run-gates/ceiling-evidence.txt:128 | medium | - | refuted | duplicate of id=2. Same row (ceiling-evidence.txt:128), same defect (a cost chosen because it fits under 48.7 s, stored where the recorded maximum belongs) and same consequence. Its facts hold: the row says 24 of 25 runs took 53.8 to 171.0 s, and deviation 11 calls 46.8 s the 'worst reading' while its own Evidence line gives 171.0 s as the slowest. Its extra point is that the 180 s ceiling leaves 9 s over a run already seen. That follows from the same row, because derive-ceilings.py --check computes the required headroom from it. | sound | - | - (PINNED 2026-12-24) |
| 2 | correctness | tools/run-gates/ceiling-evidence.txt:128 | high | medium | confirmed | The row is new in this diff; the base has no 'policy check' row. At 2dd9b311 it holds 46.8 and says it was 'chosen as the first of 25 completed runs at or under 48.7 s, the other 24 took 53.8 to 171.0 s'. The file header calls each row 'the recorded maximum per gate leg and node', and the check_pass_budget docstring says 'a cost row is the worst reading on record'. I loaded pass_legs.py and its inputs from that sha in scratch and called check_pass_budget and derive_pass_legs. At 46.8 the leg is selected, with 29 legs at 598.1 s. At 53.8 the sum is 605.1 s (WARN) and 'hook destinations' goes over-budget. At 120.5 the leg is over-cap and the budget check fails. At 171.0 it fails twice, on the cap and on 722.3 s against 690 s. So the green depends on the selected minimum, and a later admitted reading above 48.7 s would displace 'hook destinations' and turn --check red. Deviation 11 records only the ceiling change. Graded medium, not high: the selection is stated in the row and in the AC3 ledger entry, the readings were taken under load, and pass-leg-evidence.txt holds a last reading of 13.0 s, so the quiet cost may fit. The effect is limited to pass timing, a possible kill at the ceiling that reds, or a later --check red. No owner-only write is admitted and no policy verdict is wrong. It should not stop the push. The fix's main path (an unselected reading, then --apply and accept the answer) cures the row, and derive-ceilings --check then forces the matching ceiling. Its last fallback, keeping 46.8 s with a deviation, only discloses the problem. | sound | - | new:picked-reading-recorded-as-the-maximum (PINNED 2026-12-24) |
| 3 | correctness | tools/gate-legs.json@9e22204d:1821 | medium | medium | confirmed | The diff moves the `policy check` ceiling from 120 to 180 in tools/gate-legs.json and tools/policy/kit.toml. Deviation 11 justifies this as '120 s above its worst reading', using 46.8 s, while its own Evidence line gives a slowest run of 171.0 s. ceiling-margin.txt declares 120 / 1.0, and cmd_check needs ceiling >= max + max(120, 1.0 x max). That is 166.8 s on the 46.8 s row and 342 s on a 171.0 s reading. The impact has already been observed. In the run records of two sibling worktrees whose kit.toml holds the 180 s ceiling, both based on the merge 124d06b7d1, pass-leg runs killed this leg with rc 124. fix-commits-78021e was killed at 181.9 s and its retry again at 181.3 s; fix-gate-tools-cd040a was killed at 182.3 s. The runner's census counted 6 to 8 foreign gate processes during those runs. Counter-argument weighed: the tool deliberately sets contended readings aside, so 171.0 s need not argue a ceiling. The deviation still states a false 'worst reading', and the kill does happen. It fails closed and the base's 120 s was tighter, so it is contained and need not stop the push. Fix: raising both declarations to 342 s or more clears --check with the row at either value, and the probe is correct (180 is refused with the row at 171.0). If the row itself is also raised to 171.0, `pass_leg` must come off, as id 4 says. | sound | - | new:picked-reading-recorded-as-the-maximum (PINNED 2026-12-24) |
| 4 | seams | tools/run-gates/ceiling-evidence.txt:128 | high | medium | confirmed | The row at ceiling-evidence.txt:128 says it was 'chosen as the first of 25 completed runs at or under 48.7 s, the other 24 took 53.8 to 171.0 s'. The file header calls the column 'the recorded maximum per gate leg', and the pass_legs.py docstrings call it the evidenced maximum and 'the worst reading on record'. Spec 4 says a reading above 48.7 s is to be recorded as a deviation, not re-rolled until one fits. I replayed derive_pass_legs on the files at 2dd9b311. At 46.8 s, 29 legs are selected at 598.1 s. At 53.8, 62.1 and 76.2 s `hook destinations` is dropped. At 102 s `writing practice` is dropped too. At 121 and 171 s `policy check` is over-cap. With the field unchanged and the row at 171, check_pass_budget fails twice: over the 120 s cap, and a 722.3 s sum over the 690 s limit. The cited runner readings (101.982, 76.162, 63.063, 62.083 s ok; 121.8 and 124.96 s timeouts) are in the run records. So the green selection and budget checks rest on a selected value. I grade it below the finder's high for four reasons. The row discloses the selection openly. The tool's design sets contended readings aside, and every runner reading I found has a foreign count above 0, so the predicted `--write` drift needs a reading at foreign 0. The README says such drift is cured by --regen or the landing and is never a leg's red. The effect is a mis-sized fast set and false reds, with no unsafe write admitted. It should be corrected but does not by itself have to stop the push: the previous 120 s ceiling killed this leg more often. Fix: recording 171.0, raising the ceiling to 342 s and running --apply leaves the row, ceiling, cap and budget consistent, and other rows already record loaded runs. It costs the unit its fast leg, which the fix states, and it offers a cheaper-leg or quiet-series route. The left-shift should flag rather than refuse, because existing --how texts legitimately mention other numbers. | sound | - | new:picked-reading-recorded-as-the-maximum (PINNED 2026-12-24) |
| 5 | seams | memory/builds/aPunctualDriver/spec/2026-12-23-spec-TOOL-aPunctualDriver-4.md:3 | medium | medium | confirmed | The records are as claimed at 2dd9b311a4. Unit 4's header reads `CLOSED ... closes TOOL-aCountedHours-12`. memory/backlog/TOOL.md has 0 rows for that ask; at the base it was INPROGRESS / HIGH under unit 4. The range also removes aPunctualDriver's row from memory/LIVE.md. Deviation 11 (Risk: loosening) gives `ask TOOL-aCountedHours-12` as its follow-through, so its only pointer is an ask the same commit closes. A search of the backlogs for `policy check` found no other open ask that carries the leg's cost or the raised ceiling. Strongest counter: round 1's M6 fix said the ask stays open until `pass_legs.py --report` reads `selected`, and by the letter it does. But I ran derive_pass_legs in memory over the reviewed files: `selected` at 46.8 s, `over-cap` at 121 s and 171.0 s. The closing condition therefore holds only on the picked reading of id=6. This is not a duplicate: the follow-through to a closed ask is a separate records defect, and correcting the cost row does not cure it. Medium because the effect is on records and tracking, not on what a run may write. Settle it together with id=6 before the push. | sound | - | class:amendment-leaves-its-other-half-standing |
| 6 | verification | tools/run-gates/ceiling-evidence.txt:128 | high | high | confirmed | Line 128 of ceiling-evidence.txt holds 46.8 s, and its own text says it was `chosen as the first of 25 completed runs at or under 48.7 s, the other 24 took 53.8 to 171.0 s`. The file's header defines a row as the recorded maximum. 48.7 s is the figure in unit 4's spec above which a reading must be recorded as a deviation, so the reading was picked by the outcome it had to give. Headroom: ceiling-margin.txt asks for max(120 s, 1.0 x the worst OBSERVED reading), and derive-ceilings.py cmd_check fails when ceiling < row + need. 180 passes for 46.8 (needs 166.8); 171.0 needs 342. So the shipped ceiling is 9 s above a healthy completed run, and a slightly slower one is killed and turns the pass or the bar red. Selection: in memory over the reviewed files I got `selected` at 46.8, 53.8, 60 and 100, and `over-cap` at 121 and 171.0. At 171.0 check_pass_budget gives both failures the finder quotes (over the 120 s cap; 29 legs sum to 722.3 s, over 690 s). One detail did not reproduce: the finder says `over-budget` at 100 s, I got `selected`. The conclusion does not depend on it. Strongest counter: the runs were on a node loaded by other sessions, and the tool sets contended runner readings aside. That argues for a clean measurement, not for picking the lowest of 25. An --observed reading is admitted uncensused, and the margin file says the ceiling must clear the worst a healthy leg has done. The row does disclose the choice, but the checks read only the number. High, not blocker: the result is a false red or a pass over its time budget, not an admitted owner-only write. It should stop the push until the row and ceiling are settled. Fix: an honest maximum with the ceiling derived from it, plus dropping the leg from the fast set when over the cap, cures the row, and taking every reading of a series covers the class. Disclosure: to run this I extracted the reviewed tools/run-gates, gate-legs.json and deploy.toml into the session scratchpad, outside the repository, with one small script. scratch-guard refused a second script write, and I ran the calculation inline instead. No repository file was written. | sound | - | new:picked-reading-recorded-as-the-maximum (PINNED 2026-12-24) |
| 7 | intent | tools/run-gates/ceiling-evidence.txt:128 | high | medium | confirmed | Observed at 2dd9b311a4: this diff adds ceiling-evidence.txt:128 with 46.8 s, and the row says it was 'chosen as the first of 25 completed runs at or under 48.7 s, the other 24 took 53.8 to 171.0 s'. The file's header defines the figure as 'the recorded maximum per gate leg and node'. The check_pass_budget docstring calls a cost row 'the worst reading on record', and ceiling-margin.txt sizes headroom above 'the worst OBSERVED reading'. 48.7 s is the unit 4 spec's own threshold, and the spec says a higher reading is recorded as a deviation. It does not provide for repeating the run until one falls under it. Read from source, not run: PASS_LEG_CAP_SECONDS is 120, so 171.0 answers over-cap, and headroom max(120, 1.0 x 171) needs a 342 s ceiling against the shipped 180. The 598.1 s total is 551.3 + 46.8, so 53.8 s would already pass 600 s. Strongest counter-argument: all runs were on a loaded node, the runner's census sets contended readings aside, and a loaded reading is an upper bound on the quiet cost. So 171.0 is not proven to be the leg's proper figure. That does not rescue the row, because --observed is uncensused and the minimum was picked against the limit it feeds. Graded medium, not high: the selection is disclosed in the row, the ledger and deviation 11, the failure is a false red or a slower pass, and no owner-only write is admitted. It need not stop the push. The fix is sound: either a quiet-node maximum or 171.0 restores the row's meaning, --apply derives the field, and the ceiling is resized in both files that carry it. | sound | - | new:picked-reading-recorded-as-the-maximum (PINNED 2026-12-24) |
| 8 | intent | memory/builds/aPunctualDriver/build/2026-12-24-build-TOOL-aPunctualDriver-4-deviation-11.md:14 | medium | medium | confirmed | Observed at 2dd9b311a4: deviation-11.md has 'Risk: loosening' and 'Follow-through: ask TOOL-aCountedHours-12'. Unit 4's spec header reads 'CLOSED ... closes TOOL-aCountedHours-12', and this range deletes that ask's row from memory/backlog/TOOL.md. The ask's text in aCountedHours/BACKLOG.md is about settling a run on its product merge, grading a new policy key at its own unit and listing owner-only writes. It says nothing of this leg's cost or ceiling. A search of memory/backlog and every build BACKLOG.md for 'policy check' found only a dFairHearing ask about policy keys without readers, so I found no open ask for the re-measurement. The Reason line applies 'worst reading' to 46.8 s, while the Evidence line of the same record gives 171.0 s as the slowest run. The effect is contained to records: the readings stay disclosed, but the debt has no open tracker. It need not stop the push. The fix is sound: a new ask with the pointer moved to it restores tracking, and the Reason correction removes the contradiction. My search of memory/ for the ask id found no other deviation record of this build that points at it. | sound | - | class:amendment-leaves-its-other-half-standing |
| 9 | intent | tools/policy/check_policy.py@fe7fbd46:4884 | medium | medium | confirmed | The facts hold. The range's tools/ files do not include tools/run-gates/selftest-budgets.txt, whose last commit is 2955d97551 (2026-12-21). The diff adds `added-under-own-glob` and four RC_UNCOMPARED sub-cases, and run_reader_added builds one repository for each. It raises FLOOR_ASSERTIONS 4684 to 4715, FLOOR_SHARD_4 573 to 576, FLOOR_SHARD_5 315 to 331 and FLOOR_SHARD_6 166 to 178, and adds four init_su_split hand-off cases. The `policy fixtures` row is still 2315, its text ends at KICK-dKeptSession-56, and its history prices single cases down to 1 s. The leg's ceiling was 2420 in the cited aDietedBar run, which ended `2420.7 timeout`. The project's rule is memory/gotchas/budget-row-not-remeasured-after-added-arms.md: a commit that raises a suite's floor re-measures its budget row or says why not. The unit 4 ledger only says the cost added to `policy fixtures` is not checked, and I found no mention of the budget rows under memory/builds/aPunctualDriver. The ban on running suites does not excuse this, since the file's PINNED proxy form exists for that case. The effect is contained: these are held self-test legs, no shipped behaviour changes, the added cost was not measured by anyone, and the shard rows (4824, 3320, 1224) are already marked as estimates. It should not stop the push. On the fix: it prices only this fix pass. The same `policy fixtures` row also lacks the original `reader-coverage-added` sub-cases, added by 68bdc6b03e after the row's last edit, so a proxy for five sub-cases leaves the row short for the rest of the same case. | instance | budget-row-not-remeasured-after-added-arms | class:budget-row-not-remeasured-after-added-arms |
