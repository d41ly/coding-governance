**Serves:** diff-review TOOL-aParaphrasedWitness-1
**Caused-by:** TOOL-aParaphrasedWitness-1

# aParaphrasedWitness — Tier-2 diff review, round 2

*2026-12-29. This round reads the fold of round 1 only: commit `bc9117b168` and the records beside it. The subject is the upgrade step `kickoff-manifest/facts-to-overlay-2`, its program `tools/govkit/steps/kickoff_facts_moved.py`, its selftest arm and its help page. Below, "the predecessor" is the retired step `kickoff-manifest/facts-to-overlay`, and "the image" is the before-image that an up writes. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer.*

**Range reviewed: `a8126557e50e7da32ab3a5a54ae3803cf9fed15e...bc9117b168f9bc9413b2b02ef9cc3bbcb1145bad`**

**Round: 2.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER.
Two items are HIGH, and in both the up prints the wrong one of its two remedies, so an adopter who follows it literally loses overlay units and the step then reads `applied`.
H1: a stopped up is called finished, where the manifest already carried the predecessor's facts bullet.
H2: a finished up is called stopped, where the manifest has since moved to another path.
Fold H1, H2, M1 and M2 before the landing: the program freezes once it lands, and a later fix costs a `-3`.
M3 and L1 are missing checks over code that is right today.

## Review shape

Intensity full, raw 9, confirmed 7, refuted 2, merged 0, unverified 0 (0 uncertain), precision 0.78.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| correctness | yes | 3 | 1 | 2 | 0 | 0 | 0 | 0.33 |
| seams | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |

**Adjudicated tally.** By item: 0 BLOCKER, 2 HIGH, 3 MEDIUM, 1 LOW, 6 items. By raw confirmed finding: 0 blocker, 2 high, 4 medium, 1 low, 7 findings. Every finding keeps its binding grade.

| item | severity | findings | subject |
|---|---|---|---|
| H1 | HIGH | 1 | a stopped up is called finished over a manifest that already had the facts bullet |
| H2 | HIGH | 8 | a finished up is called stopped once the manifest has moved |
| M1 | MEDIUM | 4, 9 | the down refuses over an up that never wrote anything |
| M2 | MEDIUM | 5 | a manifest that the predecessor's killed up cut short is taken for a finished one |
| M3 | MEDIUM | 6 | no case runs the undo that puts an adopter's own overlay back |
| L1 | LOW | 7 | the arm's docstring claims conditions of the down that no case holds |

**Run integrity.** Lenses 5/5 returned, 0 died. Skeptic batches 5/5 returned, 0 died. Contradictory verdicts demoted 0, orphaned duplicate refutations demoted 0, duplicate refutations counted as merged 0, spurious verdicts discarded 0, duplicates 0. Fixes on confirmed findings: 2 judged sound, 2 judged unsound, 3 judged instance-only, 0 none proposed, 0 not judged. Severity: 0 ungraded by the skeptic, 0 re-graded by the skeptic. Unverified findings: 0 answered uncertain, 0 with no usable verdict.

**Inputs.** No lens notes were supplied, so every lens ran on the kit's generic brief. No spec was supplied: the intent lens read the caller's statement. The checklist held 51 items, each assigned to one lens: security 11, correctness 10, seams 10, verification 10, intent 10. No by-design list was supplied. The caller named three limits as accepted and documented, and none is counted here: a kill inside the up's own manifest write, a lost `-2` image where the receipt says `failed` or the predecessor's image is there, and a predecessor's cut overlay once the manifest was edited too.

## HIGH

### H1 — a stopped up is called finished where the manifest already carried the facts bullet

**Finding:** 1 (high).

**Where:** `tools/govkit/steps/kickoff_facts_moved.py@98f65a2e:74`

**What is wrong.** `check_up_finished` decides whether a manifest at neither recorded state was left by a finished up and edited since.
It asks only that the manifest carries the facts bullet and is no cut-short copy of what the up writes.
It never asks whether the before bytes already carried that bullet, which they do once the predecessor has finished.
The bullet then proves nothing about this step's up.

**Consequence.** The predecessor finished, and the adopter adds a bullet to `## §B` at a free tag.
This step's up writes its image and is killed inside its overlay write, which leaves the overlay cut short.
The adopter then edits the manifest anywhere.
The next up refuses with `that up finished and the file was edited since`, and tells the adopter to add each new fact, delete its bullet and run the update again.
Following that leaves `## §B` with only the facts bullet, so the witness holds and the step reads `applied` over the cut overlay.
The skeptic followed the remedy in a fixture, and the adopter's own unit `repo.rule-01-own` was gone.
The refusal does name the overlay, and git still holds the file, so the loss can be recovered.
The path needs a kill inside one write and a manifest edit, hence HIGH and not BLOCKER.

**Fix (judged instance-only; this is the skeptic's class-level fix).** Return False from `check_up_finished` whenever `was` already carries the facts bullet: `if now is None or check_facts_bullet(was) or not check_facts_bullet(now): return False`.
The manifest cannot then prove that this up finished, and the stopped-part-way remedy (keep a copy, put the file back, run again) is safe in both states.
The finder's proposal, to require that no bullet the plan over `was` would move is still in `## §B`, cures the cited instance alone.
It still answers finished where the adopter's edit reworded the pending bullet, with the same loss.

**Left-shift gate.** Two more cases in `check_kickoff_facts_moved`, run by the leg `govkit selftest`, both with the predecessor finished, a bullet added at a free tag and the overlay cut.
One edits an unrelated manifest line, and the other rewords the pending bullet.
Both assert `stopped part way`, and both are seen red on the present code.

### H2 — a finished up is called stopped once the manifest has moved, and the remedy strips the overlay

**Finding:** 8 (high).

**Where:** `tools/govkit/steps/kickoff_facts_moved.py@98f65a2e:100`, with the undo it leads to at `tools/govkit/steps/kickoff_facts_moved.py@98f65a2e:114`

**What is wrong.** `remove_stopped_up` judges the manifest at the path that the image lists, and never asks where the target's `manifest_path` answer points now.
After a rename the listed path is absent, so `check_up_finished` returns False and the refusal prints the stopped-part-way remedy.

**Consequence.** This step's up moved three facts and finished, and the adopter then renamed the manifest, updated the answer and added a bullet.
The next up refuses and says to put the old path back from git or from the image.
With that done, the old manifest reads as unmoved, so the following up undoes the overlay and re-runs over the new manifest, which holds only the facts bullet and the added one.
In the skeptic's fixture the overlay went from three kickoff units to one, the up exited 0, and the witness then read `applied`.
No message says that the facts are gone, although git history still holds them.
The path is narrow: it needs a renamed manifest, and a finished `-2` up that is not recorded `applied` or was run by hand.

**Fix (the finder's fix was rejected; this is the skeptic's corrected fix).** In `remove_stopped_up` compute `rel = pre.read_manifest_path(target)`.
Call the manifest renamed where `rel` is set, differs from the image's manifest path, exists as a file, and `check_facts_bullet` holds over its bytes.
Only then treat the up as finished: refuse before any undo, whatever the listed old path holds (absent, its before bytes or edited), and write nothing.
Print the up-finished remedy, naming `rel` as the manifest to delete the bullet from.
Where `rel` equals the listed path, keep the present `check_up_finished` judgment, so that a cut-short manifest still reads as stopped.

**Left-shift gate.** A `renamed` case in `check_kickoff_facts_moved`, run by the leg `govkit selftest`: once with the old path absent, and once with it at its before bytes.
Both assert the up-finished remedy and that all three units survive, and both are seen red on the present code.

## MEDIUM

### M1 — the down refuses over an up that never wrote anything, and neither of its remedies fits

**Findings:** 4 (medium), 9 (medium).

**Where:** `tools/govkit/steps/kickoff_facts_moved.py@98f65a2e:142`, with the condition at `tools/govkit/steps/kickoff_facts_moved.py@98f65a2e:136` and the help text at `help/upgrade-steps.md@9b127fb8:324`

**What is wrong.** `cmd_down` reads a receipt row `applied` with no `via` as proof that an up of this step ran and that its image is lost.
The forward walk writes the same row in a second history: the up only refused, the row was recorded `failed`, and a later walk passed by its witness.
`test_up_unrecorded` marks a row `via: witness` only where the record was absent or `rolled-back`, so a walk that starts from `failed` records a bare `applied`.
The new `added` case passes its rollback only because the predecessor's image is still on disk there.

**Consequence.** The predecessor moved the facts, and its image was later deleted or never committed.
The adopter adds a bullet at a held tag, the walk stops with `already holds`, the adopter deletes the bullet as told, and the next walk passes.
Every rollback past the step now stops with `down exit 1`, saying that the receipt records an up of this step.
There is no `-2` image to restore, and undoing the up's writes by hand means taking apart facts that this step never wrote.
The help page says the opposite twice: that the facts stay after exactly this sequence, and that the stop happens only `where a -2 up did run`.
The effect is contained: the down refuses, writes nothing and loses nothing.
Round 1's M2 is therefore repaired only where the predecessor's image survives.

**Fix (the finder's fix on 4 was rejected, and the one on 9 was judged instance-only; these are the skeptics' fixes).** Keep the refusal, and do not infer from git that no up ran.
Word the refusal, the docstring and `help/upgrade-steps.md` for both histories: an up of this step ran and its image is lost, or a `-2` walk stopped, wrote nothing, and later passed by its witness while the predecessor's image was gone.
Correct the help sentence `where a -2 up did run`.
Give each history its own remedy.

- If an up ran, restore the image or undo its writes, as now.
- If none ran, the skeptics give two ways out, and neither needs an image of either step. The first, from finding 9 and run by its skeptic: take the facts bullet out of `## §B`, run the rollback, then put the bullet back, leaving the overlay facts in place. The second, from finding 4: remove this step's row from `steps` in `.governance/install.json` and run the rollback again. The reverse walk then finds no record and no image, marks the row `via: witness`, and the down exits 0 and leaves the facts in place.

Putting the predecessor's image back from git history can be offered as an alternative where one was committed.
Finding 9's own proposal rests on that alone, so it cures the cited instance and leaves out an adopter who never had such an image.

**Left-shift gate.** Two more cases in `check_kickoff_facts_moved`, run by the leg `govkit selftest`.
One is `added` with its bullet deleted, and the predecessor's image removed and committed before the rollback.
The other is a target that never had a predecessor's image, whose `-2` up refused and whose facts were then moved by hand.
Each asserts the stop, that the message names the remedy, and that following the remedy lets the rollback pass.

### M2 — a manifest that the predecessor's killed up cut short is taken for a finished one

**Finding:** 5 (medium).

**Where:** `tools/govkit/steps/kickoff_facts_moved.py@98f65a2e:95`, with the docstring at `tools/govkit/steps/kickoff_facts_moved.py@98f65a2e:23`

**What is wrong.** Where the image is the predecessor's, any manifest past its before bytes makes `remove_stopped_up` return as if that up had finished.
The check that knows a cut manifest runs only for this step's own image.
The docstring says that a kill inside the manifest write refuses where the up is reached, and the help page says that the up exits 1 where a file listed by a killed old up's image is at neither state.
Both are false here.

**Consequence.** With the manifest cut inside the facts bullet, the fragment parses as an ordinary bullet.
Over three plain facts, the up exits 2 with `already holds repo.kickoff.f01` and never says that the manifest is cut.
The documented remedy for that message is to delete the bullet, and the witness then reads `applied` over a manifest that lost everything after the cut.
Where the first bullet was one that the up keeps, the up exits 0, moves the fragment into the overlay as a fact, and records the cut manifest as the before-image.
The early return is older than this fold, but the contract it breaks is new in it.
The effect is contained: the kill has to land inside one small write, the predecessor's image still holds the original bytes, and the help page tells the adopter to read `git diff` of the manifest after any kill.
This is not the accepted limit, since the witness does not hold here and the up is reached.

**Fix (judged sound).** In the `step == OLD_ID and manifest in moved` branch, return only where the manifest is no cut copy of what that up writes.
Refuse with the stopped-part-way remedy where `render_manifest_facts(...)` over the image's before bytes starts with `now[manifest]` and is longer.
Otherwise return as today, so that an adopter's edits still pass.
If this is left as it is, correct the docstring's lines 23 and 24 and the help page.

**Left-shift gate.** A case in `check_kickoff_facts_moved`, run by the leg `govkit selftest`: the predecessor's up, then the manifest cut inside the facts bullet.
It expects exit 1, `stopped part way` and nothing written.

**Not a twin.** Refuted finding 2 cites the same branch and describes another defect: the predecessor's up killed before its manifest write, with the whole manifest edited since.
This fix would not change that state, so no twin is flagged.

### M3 — no case runs the undo that puts an adopter's own overlay back

**Finding:** 6 (medium).

**Where:** `tools/govkit/steps/kickoff_facts_moved.py@98f65a2e:118`, with the arm at `tools/govkit/selftest.py@c4ebfc03:7608`

**What is wrong.** The undo either removes a file whose before is null or writes its before bytes back.
The second branch keeps the units of an adopter who already had an overlay, and no case of `check_kickoff_facts_moved` reaches it.
In `stopped`, `stopped-kit` and `own-kit` there was no overlay before the up, so the file is removed.
`torn`, the only case with an adopter's overlay, refuses first and then starts from the bytes put back by hand.

**Consequence.** The branch can be replaced by `pass`, by an unconditional removal, or by a write that translates CRLF, and the arm stays green.
The arm's docstring says that the `-kit` cases catch a skipped undo, and they cover only the removal.
The code is right today: the skeptic ran the branch over a CRLF overlay with an adopter's unit, and both files came back byte for byte.
Only the check is missing, on the branch that preserves an adopter's data in a program about to freeze.

**Fix (judged sound).** Add a walked case: commit an adopter's own unit with CRLF line endings, as `torn` does with LF, run the predecessor's up, and put only the manifest back.
Assert that the walk records `applied`, that `read_units` equals `{**moved, **extra}`, and that the rollback returns the overlay to its original CRLF bytes.

**Left-shift gate.** That case, run by the leg `govkit selftest`, seen red with the else branch replaced by `pass` and again with it replaced by a removal.

## LOW

### L1 — the arm's docstring claims conditions of the down that no case holds

**Finding:** 7 (low).

**Where:** `tools/govkit/selftest.py@c4ebfc03:7626`, over the conditions at `tools/govkit/steps/kickoff_facts_moved.py@98f65a2e:136`

**What is wrong.** The docstring says that `lost` fails with any of `cmd_down`'s other conditions taken out.
Two terms of the receipt test can go with the arm green: `r["id"] == STEP_ID` and `r["state"] == "applied"`.
The receipts of `lost` hold one row, this step's, and it is always `applied`.
The guard that the answered manifest exists can go too, since no variant drops the answer or the file.

**Consequence.** The shipped code is right, so this is a docstring that claims too much and a coverage gap.
Without the id test, the predecessor's `applied` row would make the down refuse a rollback and name an image that never existed, and nothing would red.

**Fix (judged instance-only; this is the skeptic's class-level fix).** Add two receipt variants: the predecessor's `applied` row without `via` beside this step's row marked `via: witness`, and this step's `failed` row with a valid `failure`.
Add two target variants over the real `applied` receipt with both images absent: no `manifest_path` answer in `deploy.toml`, and the answered manifest file absent.
Each expects exit 0 and `restored nothing`.
Otherwise narrow the docstring to the conditions that the arm does cover.
The finder's proposal, the two receipt rows alone, cures the cited instance and leaves the target guard removable.

**Left-shift gate.** The same four variants, run by the leg `govkit selftest`, each seen red with its own condition removed.

## Folding H1, H2 and M2 together

All three change how `remove_stopped_up` tells a finished up from a stopped one, so fold them as one decision.
Each fix was judged alone, and no skeptic judged them combined.
H1 and H2 meet in one state: the image's before bytes already carry the facts bullet, and the manifest was renamed.
H2's test then holds over a bullet that the predecessor left, which is the evidence H1 rules out.
The fix pass settles which remedy that state gets, and holds it with a case.

review-shape kind=diff-review round=2 intensity=full coverage=skip at=synth raw=9 confirmed=7 refuted=2 merged=0 unverified=0 blocker=0 high=2 medium=4 low=1 agents=11 out-tokens=120254 trigger=- shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=- count=2 state=-

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | correctness | tools/govkit/steps/kickoff_facts_moved.py@98f65a2e:74 | high | high | confirmed | Reproduced with the shipped program on a scratch fixture. Setup: the predecessor finished over one bullet, beside an adopter unit `repo.rule-01-own`, and a bullet was then added at the free tag f02. I staged the -2 up as killed inside its overlay write (its image present, the manifest at its before bytes, the overlay empty) and added one unrelated line to the manifest. The next up exits 1 naming both files and says `that up finished and the file was edited since ... add each new fact ... delete its bullet ... run the update again`. check_up_finished (lines 71-79) tests only that the facts bullet is in `now` and that `now` is no prefix of the render. It never asks whether `was` already held that bullet. I followed the remedy, adding the fact through the overlay writer and deleting the bullet. The witness then exits 0 `applied`, and `repo.rule-01-own` is gone from the overlay. The walk runs the witness first, so no later up catches it. The refusal does name the overlay, and the file is in git, so the loss is recoverable. The path needs a kill inside the write plus a manifest edit, hence high and not blocker. Fix: the main proposal, no planned bullet text still in §B, leaves a hole. I also ran the case where the adopter's edit rewords the pending bullet itself. The old text is then absent from §B, so the proposed test would still answer finished, with the same loss. Only the proposal's alternative covers that case. | instance | - | class:printed-remedy-discards-unchecked-work |
| 2 | correctness | tools/govkit/steps/kickoff_facts_moved.py@98f65a2e:95 | medium | - | refuted | Pre-existing at the base. The behaviour is real: with the old up's overlay whole and one manifest line added, the program exits 2 with `already holds repo.kickoff.f01, f02, f03` and writes nothing. At a8126557, write_stopped_image does the same. Its loop passes the overlay at its after hash, meets the manifest past its before bytes, and returns under `if rel == manifest or ...: return`, with the comment `The manifest is written last: past its before bytes, the up finished`. pre.cmd_up then plans the same tags and raises the same exit 2. The fold carried that condition over unchanged at lines 95-96. The help page was equally wrong for this state at the base, which said that where the old up was killed before the manifest the successor `takes its before-image over and finishes the move`. The fold's new sentence says `only where` the overlay is at either state, which is a necessary condition. Nothing is written or lost at the stop. The proposed fix also adds a loss. After a finished old up, an adopter may have removed the facts bullet from §B and added another bullet while the overlay is still at its after hash. The fix would undo the overlay and drop units whose bullets are no longer in §B. | unsound | - | - |
| 3 | correctness | tools/govkit/steps/kickoff_facts_moved.py@98f65a2e:169 | low | - | refuted | Pre-existing, so out of scope. `git show a8126557:tools/govkit/steps/kickoff_facts_moved.py` holds the identical line in cmd_witness: `units = ov.iu.parse_unit_rows(path.read_bytes().decode("utf-8"), pre.OVERLAY)[0] if path.is_file() else []`. Its main also catches only pre.Refusal. The docstring sentence `An overlay the reader refuses counts the units that parse` is in the base too, and this fold only re-wrapped it. The behaviour described is real: a strict decode raises an uncaught UnicodeDecodeError. This diff neither introduced it nor made it newly reachable, since the witness reached that line under the same conditions at the base. | sound | - | - |
| 4 | seams | tools/govkit/steps/kickoff_facts_moved.py@98f65a2e:142 | medium | medium | confirmed | Reproduced in a scratch fixture through run_step_walk and run_reverse_walk. I ran the predecessor's up, deleted its image, added a bullet at a held tag and walked. The walk stopped `failed` with exit 2 `already holds repo.kickoff.f01`, and no -2 image was written. I deleted the bullet and walked again: `skipped (witness holds)`, row `{'introduced': None, 'state': 'applied'}` with no `via`, still no -2 image. The rollback then stopped with `down exit 1: ... facts-to-overlay-2.before.json absent, the receipt records an up of this step ...`. The control run with the predecessor's image kept went to `rolled-back`. The refusal is therefore false here, because no -2 up wrote anything. There is no image to restore, and undoing `the up's writes` means dismantling the predecessor's facts. help/upgrade-steps.md says the facts stay `too after a walk that stopped at the -2 step and passed once you deleted a bullet`, and limits the stop to `where a -2 up did run`. Both are wrong in this state. The base also stopped here, through the witness, but the false refusal, its remedy and the help text are new in this fold, and the M2 repair misses this case. The `lost -2 image` limits documented as accepted cover the opposite case, a silent pass. The effect is contained: it needs the predecessor's image gone, it refuses, and it loses no data. On the fix: its example way out, exit 0 when git shows no -2 image in the index or history, would silently pass a real up whose staged image was discarded before a commit. The help page names exactly that loss (`an index discarded before the commit`), so that branch reopens what the refusal guards. | unsound | - | new:record-read-as-one-of-its-two-histories |
| 5 | seams | tools/govkit/steps/kickoff_facts_moved.py@98f65a2e:96 | medium | medium | confirmed | Reproduced by spawning the real program over the predecessor's fixture: predecessor's up run, then the manifest cut inside the facts bullet at `- The orientation facts are level-2 units the`. (a) Three plain facts: witness exits 1, the up exits 2 with `already holds repo.kickoff.f01`, and never says `stopped part way`. (b) First bullet one the up keeps: the up exits 0, moves the fragment into the overlay as repo.kickoff.f01, records the cut manifest as the -2 before-image, and the witness then exits 0. Line 95-96 returns before `lost` and `check_up_finished` are reached. SCOPE: at the base, `write_stopped_image` also returned for a predecessor manifest past its before bytes, so that code path is not new. What this diff introduced is the contract it breaks. Docstring lines 23-24 say a kill inside the manifest write refuses the same way where the up is reached. The new help paragraph says the up exits 1 and writes nothing where a file a killed old up's image lists is neither as found nor as left. The diff also added the cut-manifest check for this step's own image only. The case is not the accepted `can read applied` one, since here the witness exits 1 and the up runs. The effect is contained: it needs a kill inside a small write, the predecessor's image still holds the original bytes, and the help tells the adopter to read `git diff` of the manifest after any kill. The fix holds by reading: a cut copy is a strict prefix of the render over the image's before bytes, an edited finished manifest is not, and putting the manifest back leads into the existing undo branch. | sound | - | class:invariant-held-on-one-admission-path |
| 6 | verification | tools/govkit/steps/kickoff_facts_moved.py@98f65a2e:118 | medium | medium | confirmed | Read all 14 walked cases of `check_kickoff_facts_moved` at bc9117b168. The else at line 117-118 needs a non-null overlay `before`, the overlay in `moved`, nothing in `lost` and the manifest unmoved. Only `torn` commits an adopter overlay before the up. Its first walk refuses, and its second starts from the before bytes put back, so `moved` is empty. `stopped`, `stopped-kit` and `own-kit` have a null `before` and take the unlink. `early` and `early-kit` have nothing moved, `touched`, `halted` and `reworded` refuse, and `edited` and `added` return at line 96. So no case runs the write that preserves an adopter's own units, and this diff introduced that branch. The code is right today: I ran it with an adopter unit in a CRLF overlay, the predecessor's up and the manifest put back. The up undid and re-moved, and the down returned both files byte-identical. Only the check is missing, on a data-preserving branch of a program about to freeze. The proposed case discriminates by reading: with `pass` the re-run meets the held tags and refuses, with an unlink the adopter's unit is lost, and with a newline translation the CRLF comparison after rollback fails. | sound | - | gate:govkit selftest |
| 7 | verification | tools/govkit/selftest.py@c4ebfc03:7626 | low | low | confirmed | Judged from source. The selftest docstring says `lost` fails when `cmd_down` is left the predecessor's `or any of its other conditions taken out`. `lost` starts from `recorded = []`, and run_walk drives only the -2 row, so its receipt never holds another step's row. The five label variants are: no receipt, `{`, `[]`, the same row marked `via: witness`, and the manifest at its before bytes. No variant holds a `failed` row or another id. The other cases that reach a rollback (`moved`, `added`, `fresh`, `stopped`, `early`, the -kit cases) still have an image on disk, so check_up_recorded is never consulted there. Removing `r["id"] == STEP_ID` or `r["state"] == "applied"` from tools/govkit/steps/kickoff_facts_moved.py@98f65a2e:136 therefore leaves the arm green. The shipped code is right, so the effect is an overclaiming docstring and a coverage gap. On the fix: its two rows would go red for the id and state conditions. The docstring says `any`, though, and `cmd_down` also guards on `rel and (target / rel).is_file()`. No `lost` variant drops the manifest_path answer or the manifest file, so that guard stays removable with the arm green. | instance | - | class:filter-term-no-fixture-reaches |
| 8 | intent | tools/govkit/steps/kickoff_facts_moved.py@98f65a2e:100 | high | high | confirmed | Reproduced in a scratch fixture made with build_fact_fixture. The -2 up moved 3 facts. I committed, ran git mv of kickoff/MANIFEST.md to docs/M.md, updated the manifest_path answer, added one bullet and committed. `witness` exited 1 (`1 bullet(s) would move`). `up` exited 1 naming kickoff/MANIFEST.md with `that up was stopped part way ... put the file back from git or from the base64 before`. I wrote the image's `before` bytes back to that path, as told. The next `up` exited 0 with `undid an up ... stopped part way, put back .governance/instructions.toml`, then `1 fact(s) moved`. The overlay went from 3 repo.kickoff. units to 1, and `witness` exited 0 `applied`. In the code, `now[manifest]` is None for the renamed path, so check_up_finished returns False at line 74 and the wrong remedy is chosen. Once the old path is restored, `manifest in moved` is false and the undo strips the overlay. remove_stopped_up is new in this diff (the base has write_stopped_image). The path is narrow: it needs a renamed manifest plus a finished -2 up whose witness now answers 1. The result is a silent loss, although git history still holds the units. On the fix: the direction is right, and its undo guard is limited to `a different file`. Its first clause is not: it treats the up as finished wherever the listed manifest is `absent or lost` and the answered manifest carries the facts bullet. With no rename those are the same file. A manifest cut short after the facts bullet would then be called finished, which defeats the prefix test in check_up_finished, breaks the existing `[aPW-1 H1]` cut-manifest check, and gives a remedy that keeps the truncated manifest. | unsound | - | class:printed-remedy-discards-unchecked-work |
| 9 | intent | tools/govkit/steps/kickoff_facts_moved.py@98f65a2e:142 | medium | medium | confirmed | Reproduced in a scratch fixture with the committed program. The predecessor's up ran, its before-image was removed and one bullet was added. The -2 `up` exited 2 ('already holds repo.kickoff.f02 · nothing written') and left no before-image on disk. With the bullet deleted, `witness` exited 0. With a hand-written receipt row `applied` and no `via`, `down` exited 1 with 'before-image ...facts-to-overlay-2.before.json absent, the receipt records an up of this step'. The walk does write that row: run_step_walk in upgrade_steps.py sets `via` only where test_up_unrecorded holds, meaning a walk-start state of None or `rolled-back`. A walk that began with `failed` therefore records a bare `applied`. No -2 image ever existed, so 'restore the image' cannot be followed, and 'undo the up's writes by hand' names writes this step never made. help/upgrade-steps.md says the stop happens 'where a `-2` up did run' and that facts the old step moved stay 'after a walk that stopped at the `-2` step and passed once you deleted a bullet'. Both are wrong once the old image is gone. The refusal is new in this fold. The effect is contained: nothing is written, and the path needs the predecessor's image missing. On the fix: putting the predecessor's image back made `down` exit 0 when I ran it, so it cures the cited case. It does not cover an adopter who never had a predecessor image, for example one whose -2 up refused and who then moved the facts and typed the facts bullet by hand. That adopter reaches the same row and the same refusal with nothing in git history to restore. I also ran `down` with the facts bullet taken out of §B, and it exited 0 with no image of either step. | instance | - | new:record-read-as-one-of-its-two-histories |
