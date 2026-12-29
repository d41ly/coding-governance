**Serves:** diff-review TOOL-aParaphrasedWitness-1
**Caused-by:** TOOL-aParaphrasedWitness-1

# aParaphrasedWitness — Tier-2 diff review, round 1

*2026-12-29. This round reads the build's one unit: the upgrade step `kickoff-manifest/facts-to-overlay` is retired to `kickoff-manifest/facts-to-overlay-2`, run by the new program `tools/govkit/steps/kickoff_facts_moved.py`, and the owner's edit of the kickoff fact `repo.kickoff.f08` is merged in. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer.*

**Range reviewed: `ffd7631fd53b20d3199111aa68f31e7c3b7250ca...a8126557e50e7da32ab3a5a54ae3803cf9fed15e`**

**Round: 1.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER.
Two items are HIGH, and both are silent data loss on a narrow path in the new program's up.
H1: the up re-runs over its own finished before-image and overwrites the edits made since.
H2: after a predecessor's up killed inside its overlay write, the new up takes the torn overlay for the adopter's own and drops its other units.
Fold H1, H2, M1's docstring and M2 before the landing: the row and its program freeze once landed, and a later fix costs a `-3`.
M5 is already repaired after the reviewed range, in `48c566778f`.

## Review shape

Intensity full, raw 12, confirmed 11, refuted 1, merged 0, unverified 0 (0 uncertain), precision 0.92.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 3 | 2 | 1 | 0 | 0 | 0 | 0.67 |
| seams | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |

**Adjudicated tally.** By item: 0 BLOCKER, 2 HIGH, 5 MEDIUM, 1 LOW, 8 items. By raw confirmed finding: 0 blocker, 4 high, 6 medium, 1 low, 11 findings. Every finding keeps its binding grade.

| item | severity | findings | subject |
|---|---|---|---|
| H1 | HIGH | 1, 7, 11 | the up re-runs over its own finished image |
| H2 | HIGH | 4, 3 | a torn overlay is imaged as the adopter's own |
| M1 | MEDIUM | 2 | nothing freezes the predecessor's program any more |
| M2 | MEDIUM | 5 | a rollback cannot pass the step after one stopped walk |
| M3 | MEDIUM | 9 | the take-over's hash condition has no case that can fail |
| M4 | MEDIUM | 10 | the new witness is never run over a kept bullet |
| M5 | MEDIUM | 12 | the policy mirror was stale at the reviewed tip |
| L1 | LOW | 8 | a moved tool prefix makes a killed up refuse |

**Run integrity.** Lenses 5/5 returned, 0 died. Skeptic batches 4/4 returned, 0 died. Contradictory verdicts demoted 0, orphaned duplicate refutations demoted 0, duplicate refutations counted as merged 0, spurious verdicts discarded 0, duplicates 0. Fixes on confirmed findings: 8 judged sound, 1 judged unsound, 2 judged instance-only, 0 none proposed, 0 not judged. Severity: 0 ungraded by the skeptic, 2 re-graded by the skeptic (findings 2 and 5, both high to medium). Unverified findings: 0 answered uncertain, 0 with no usable verdict.

**Inputs.** No lens notes were supplied, so every lens ran on the kit's generic brief. No spec was supplied: the intent lens read the caller's statement. The checklist held 53 items, each assigned to one lens: security 11, correctness 11, seams 11, verification 10, intent 10. No by-design list was supplied. The same image fault in `playbook/adopter-rules-to-overlay-2` is known and filed as TOOL-aParaphrasedWitness-2, and is not counted here.

## HIGH

### H1 — the up re-runs over its own finished image and loses every edit made since

**Findings:** 1 (high), 7 (high), 11 (high).

**Where:** `tools/govkit/steps/kickoff_facts_moved.py@ef52f31a:50`, `tools/govkit/steps/kickoff_facts_moved.py@ef52f31a:74`

**What is wrong.** The program's docstring says a finished up is never re-run over its before-image, since that would write both files back over every edit made since.
The guard that holds this, `write_stopped_image`, covers the predecessor's image only: it returns at once when the `-2` image exists.
`cmd_up` then calls `pre.cmd_up`, which recomputes the after-state from the image's before bytes and compares it to the image's own hashes.
It never reads what the files hold now, and it writes both the overlay and the manifest.

**Consequence.** The state needs a `-2` up that finished but is not recorded `applied`: a walk killed before its record, a refused `git add`, or a lost receipt row.
The adopter then rewords a fact in the overlay and adds a bullet to `## §B`.
The next `update` reads the witness as not applied because of the bullet, runs the up, and exits 0.
The reworded fact and the new bullet are gone without a message, and the step is recorded `applied`.
Running the up by hand after a later bullet does the same.
A `-2` up killed between its overlay write and its manifest write loses an overlay edit the same way.
The finished-up loss was reproduced for each of the three findings.
The predecessor behaves this way too, but this program is new and about to freeze.

**Fix.** Finding 11's class-level fix, which covers the fixes judged sound on findings 1 and 7.
In `cmd_up`, before `pre.cmd_up`, read an existing `-2` image.
If any listed path holds neither its before bytes nor its after hash, whatever the manifest holds, raise `pre.Refusal` naming those paths and write nothing.
A re-run where every path is at its before or after state still converges.
Share the per-path loop with `write_stopped_image`.
The refusal should name the remedy that works: add the fact with the write command and delete the bullet, since the down also refuses once the overlay is edited.
Finding 11's own proposal guards the finished up only, so it cures the cited instance and not the up killed before its manifest write.
One cost was accepted by the skeptics: a `-2` up torn inside a file write, which converges today, would refuse and need a restore by hand.

**Left-shift gate.** Two more cases in `check_kickoff_facts_moved`, run by the leg `govkit selftest`, each seen red without the guard.
The first is a finished `-2` up, a fact reworded, a bullet added, the receipt row at `failed`, then the walk.
The second is a `-2` up stopped before its manifest write, with the overlay edited since.
Both assert that the overlay and the manifest keep their bytes.

### H2 — a predecessor's up killed inside its overlay write makes the new up drop the adopter's other units

**Findings:** 4 (high), 3 (medium).

**Where:** `tools/govkit/steps/kickoff_facts_moved.py@ef52f31a:63`

**What is wrong.** The predecessor's up writes the overlay with a plain `write_bytes`, which truncates before it writes.
A kill there leaves the overlay empty or cut short while the manifest still holds its before bytes.
Those overlay bytes match neither the image's before bytes nor its after hash, so `write_stopped_image` returns without a word.
`pre.cmd_up` then finds no `-2` image and records the torn overlay as the new before-image.

**Consequence.** An overlay that held other units, such as converted adopter rules, loses them.
The skeptic's fixture held two such units and an overlay cut to 0 bytes (PINNED 2026-12-29): the `-2` up exited 0 and left only the three kickoff facts.
The witness then held, so the walk records `applied` and stages the loss.
The `-2` down restores the empty file and not the units.
The predecessor's program re-run over the same state rebuilds the overlay byte for byte, so this is a regression.
A cut at a later point makes the up refuse instead, and the update stays stopped.
The window is one file write wide, and the original bytes stay in the leftover old image and usually in `HEAD`.

**Fix (judged sound).** Where the manifest still holds its before bytes and another listed path matches neither state, raise `pre.Refusal` instead of returning.
Name the path and the old image, and lead with restoring the path from the image or from git: removing the image alone leads back to the loss.
The same refusal covers an overlay edited after a killed old up, which is safe because nothing is written.

**Left-shift gate.** A case in `check_kickoff_facts_moved` over an overlay that already holds another unit: the old up run, the manifest put back, the overlay truncated to 0 bytes (PINNED 2026-12-29), then the walk.
It asserts that the walk refuses, that no `-2` image is written and that the old image is intact, and it is seen red on the current code.
The class has no entry in the bug-class catalogue: a torn write read as content somebody authored.

## MEDIUM

### M1 — the freeze no longer covers the predecessor's program, which the new step runs

**Finding:** 2 (medium; the finder graded it high).

**Where:** `tools/govkit/steps/kickoff_facts_moved.py@ef52f31a:9`, with the check at `tools/govkit/upgrade_steps.py@fb868e0e:1206`

**What is wrong.** The new docstring says `kickoff_facts_to_overlay.py` `is landed and frozen`, and the new step runs that module's up, down and witness helpers.
`check_frozen` compares program bytes only for the programs that a live row's argv names.
This diff retires the row that named it, and a `[[retired]]` row carries no argv.
At the reviewed tip no live row names the file.

**Consequence.** Once this lands, an edit to `kickoff_facts_to_overlay.py` passes `step-rows-frozen` while it changes what the frozen `-2` step does on adopters.
The docstring tells the next editor the file is protected.
No wrong result ships today.
The gap is a documented limit of the leg, and the selftest still exercises the module, which is why the grade is medium.

**Fix (judged sound).** Hold every program under `govkit/steps/` that a landed row, live or retired, ever named.
Following a live program's imports instead would also have to resolve the modules several steps load through `spec_from_file_location`.
Failing either, correct the docstring before the program freezes: that only makes the sentence true.

**Left-shift gate.** The leg `step-rows-frozen` with the widened population, seen red by an edit to `kickoff_facts_to_overlay.py` against a base that holds the `-2` row.

### M2 — after one stopped walk, a rollback cannot pass the `-2` step

**Finding:** 5 (medium; the finder graded it high).

**Where:** `tools/govkit/entries/kickoff-manifest.kit.toml@85d36d3f:76`, against `help/upgrade-steps.md@87647249:322`

**What is wrong.** Take an adopter whose facts the old step moved, with a bullet added to `## §B` at a held tag.
The walk stops with `already holds` and records `-2` as `failed`.
The adopter deletes the bullet, as the help says, and the next walk passes by the witness.
Because the row was `failed`, `applied` is recorded without `via: witness`.
A later rollback finds no `-2` image, does not read the step as one that wrote nothing, and judges the down by the witness.
The witness still holds, since the old step moved the facts.

**Consequence.** `update --rollback` stops with `witness still holds after down; before-image ... absent`, and there is no image to restore.
The older steps and files are not rolled back.
The help says the opposite: that the `-2` down leaves the old step's facts in place.
The stop is loud and no data is lost.

**Fix (the skeptic's correction; the finder's proposal was rejected).** Declare `reverted = "down-exit"` on the `-2` row, and give `kickoff_facts_moved.py` its own `cmd_down` in place of the bare `pre.cmd_down`.

- With a `-2` image, it runs the predecessor's down as now.
- With no `-2` image, it exits non-zero naming the absent image where all of these hold: the facts bullet is in `## §B`, the target's receipt records this step `applied` without `via: witness`, and no predecessor image exists. The take-over removes that image, so its presence says the old step did the move.
- In every other case with no image, it exits 0.

The key without that `cmd_down` is not a fix: the skeptic showed it records `rolled-back` for a real `-2` up whose image was lost, while the facts stay moved.

**Left-shift gate.** The leg `govkit selftest`: extend the `added` case past the stop to a `rolled-back` verdict with the facts unchanged, and add a case that deletes the `-2` image after a real `-2` up and asserts that the rollback stops.

### M3 — the take-over's hash condition has no case that can fail

**Finding:** 9 (medium).

**Where:** `tools/govkit/steps/kickoff_facts_moved.py@ef52f31a:63`, with the arm at `tools/govkit/selftest.py@d8212034:7608`

**What is wrong.** The take-over requires every path other than the manifest to hold its before bytes or its after hash.
Reducing that line to `if rel == manifest: return` leaves all six cases of the arm green, which the skeptic confirmed by mutation.
The seen-red record lists breaks of the manifest condition and none of this one.

**Consequence.** The condition is the only guard for a predecessor's up killed before its manifest write whose overlay was edited afterwards.
Without it the edit is lost at exit 0.
The shipped code is correct, so what ships is an unobserved guard.
`help/upgrade-steps.md` is also wrong for this state: it says the successor takes the image over and finishes the move, while the walk stops with `already holds`.

**Fix (judged sound).** Add a case, for example `touched`: run the predecessor's up, put the manifest back, reword one fact in the overlay, then walk.
Assert that the state is `failed`, that nothing moved, and that the old image and the edited overlay are intact.
See it red with the line reduced as above, and add that break to the arm's docstring.
Qualify the help sentence for an overlay edited since the kill.
On the current code the case reads `exit 2` and `already holds`.
H2's fix refuses this same state earlier, through `pre.Refusal`, which exits 1, so write the expected exit and words after H2 is folded.

**Left-shift gate.** The case itself, in the leg `govkit selftest`.

### M4 — no case runs the new witness over a bullet the up keeps

**Finding:** 10 (medium).

**Where:** `tools/govkit/selftest.py@d8212034:7656`

**What is wrong.** Every fixture in `check_kickoff_facts_moved` uses the default bullets, and all of them move.
The new witness is therefore never run over a bullet that stays in `## §B` as guide text.
The predecessor's cases for that spawn only the old program, and gov's own tree keeps no such bullet.

**Consequence.** A witness that wrongly counted kept bullets would pass the whole arm and gov's own walk.
It would then stop the update of every adopter whose `## §B` keeps one, and a target built from the shipped manifest template does.
The shipped witness is correct today: the skeptic saw it exit 0 and print `1 bullet(s) kept as guide text`.

**Fix (judged sound).** Add a case built with `old.build_fact_fixture(base, (old.FX_BULLETS[0], old.FX_REFUSED, old.FX_BULLETS[2]))`.
Run the up, assert that `FX_REFUSED` is still in `## §B`, then assert that the witness exits 0 and prints `1 bullet(s) kept as guide text`.

**Left-shift gate.** The case itself, in the leg `govkit selftest`, seen red with `if rows or kept:` in `cmd_witness`.

### M5 — the policy mirror was stale at the reviewed tip

**Finding:** 12 (medium).

**Where:** `.governance/instructions.toml@7db2e058:141`, recorded at `.governance/policy.json@ce82ded7:1398`

**What is wrong.** The owner's edit of `repo.kickoff.f08` was merged without rendering the policy mirror again.
At `a8126557e5` the mirror records the overlay's blob as `40d0595390b6...`, and the overlay's blob there is `7db2e0582281...`.

**Consequence.** The mirror check exits 1 naming `legacy_blobs`, so the landing this unit exists to unblock would meet that red.
Nothing else reads wrong.

**Fix (judged sound, already committed).** Commit the re-rendered `.governance/policy.json` before the closing bar.
`48c566778f` did so after the reviewed range, and the mirror there records `7db2e0582281b7539c8a6616adee632ef15dd821`.

**Left-shift gate.** None new: the leg `policy check` compares the working-tree mirror with its render and already reds this.

## LOW

### L1 — a tool prefix moved after a killed up makes the next up refuse

**Finding:** 8 (low). Refuted finding 6 describes the same defect at the same line, and is flagged here as its twin only: its verdict stands, and it is neither graded nor counted.

**Where:** `tools/govkit/steps/kickoff_facts_moved.py@ef52f31a:65`

**What is wrong.** The image's after hash fixes the manifest text, which spells the install path of the write command.
If the playbook kit's prefix moves between the kill and the next up, the image that is taken over can no longer match.

**Consequence.** The up refuses with `this re-run computes another after-state than the before-image records`, and the update stops.
The refusal is loud, names the step's down as the way out, and loses nothing.
Neither help page mentions the case.

**Fix (the skeptic's class-level fix).** Before `pre.cmd_up`, take whichever image exists, the `-2` one or the predecessor's.
Where the manifest holds its before bytes and every other listed path holds its before bytes or its after hash, put those other paths back to their before bytes, and unlink a path whose before is null.
Then unlink the image and let `pre.cmd_up` start fresh with a new image at the `-2` id.
No recorded after hash then has to match a path that moved.
The finder's proposal, to drop the old image only where no path was written, cures the cited instance alone: the skeptic saw the same refusal with the overlay already written.

**Left-shift gate.** The leg `govkit selftest`: the early, stopped and own-image cases, each with the playbook kit moved to another resolvable prefix before the walk.

## Folding H1, H2 and L1 together

All three change one decision, what the up does with an image it finds, so fold them as one function.
The judged fixes combine as follows.

| image found | manifest | other listed paths | the up |
|---|---|---|---|
| `-2` | any state | one or more paths, the manifest included, at neither state | refuses, writes nothing (H1) |
| `-2` or the predecessor's | before bytes | each at its before bytes or after hash | puts them back and starts fresh (L1), or re-runs over the image as now if L1 is not folded |
| the predecessor's | before bytes | one or more at neither state | refuses, writes nothing (H2, M3) |
| the predecessor's | past its before bytes | any state | no take-over, as now |

review-shape kind=diff-review round=1 intensity=full coverage=skip at=synth raw=12 confirmed=11 refuted=1 merged=0 unverified=0 blocker=0 high=4 medium=6 low=1 agents=10 out-tokens=91377 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=4 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/govkit/steps/kickoff_facts_moved.py@ef52f31a:74 | high | high | confirmed | Reproduced with the shipped program on a fixture built by the predecessor's own builder. A -2 up finished (exit 0, witness 0). I then edited the overlay and added a bullet to the manifest's section B. The witness exited 1 (`1 bullet(s) would move`), the up re-run exited 0, and the added bullet was gone from the manifest and in no unit: the witness then exited 0 and still counted 3 units. Overlay edits go the same way: `write_before_image` with a held image requires the after-state to hash to the recorded after-hash and never reads the current files, and `cmd_up` then writes both files. `write_stopped_image` returns at `own.is_file()`, so its guard never covers this image. The predecessor behaves this way at the base, but this diff ships it in a new program about to freeze, whose docstring gives this exact loss as the reason not to re-run over a finished image. Reachability is narrow: a step recorded `applied` is not pending, so it takes a finished up left unrecorded, or a hand run, followed by a new bullet. Hence high, not blocker. Fix: the per-path before-or-after test turns the silent overwrite into a refusal and covers both files. Its cost is that a -2 up torn inside `write_bytes`, which converges today from its own image, would refuse and need a hand restore. That is safe, not lossy. | sound | - | class:invariant-held-on-one-admission-path |
| 2 | security | tools/govkit/steps/kickoff_facts_moved.py@ef52f31a:9 | high | medium | confirmed | `check_frozen` compares program bytes only for argv tokens of the rows `read_steps` returns at the base, and a `[[retired]]` row carries no argv. I ran `read_steps('.', 'a8126557e5', None)`: no live row's up, down or witness names `kickoff_facts_to_overlay.py`. At the base the live row did name it, so this diff removes the protection while the new docstring says the program `is landed and frozen`, and the -2 up, down and witness helpers run its code. Medium rather than high: the import gap is a documented limit (the `upgrade_steps.py` docstring and `help/upgrade-steps.md` both say the leg does not check what a step program imports), `adopter_rules_witness.py` already loads a sibling program by path the same way, and the selftest's `check_kickoff_facts_step` and `check_kickoff_facts_moved` still exercise the module's behaviour. No wrong result ships today. Fix: holding the programs under `govkit/steps/` that a landed row, live or retired, ever named covers this file and the sibling cases. The import-following variant must also resolve modules loaded through `spec_from_file_location`, which several steps use. The docstring correction alone would only make the claim true. | sound | - | gate:step-rows-frozen |
| 3 | security | tools/govkit/steps/kickoff_facts_moved.py@ef52f31a:64 | medium | medium | confirmed | Reproduced. The fixture overlay already held another unit. I ran the predecessor's up, put the manifest back to its before bytes and truncated the overlay to 0 bytes, which is the state of a kill inside `write_bytes`. The -2 up exited 0 without taking the old image over, and its witness then held with only the 3 kickoff units counted, so the other unit was lost. The -2 down `restored` the overlay to 0 bytes, so the new image had recorded the empty file as the before state. In the code, the torn overlay matches neither its before bytes nor its after hash, so `write_stopped_image` returns silently and `pre.cmd_up` images the torn file. The predecessor's own re-run computes from its image's before bytes and converges, so this diff makes the loss reachable. The window is very small and the original bytes survive in the leftover old image and usually in HEAD, so it is contained. Fix: refusing while the manifest still holds its before bytes and another listed path matches neither state stops the loss before any image is recorded. It also refuses where the overlay was edited after a killed old up, which is safe because the message names the path and the old image. | sound | - | new:torn-write-read-as-authored-content |
| 4 | correctness | tools/govkit/steps/kickoff_facts_moved.py@ef52f31a:63 | high | high | confirmed | Reproduced on a fixture with two pre-existing overlay units (repo.rule-01-x, repo.zzz-late). I ran the old up, put the manifest back to its before bytes and cut the overlay to b''. Line 63 returns silently for the overlay (neither its before bytes nor its after hash), so the -2 up exits 0. The overlay then holds only repo.kickoff.f01 to f03, both adopter units are gone, and the witness exits 0 (applied). The -2 down restores the overlay to 0 bytes, not to the units. The old program re-run over the same torn state exits 0 and reproduces the full overlay byte for byte, so the successor regresses this. A cut at a row boundary after f01 makes the -2 up exit 2, `already holds`. The torn write needs a kill between the truncate and the write in the frozen up's plain write_bytes (line 283), a narrow window, hence high rather than blocker. Fix: refusing where the manifest is at its before bytes and another path matches neither state stops the silent loss at any cut length and leaves the finished-up cases alone. In a torn case the refusal should lead with restoring the path, since removing the image alone leads back to the loss. | sound | - | new:torn-write-read-as-authored-content |
| 5 | correctness | tools/govkit/entries/kickoff-manifest.kit.toml@85d36d3f:76 | high | medium | confirmed | Reproduced with the real row through run_step_walk and run_reverse_walk. With the old step applied and a bullet added, the walk records -2 failed (exit 2, `already holds`). With the bullet removed, the next walk passes by the witness and records applied with no `via`, because test_up_unrecorded('failed', False) is False. The reverse walk then stops with `witness still holds after down; before-image ... facts-to-overlay-2.before.json absent`. That contradicts the help bullet on the retired kickoff-facts step, which says the -2 down leaves the old step's facts in place. The stop is loud and no data is lost, but the rollback cannot pass this step, so I grade it medium. Fix: `reverted = "down-exit"` does turn this path into rolled-back, but I also ran a real -2 up whose image was then lost. Without the key the reverse walk stops and names the absent image. With the key it records rolled-back while the facts stay moved, because cmd_down exits 0 having restored nothing. The fix therefore removes the lost-image stop the help documents and certifies a rollback that did not happen. | unsound | - | gate:govkit selftest |
| 6 | correctness | tools/govkit/steps/kickoff_facts_moved.py@ef52f31a:65 | medium | - | refuted | The mechanism is real but the defect is pre-existing. With the old up killed before its overlay write and the playbook kit moved to kits/playbook (receipt row updated), the -2 up exits 1 with `this re-run computes another after-state than the before-image records ... run the step's down first`, and again on a re-run. The predecessor's program, unchanged from the base, gives the same exit 1 and the same message on the same state, from the same write_before_image check over its own image. The take-over carries that refusal over to the new id; it neither introduces it nor makes it reachable. The remedy the message names works: the -2 down exits 0 and the next up moves the 3 facts under the new prefix. Fix: removing the old image where every path is at its before bytes does let the up succeed (run and observed), but a kill after the overlay write followed by the same prefix move would still be taken over and refused. | instance | - | - |
| 7 | seams | tools/govkit/steps/kickoff_facts_moved.py@ef52f31a:50 | high | high | confirmed | Reproduced in a scratch fixture. I ran the -2 up (exit 0), reworded f02 in the overlay, added a bullet to §B, set the receipt row to `failed` and ran run_step_walk. The row was recorded `applied`, and both the reworded text and the added bullet were gone from the overlay and the manifest, with no refusal. The code agrees: write_stopped_image returns at `own.is_file()`, and write_before_image compares only the after-state recomputed from the image's before bytes to its hashes. It never reads the current file bytes, and pre.cmd_up then writes both files. The predecessor has the same behaviour, but this is a new program at a new id whose own docstring states the rule that a finished up is never re-run over its image. The path is narrow: the up must finish without `applied` being recorded, or be run by hand, and a §B bullet must follow. That makes silent data loss high, not blocker. The fix cures it: the witness still passes a finished, unedited up without spawning it, and a killed up still converges. A torn direct write would now be refused loudly instead of re-run. Once the overlay is edited, the down also refuses, so the write-command remedy is the one that works. | sound | - | class:invariant-held-on-one-admission-path |
| 8 | seams | tools/govkit/steps/kickoff_facts_moved.py@ef52f31a:65 | low | low | confirmed | Reproduced. With the predecessor's up killed after its image, the overlay absent and the manifest at its before bytes, I moved the playbook kit to tools/playbook, resolvable through install.json, and walked. The row went `failed` with exit 1, `this re-run computes another after-state than the before-image records`. Nothing had been written, so a fresh up would not have met that image check. The refusal is loud, names the down, and loses nothing. The proposed fix cures only the `early` take-over. The `stopped` case, with the overlay written, refused identically in the same probe after the prefix moved. A -2 up killed right after writing its own image reaches the same hash check, and the early return on `own.is_file()` skips the fix there. | instance | - | class:adopter-migration-sweep |
| 9 | verification | tools/govkit/steps/kickoff_facts_moved.py@ef52f31a:63 | medium | medium | confirmed | Verified by mutation in memory. With line 63 reduced to `if rel == manifest:`, the up gave the same exit code, overlay bytes, manifest bytes and old-image presence as the real code on the stopped, early, edited and added fixtures. `fresh` has no old image and `moved` never spawns the up, so no case of the arm can fail on that clause. On a stopped fixture with one fact reworded, the real code exits 2 and keeps the edit, while the mutant exits 0 and loses it, so the clause is the only guard for that state. The seen-red record lists only the manifest-condition break. The shipped code is correct, so the effect is contained to an unobserved guard, plus a help sentence that is wrong for this state: the walk stops with `already holds` rather than finishing the move. The proposed case was exercised by walking such a fixture: `failed`, `exit 2`, `already holds`, with the overlay and the old image intact. It would go red under the named break. | sound | rule-stated-with-no-check-that-fails | class:rule-stated-with-no-check-that-fails |
| 10 | verification | tools/govkit/selftest.py@d8212034:7656 | medium | medium | confirmed | In tools/govkit/selftest.py at a8126557, FX_REFUSED appears nowhere. Every build_fact_fixture call in check_kickoff_facts_moved uses the default FX_BULLETS, so `kept` is always empty when the new witness runs. The predecessor's fixture cases spawn only the old program through run_fx_step. My run of the new witness on gov's tree printed `0 bullet(s) kept as guide text`. The needs-kit arm reds only on stderr output, so it would not see a wrong `not applied` either. The shipped code is correct today: over a fixture with FX_REFUSED, the up exited 0, the bullet stayed in the manifest, and the witness exited 0 printing `1 bullet(s) kept as guide text`. The defect is therefore a coverage gap over behaviour the help page promises, and its effect is contained. The proposed case matches the fixture builder's signature and the output I observed, and `if rows or kept:` would turn it red. | sound | - | class:filter-term-no-fixture-reaches |
| 11 | intent | tools/govkit/steps/kickoff_facts_moved.py@ef52f31a:76 | high | high | confirmed | I reproduced it over the predecessor's fixture. The -2 up exited 0. I reworded f02 in the overlay and the witness still exited 0. I then added a §B bullet and the witness exited 1. A second up exited 0 with `1 fact(s) moved`, and both the reworded fact and the new bullet were gone from the overlay and the manifest. The code agrees: write_stopped_image returns at once when the -2 image exists. pre.cmd_up then calls write_before_image, which derives from the image's before bytes and never compares the working tree, and cmd_up writes both files unconditionally. run_step_walk reaches this whenever the receipt lacks an `applied` record, for example after a kill between the manifest write and the final record, so the path is narrow but loses data. The shared helper is older, but this program and its -2 image are new in the diff. The proposed fix covers the finished up only. If the -2 up is killed after its overlay write and before the manifest write, the manifest still holds its before bytes, so the guard passes. An edit made to the overlay in between is then overwritten in the same way. write_stopped_image already declines that state for the old image. | instance | - | class:invariant-held-on-one-admission-path |
| 12 | intent | .governance/instructions.toml@7db2e058:141 | medium | medium | confirmed | At a8126557, line 1398 of .governance/policy.json records `40d0595390b6...` for .governance/instructions.toml, while the blob at that commit is `7db2e0582281...`. At the base the overlay blob is `40d0595390b6...` and the mirror matches it, so this diff made the mirror stale. The tools/playbook/overlay.py fixture asserts that an overlay-only commit makes `mirror --check` exit 1 naming `legacy_blobs`. The effect is contained to a stale generated file and a red check. The repair is already committed after the subject, in 48c566778f: HEAD's mirror records `7db2e0582281b7539c8a6616adee632ef15dd821`, which is the proposed fix. | sound | - | gate:policy check |
