**Serves:** diff-review TOOL-aParaphrasedWitness-1
**Caused-by:** TOOL-aParaphrasedWitness-1

# aParaphrasedWitness — Tier-2 diff review, round 3

*2026-12-29. This round reads the fold of round 2 only: commit `e688caeec0` and the records beside it. The subject is the upgrade step `kickoff-manifest/facts-to-overlay-2`, its program `tools/govkit/steps/kickoff_facts_moved.py`, its selftest arm and its help page. Below, "the predecessor" is the retired step `kickoff-manifest/facts-to-overlay`, "the image" is the before-image that an up writes, and "the facts bullet" is the line of `## §B` that says where the facts went. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer.*

**Range reviewed: `bc9117b168f9bc9413b2b02ef9cc3bbcb1145bad...e688caeec072ba14fd07597aee2985af10bf081e`**

**Round: 3.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER.
Two items are HIGH, and both are gaps in the text of the one remedy that `remove_stopped_up` prints and the help page repeats.
H1: followed literally, the remedy never ends where a refused bullet stays in `## §B` and no facts bullet is there, so the update stops for ever.
H2: the remedy names git as the only source for what a killed write cut away, so content that was never committed is lost.
Fold both before the landing: the program freezes once it lands, no later round is planned, and a later fix costs a `-3`.
Both fixes are judged sound, and both change the same refusal and the same help steps.

## Review shape

Intensity full, raw 7, confirmed 4, refuted 1, merged 2, unverified 0 (0 uncertain), precision 0.86.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 3 | 1 | 1 | 1 | 0 | 0 | 0.67 |
| seams | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 1 | 0 | 0 | 1 | 0 | 0 | 1.00 |
| intent | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |

**Adjudicated tally.** By item: 0 BLOCKER, 2 HIGH, 0 MEDIUM, 0 LOW, 2 items. By raw confirmed finding: 0 blocker, 4 high, 0 medium, 0 low, 4 findings. Every finding keeps its binding grade.

| item | severity | findings | subject |
|---|---|---|---|
| H1 | HIGH | 1, 5, 7 | the remedy never ends where a refused bullet stays in `## §B` |
| H2 | HIGH | 3 | the remedy loses content that was never committed |

**Run integrity.** Lenses 5/5 returned, 0 died. Skeptic batches 4/4 returned, 0 died. Contradictory verdicts demoted 0, orphaned duplicate refutations demoted 0, duplicate refutations counted as merged 2, spurious verdicts discarded 0, duplicates 0. Fixes on confirmed findings: 4 judged sound, 0 judged unsound, 0 judged instance-only, 0 none proposed, 0 not judged. Severity: 0 ungraded by the skeptic, 0 re-graded by the skeptic. Unverified findings: 0 answered uncertain, 0 with no usable verdict.

**Inputs.** No lens notes were supplied, so every lens ran on the kit's generic brief. No spec was supplied: the intent lens read the caller's statement. The checklist held 45 items, each assigned to one lens: security 9, correctness 9, seams 9, verification 9, intent 9. No by-design list was supplied. The caller named four limits as accepted and documented, and none is counted here:

- a kill inside an up's own manifest write that reads `applied`;
- a manifest that the predecessor's killed up cut short, or an overlay it cut short once the manifest was edited or renamed too;
- a lost `-2` image where the receipt says `failed` or the predecessor's image is there;
- a committed predecessor image whose removal stays unstaged.

## HIGH

### H1 — the one remedy never ends where a refused bullet stays in `## §B` with no facts bullet

**Findings:** 1 (high), 5 (high), 7 (high).

**Where:** `tools/govkit/steps/kickoff_facts_moved.py@f5cbbafc:104`, with the clause at `tools/govkit/steps/kickoff_facts_moved.py@f5cbbafc:106`, the witness's test at `tools/govkit/steps/kickoff_facts_moved.py@f5cbbafc:156` and the help text at `help/upgrade-steps.md@698c2628:581`

**What is wrong.** The remedy says to take each bullet left in `## §B`, add its fact to the overlay and delete it, or to leave it where the write command refuses its text.
Where this step's up was stopped before its manifest write, `## §B` has no facts bullet yet.
A refused bullet that is left there makes a section with a bullet and no facts bullet, and the witness calls that `not applied`.
The up then runs again, finds the same image with the files at neither recorded state, and prints the same refusal.
Neither the refusal nor the help page mentions adding the facts bullet.

**Consequence.** The update stops at this step for ever, for an adopter who did exactly what the text says, and no later step can run.
No fact is lost.
The help page also says to leave the before-image where it is, which rules out the one obvious escape.
Three skeptics reproduced the loop with the real program, each over at least two walks, in these states:

- the overlay edited after a kill that came before the manifest write;
- a first overlay cut short by the kill;
- the manifest renamed or copied, and `manifest_path` answered anew.

The same loop over the predecessor's image, with the manifest renamed and the old path at its before bytes, was read in the code and not run by a skeptic.
Refused bullets are ordinary: the help page names the template's placeholder bullets, which carry no value.
The path still needs a killed up and a later edit, cut or rename, hence HIGH and not BLOCKER.
This fold introduced it: at the base the remedy put the file back to its before state, which ends.
The docstring's and the help page's promise of one remedy, and the ledger's claim that it ends `applied`, are false for these states.

**Fix (judged sound).** Add one clause to the refusal and to step 3 of `help/upgrade-steps.md`: where a bullet is left in `## §B` and none says where the facts went, put this line in front of it.
Print the line in full in the refusal, from `pre.derive_facts_bullet(write)`.
The witness then finds the facts bullet and only kept bullets, and exits 0; the skeptics saw that in each state they ran.
Do not cure it by removing the image, or by starting a fresh up where the plan has no rows.
A skeptic showed that the second takes a manifest cut inside the facts bullet for a good one and records it as the new before-image.

**Left-shift gate.** More `refused` cases in `check_kickoff_facts_moved` (`tools/govkit/selftest.py@052e68b0:7608`), run by the leg `govkit selftest`, whose bullets include `old.FX_REFUSED`: `halted`, a torn first overlay, and a renamed manifest.
Each follows the remedy with the refused bullet left in place, and asserts that the last walk ends `applied` with every unit kept.
Each is seen red over the present text.
Today's `refused` cases are built from `FX_BULLETS`, where every bullet can be moved, and their remedy loop deletes every bullet, so the `leave it` clause is never followed.

**Merged duplicates.** Findings 2 and 6 describe this defect too.
Their skeptics refuted them only as duplicates, of 1 and of 5, and the harness counts them as merged.

### H2 — the one remedy loses content that was never committed

**Finding:** 3 (high).

**Where:** `tools/govkit/steps/kickoff_facts_moved.py@f5cbbafc:102`, with the promise at `tools/govkit/steps/kickoff_facts_moved.py@f5cbbafc:22` and the help text at `help/upgrade-steps.md@698c2628:576`

**What is wrong.** The refusal says to compare each named file with git and to put back what is missing.
Git does not hold what the adopter had not committed when the up started.
The image does hold it, as the base64 `before` of each file, and the refusal no longer says so.
The text at `bc9117b168` named both sources, and this fold dropped the second.

**Consequence.** The adopter has an uncommitted unit in `.governance/instructions.toml`, and this step's up is killed inside its overlay write.
The refusal sends the adopter to git, whose copy never had the unit, so nothing shows as missing.
In the skeptic's fixture the unit was gone after `git checkout` of the overlay.
The remaining steps cover only bullets still in `## §B`, so nothing brings the unit back or mentions it.
The docstring's `its one remedy keeps every fact either way` and the help page's `Its one remedy keeps your facts either way` are therefore false here.
Nothing stops the walk over an uncommitted overlay first: `dirty_claimed_paths` covers only the paths that the receipt claims, and the step does not look.
The image still holds the bytes, for an adopter who knows to look there.
The path needs a kill inside one write and uncommitted content, hence HIGH and not BLOCKER.

**Fix (judged sound).** Name both sources in the refusal and in step 1 of the help page: compare each named file with git, and with the base64 `before` that the image holds for it, which has anything not committed when that up started.
The finder's alternative is to have the refusal write or print the decoded before bytes to a path under `.governance/outbox` and name that path.
The first is the smaller change, and it covers the overlay and the manifest alike.

**Left-shift gate.** A variant of `torn` in `check_kickoff_facts_moved` (`tools/govkit/selftest.py@052e68b0:7608`), run by the leg `govkit selftest`, whose own unit is not committed before the kill.
It follows the remedy and asserts that the unit survives.
Today `torn` and every `pending` case commit the overlay first, so git always holds the bytes there.

## Folding H1 and H2 together

Both fixes reword one refusal and the same numbered steps of the help page, so fold them as one edit.
Each was judged alone, and no skeptic judged the combined text.
Follow the reworded remedy clause by clause in the new cases of both items, and in the ten that exist.
Correct the docstring's line 22 and the acceptance ledger only as far as those cases then hold.

## Refuted, and not a twin

Finding 4 says that the help page leaves out two further states in which `remove_stopped_up` refuses.
Its skeptic found both in the code, and found that `update` cannot reach them, since the witness exits 0 there first.
That is another defect than H1 or H2, so no twin is flagged.

review-shape kind=diff-review round=3 intensity=full coverage=skip at=synth raw=7 confirmed=4 refuted=1 merged=2 unverified=0 blocker=0 high=4 medium=0 low=0 agents=10 out-tokens=82783 trigger=- shape=- efforts=- role-sha=-
review-round round=3 limit=- prior=- count=4 state=-

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/govkit/steps/kickoff_facts_moved.py@f5cbbafc:104 | high | high | confirmed | Reproduced on scratch fixtures with the bullets FX_BULLETS[0], FX_REFUSED and FX_BULLETS[2]. The -2 up ran, then the manifest was put back to its before bytes, which is the kill before the manifest write. Variant A then reworded a fact in the overlay; variant B renamed the manifest and changed the answer. I followed the remedy: the convertible bullets, already in the overlay, were deleted and the refused bullet was left. In both variants, on two consecutive rounds, the witness exited 1 with 'carries no facts bullet: not applied' and the up exited 1 with the same refusal. The code agrees: line 88 returns only for OLD_ID, line 92 needs an empty `lost` and the listed manifest, and line 95 raises again. Step 3 of help/upgrade-steps.md gives the same remedy and also says to leave the before-image where it is. The diff introduced this: at the base, the stopped-up refusal told the adopter to put the file back from git or from the image's `before`, which ends. The new refused targets in the selftest hold no FX_REFUSED bullet, so none covers it. No fact is lost, but the update stops for ever on a narrow path. Fix: with the derive_facts_bullet line put in front of the kept bullet, the witness exited 0 in both variants. That covers every state where only refused bullets remain. | sound | - | class:retired-escape-leaves-a-state-with-no-remedy |
| 2 | correctness | tools/govkit/steps/kickoff_facts_moved.py@f5cbbafc:106 | high | - | refuted | duplicate of id=1. It is the same defect at the same refusal: a -2 up stopped before its manifest write, a refused bullet left in ## §B, no facts bullet, and the witness and the up both exiting 1 for ever. My reproduction for id=1 includes this finding's exact case, the overlay edited, so the claim itself is true. Its fix offers two alternatives. The first, adding the facts bullet by hand, is sound. The second, dropping the image or returning once derive_fact_plan yields no rows, is not. I cut this step's own manifest write inside the facts bullet, and the plan over that manifest gave 0 rows and 1 kept bullet. That alternative would therefore start a fresh up over a truncated manifest and record the cut file as the before-image, where the code today refuses and names it. | unsound | - | - |
| 3 | correctness | tools/govkit/steps/kickoff_facts_moved.py@f5cbbafc:103 | high | high | confirmed | Reproduced in a scratch fixture. The overlay had one committed unit and one uncommitted unit. The -2 up ran, then I put the manifest back to its before bytes and cut the overlay to empty, which is the state a kill inside write_bytes leaves. The witness exits 1, so update reaches the up, and the up refuses with 'Compare each named file with git: put back what is missing'. It never says that the image holds the before bytes. After git checkout of the overlay the uncommitted unit is gone. The up still refuses, and step 3 of the remedy covers only bullets left in section B, so nothing recovers the unit. At bc9117b168 the refusal said 'put the file back from git or from the base64 `before` the image holds for it', and this fold removed that. The docstring ('its one remedy keeps every fact either way') and the help page ('keeps your facts either way') are therefore false for this state. dirty_claimed_paths covers only receipt-claimed paths, and the step does not check for a dirty overlay. The selftest commits the overlay before its torn and pending cuts, so it does not see this. The path is narrow, since it needs a kill mid-write plus uncommitted content, so I grade it high. The fix names the missing source in both the refusal and the help page, which covers the overlay and the manifest alike. | sound | - | class:printed-remedy-discards-unchecked-work |
| 4 | correctness | help/upgrade-steps.md:573 | low | - | refuted | The code does have both extra refusal conditions, and a direct `kickoff_facts_moved.py up` hit each of them in my fixture. The claimed impact, an adopter getting this refusal, does not follow through `update`, which is what this help section describes. run_step_walk runs the witness first and skips the up when it exits 0. In my fixture the witness exited 0 in both states. With the manifest as the up left it and the overlay back at its before state, it printed 'carries the facts bullet ... applied'. With the manifest_path answer gone, it printed 'no [answers] manifest_path ... nothing to move'. So update records the step applied and never spawns the up. The help page tells nobody to run this up by hand. The two causes it lists are the ones an update can reach, and the refusal line itself names what differs in the other two. | sound | - | - |
| 5 | seams | tools/govkit/steps/kickoff_facts_moved.py@f5cbbafc:106 | high | high | confirmed | Reproduced by running the real program over fixtures built with the predecessor's own builder, in the scratchpad. §B was FX_BULLETS[0], FX_REFUSED, FX_BULLETS[2]. I ran this step's up, put the manifest back to its before bytes (the kill), and reworded one overlay fact. The up then refused with exit 1. I followed the remedy literally: deleted the bullets whose facts are in the overlay and left the refused one. The witness exits 1 with 'carries no facts bullet: not applied', and the up exits 1 again on each of two further runs, now naming both files. The same loop occurs with the manifest copied to HOME.md, `manifest_path` re-answered and the old path at its before bytes. I ran that with this step's image, not with the predecessor's. The control without a refused bullet reaches witness 0 only because §B is then empty. In the code, `cmd_witness` tests `check_facts_bullet` before anything else, and `remove_stopped_up` raises on `lost` or `rel != manifest`. Neither the refusal nor help step 3 mentions the facts bullet. The diff introduced this: at the base, a stopped up's remedy was to put the file back from git or from the image's `before`, which had an exit. In the selftest, the `refused` cases build only from FX_BULLETS, so none covers the 'leave it' clause. No fact is lost, but an adopter who follows the text is stuck. The state is narrow, so high. The fix cures it: with `derive_facts_bullet(write)` inserted above the kept bullet, the witness exited 0 in both refused cases. One sentence in the shared refusal covers every image and path variant. | sound | - | class:retired-escape-leaves-a-state-with-no-remedy |
| 6 | verification | tools/govkit/steps/kickoff_facts_moved.py@f5cbbafc:106 | high | - | refuted | duplicate of id=5: same line, same 'or leave it where that command refuses its text' clause, same missing facts bullet, and same endless witness 1 / up 1 loop. The defect is real, and I reproduced this finding's exact fixture (FX_BULLETS[0], FX_REFUSED, FX_BULLETS[2], manifest put back, one overlay fact reworded). It is refuted only as a duplicate. Its first fix option, telling the adopter to write the facts bullet first in §B, is sound: the witness exited 0 in my probe once that line was added. Its second option is not safe as worded, because `pre.cmd_up`'s `derive_after` reads `before[rel]` and the old overlay from an existing image. The finding itself says to check that, so the fix is judged on the first option. | sound | - | - |
| 7 | intent | tools/govkit/steps/kickoff_facts_moved.py@f5cbbafc:106 | high | high | confirmed | Reproduced by running kickoff_facts_moved.py (tools/ is unchanged from e688caeec0) on throwaway fixtures with FX_BULLETS plus FX_REFUSED. I ran two states: a first overlay cut inside f03 with the manifest at its before bytes, and an intact overlay edited after a kill that came before the manifest write. In both I followed the remedy: the overlay held all three facts, the three movable bullets were deleted and the refused one was left. Witness then exited 1 ('carries no facts bullet: not applied') and up exited 1 with the same refusal. A second walk gave the same result, so the update never gets past this step. The controls with no refused bullet reached witness 0 ('no top-level bullet ... nothing to move'). The cause is in the code. cmd_witness needs a facts bullet whenever section B holds any bullet. remove_stopped_up refuses because both files are past their recorded bytes. The remedy text never tells the adopter to add the facts bullet, and it explicitly allows leaving a refused bullet. Help step 3 says the same, and the help also says to leave the before-image in place. The diff introduced this: at the base, the stopped-part-way remedy put the file back to its before state, which converges. It is not one of the accepted limits. The kill window is narrow, but refused placeholder bullets are ordinary, so high. I read the renamed-copy variant with a predecessor image in the code but did not run it; it reaches the same refusal and the same witness answer. Fix: adding the derive_facts_bullet line above the refused bullet gave witness 0 with all three units kept, in both states. The witness reads only the manifest that manifest_path names, so the same line also ends the renamed-copy variant. The clause belongs in both the refusal and the help step, as proposed, and I saw no new defect from it. | sound | staged-break-substitutes-a-synthetic-value | class:retired-escape-leaves-a-state-with-no-remedy |
