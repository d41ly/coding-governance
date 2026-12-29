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
