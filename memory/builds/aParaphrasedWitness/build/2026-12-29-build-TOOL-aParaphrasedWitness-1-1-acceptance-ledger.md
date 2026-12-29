**Serves:** log TOOL-aParaphrasedWitness-1
**Caused-by:** TOOL-aParaphrasedWitness-1

# Acceptance ledger — the kickoff-facts step's successor

Node `a`, 2026-12-29, Python 3.15. The unit's builder made each observation, and no gate, suite or bar ran. `<base>` is a scratch
clone at `aa8fd920`, ahead of the unit, and `<clone>` one holding the unit's bytes. Each has the owner's overlay of commit
`19b0156fae` committed on top. `<probe>` is the script of the spec's section 4, taken from it byte for byte.

**Evidences:** TOOL-aParaphrasedWitness-1

- AC1 — `python -I <program> witness <clone>` — exit 0, `36 repo.kickoff. unit(s) in .governance/instructions.toml, none judged: applied`.
  The old program's witness exits 1 there and over `<base>`, naming `repo.kickoff.f08`.
- AC2 — `python -I <program> witness <t>` — called by the arm: exit 1 before the up with `carries no facts bullet`, 0 after it, 1 with
  `1 bullet(s) of ## §B would move` once a bullet is added, and 0 with no `manifest_path`. Before, there was no program.
- AC3 — `python <scratch>/facts_probe.py <gov> <dir> fresh` — before, `AssertionError: no row kickoff-manifest/facts-to-overlay-2`. After,
  `walked` shows the image at the `-2` id alone and `M`, `A` and `A` in the index column for the manifest, the overlay and the
  image. `rolled back` shows no image, the manifest `before` and no overlay. The walk's own `.governance/outbox/` is untracked beside them.
- AC4 — `facts_probe.py <gov> <dir> moved` — `applied` with `via` `witness`, then `rolled-back`, and the three lines show the same images,
  manifest, overlay and empty status.
- AC5 — `facts_probe.py <gov> <dir> stopped` — `applied`, the image at the `-2` id alone, all three paths staged, and the rollback leaves
  the manifest `before` and no overlay. `early` prints the same two lines.
- AC6 — `facts_probe.py <gov> <dir> edited` — `exit 2`, `already holds repo.kickoff.f02 · nothing written`, and `start` and `walked` are
  the same but for their label.
- AC7 — `python tools/govkit/upgrade_steps.py list --ids` — both ids, where `<base>` prints the old one alone. The count over
  `memory/project/landed-steps.txt` is 2, and was 1. The diff of the frozen program and of `.governance/install.json` is empty.
- AC8 — `python <clone>/tools/govkit/govkit.py update --target <clone> --write` — exit 0, `skipped (witness holds)`, and the receipt lists the
  `-2` id `applied`. Over `<base>` it exits 1: `gov first: kickoff-manifest/facts-to-overlay: listed applied, and its witness does not hold`.
- AC9 — `grep -c '"kickoff_facts_to_overlay.py", "' tools/govkit/selftest.py` — 0, and 2 before. The count of
  `check_kickoff_facts_moved(` is 2, and was 0. After the arm, `derive_unrun_steps` names no line of either program.
- AC10 — `grep -c 'facts-to-overlay-2' help/upgrade-steps.md` — 3, and 0 before. `help/orientation-card.md` gives 1, and 0 before. The page
  was read whole beside a probe of `derive_reverse_steps`: over a receipt recording the old id `applied` or `failed`, a rollback
  to the release-0 pin is refused with `its down is owed`, and one to `80db9c1e` passes.

## The new arm under its four breaks

`check_kickoff_facts_moved` was called directly over a scratch directory, each break put into a clone's
`tools/govkit/steps/kickoff_facts_moved.py` and taken out again. With no break it prints no `FAIL` line.

| The break | What the arm printed |
|---|---|
| the text comparison restored in the witness | `moved` fails with `witness does not hold after up`, and so do AC2's applied answer, `fresh`, `stopped` and `early` |
| the step id left the predecessor's | `fresh` fails, its writes unstaged and the image at the old id, and so do `stopped`, `early`, `edited` and the rollback of `moved` |
| the take-over removed | `stopped` fails with `exit 2`, and `early` with both images present |
| the manifest condition removed | `added` fails, the image taken over and the added bullet lost. The five cases of the spec stay green, so this sixth one was added: deviation 1 |

The main loop owes the seen-red lines at the close, and the held `govkit selftest` leg waits for the owner's typed opt-in.

## Round 1's repairs

The fix pass of round 1 made these observations, by the same direct call of the arm. Each break was put into a scratch clone's copy of the
program, or of the row, and the arm printed no `FAIL` line without one. Over the program as the review read it, every case
below but `kept` fails too.

- H1, `reworded` — this step's finished up unrecorded, a fact reworded and a bullet added: the walk stops with `exit 1`, and both files keep
  their bytes. Red with the refusal of `remove_stopped_up` taken out. The words it stops with changed in round 2, below, here and in
  the three lines after it.
- H1, `halted` — this step's up killed before its manifest write and the overlay reworded: `exit 1`, and nothing moves. Red with the refusal
  taken out.
- H1, the cut manifest — the manifest cut short after the facts bullet, and the up called by hand: `exit 1`, nothing written. Round 1 held
  it by a test for a cut copy, which round 2 took out with the function that made it.
- H2, `torn` — the predecessor's up killed inside its overlay write, over a unit of the adopter's own: `exit 1`, no `-2` image, the old image
  intact. With the overlay put back, the next walk moves the facts beside that unit. Red with the refusal taken out.
- M2, `added` — the bullet deleted after the stop, the walk passes with no `via`, and the rollback reads `rolled-back` with the facts and the old
  image as they were. Red with `reverted` taken out of the row, and with the predecessor's image not asked for in `cmd_down`.
- M2, `lost` — a real `-2` up, its image deleted: the rollback stops with `down exit 1` naming the image. Red with the down left the
  predecessor's. Over no receipt, one that does not parse, one that is no object, a row with `via` and a manifest already restored, the
  down exits 0. Each of those is red with its own condition taken out.
- M3, `touched` — the predecessor's up killed before its manifest write and the overlay reworded since: `exit 1`, the old image and the edit
  intact. Red with the refusal taken out.
- M4, `kept` — the witness exits 0 over a bullet the up keeps, printing `1 bullet(s) kept as guide text`. Red with `if rows or kept:`.
- L1, `early-kit`, `stopped-kit` and `own-kit` — the playbook kit at another prefix after the kill: the walk applies, the manifest names the
  write command there, and the rollback restores the bytes from before the killed up. Red with the undo skipped and the image kept.

The breaks of the first pass were taken again where the code still has them: the text comparison, the step id, `remove_stopped_up` not called,
and its return over the predecessor's finished up taken out, which now reds `edited` beside `added`. AC1, AC7 and AC8 and the spec's probe cases
were run again over the repaired program and print what the lines above say. One line differs: a stopped up is undone and started afresh, not
taken over (deviation 2), and AC5's two lines read the same.

A manifest cut short by a kill inside the up's own write is not repaired. Cut before the first bullet of `## §B`, or after the facts bullet, it
reads applied to the witness, and the walk stages it. The write is the predecessor's code, which this unit leaves as it is, and the program and the help page say so.

## Round 2's repairs

The fix pass of round 2 made these observations by the same direct call of the arm, its case list narrowed to the cases a break is for. Each
break went into a scratch clone's copy of the program, or of the row. With no break the arm printed no `FAIL` line, every case included. `<round 1's>` is
the program as this round's review read it, at `bc9117b1`.

- H1 and H2, the refusal — `check_up_finished` and the two remedies are gone, and the up decides on bytes. Each refused case stops with
  `exit 1`, names what differs and the image, prints one remedy, and writes nothing. The arm then follows that remedy: the overlay put back from git
  where it was cut, the update run again, each bullet left added unless the overlay holds its fact and deleted, the update run once more. All ten end
  `applied` with every unit and fact kept, and all ten fail with the refusal taken out. That held for those ten alone: each bullet in them could
  move, and each overlay was committed. Over a bullet the write command refuses the remedy did not end, and it lost a unit never committed. Round 3, below.
- H1, `pending` and `pending-reworded` — the predecessor finished over one bullet beside the adopter's own unit, a bullet added at a free tag, this
  step's up killed inside its overlay write, then another line of the manifest edited, or that bullet. `<round 1's>` program stops
  with `that up finished`.
- H2, `renamed`, `renamed-back` and `renamed-copy` — this step's finished up unrecorded, the manifest renamed and a bullet added, the old path
  absent, at its before bytes, and as the up left it. `<round 1's>` undoes the overlay in `renamed-back` and ends with facts lost. `renamed-back` is
  red with the answered path's condition taken out of the refusal, and `renamed-copy` with it taken out of the return over a finished up.
- Where both meet, `pending-renamed` — as `pending`, and the manifest renamed since. The overlay put back from git, the second run stops
  again over the renamed path, and the bullet added by hand ends it.
- Round 1's `touched`, `torn`, `halted` and `reworded` — led out by the same remedy. `torn` ends at the second run, which starts the move afresh.
- Beyond the arm, by a probe of the program — the first overlay write cut inside a row, where git holds no overlay; a finished up never committed, with
  the three bullets put back beside the facts bullet; and that manifest put back whole. Each remedy ended with the witness at exit 0, or the up afresh, and
  three facts. No bullet there was a refused one.
- The return over this step's finished up, and the overlay back as the image found it — the up run by hand. Red with that return taken out,
  narrowed to an answered path, or widened, and with the manifest's own condition taken out of the refusal.
- M1, `added` and `by-hand` — a walk that stopped with `already holds` and passed later, the predecessor's image removed since, or none ever there:
  the rollback stops with `down exit 1`, naming the row to remove. With that row out of `steps`, the rollback reads `rolled-back` and the manifest
  and the overlay keep their bytes. Red with the down left the predecessor's, and `by-hand` red over `<round 1's>`.
- M2 — words alone: the docstring and the help page say that a manifest the predecessor's killed up cut short is not seen, and that `git diff` of the
  manifest is the check after any kill. No case holds it.
- M3, `crlf` — the predecessor's up killed before its manifest write, over the adopter's own overlay with CRLF line ends: the walk ends `applied` with
  that unit and the facts, and the rollback returns the overlay byte for byte. Red with the undo of a file that was there left out, made a removal, or
  made a write that turns CRLF into LF.
- L1, `lost` — over the predecessor's `applied` row beside this step's `via` row, this step's `failed` row, no `manifest_path` answer, and no file at
  the answer, the down exits 0 and restores nothing. Each is red with its own condition alone taken out.
- The `-kit` cases move the kit to `vendor`, which is no tool root, so the receipt's row is what resolves it.

AC1, AC7 and AC8 and the spec's five probe cases were run again over this program, and print what the lines above say. AC8 ran over a clone of the
branch's tip, which holds the owner's edit by its merge, with this pass's files on top. No gate and no suite ran.

## Round 3's repairs

The fix pass of round 3 changed the refusal's words, the docstring, the help page and the arm. Its task let no part of a self-test suite run, so the
arm was compiled and not called. The observations are a scratch probe's, which builds each state with the predecessor's fixture builder, runs the
real row through `run_step_walk`, and does only what the printed refusal says. `<round 2's>` is the program as this round's review read it, at `e688caee`.

- H1 — over `<round 2's>` words, three states of this step's own killed up with a refused bullet in `## §B` still stop with `exit 1` at the third
  update: the overlay edited since, the first overlay cut inside its last row, and the manifest renamed since. So do two more with the old path back at
  its before bytes, one over each step's image. Over the new words all five end `applied`, every unit kept and the refused bullet still in `## §B`.
  With the facts bullet taken out of the new refusal, the first three stop again.
- H1, a state that is not one — the predecessor's first overlay cut short over a refused bullet ends `applied` under both texts. Deleting the bullets
  moves the manifest past that image, so the up starts afresh. The arm's `cut-kept` is therefore over this step's own up.
- H2 — an overlay with one unit committed and one not, cut to nothing by a killed up of either step: `<round 2's>` words end `applied` with the
  uncommitted unit gone. The new ones bring it back from the image's `before`, and the second update ends with every unit. With the image not named in
  the new refusal, the unit is gone again.
- The ten states of rounds 1 and 2 — built the same way, without a refused bullet or a loose unit, end `applied` under both texts.
- Owed to the main loop — the arm's `halted-kept`, `cut-kept`, `renamed-kept` and `torn-loose` seen red over `<round 2's>` program, and the whole arm
  seen green over this one, by a direct call.

AC1, AC7 and AC8 were run again over this program, AC8 in a clone of the branch's tip with this pass's files on top, and print what the lines above say.
The two greps of AC9 print 0 and 2, and those of AC10 print 4 and 1. No gate and no suite ran.
