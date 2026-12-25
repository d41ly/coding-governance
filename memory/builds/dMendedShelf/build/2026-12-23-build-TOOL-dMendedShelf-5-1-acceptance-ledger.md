# TOOL-dMendedShelf-5 — acceptance ledger

**Serves:** log TOOL-dMendedShelf-5
**Made-by:** lease-dMendedShelf
**Caused-by:** TOOL-dMendedShelf-5
**Origin:** written

Observed by the gov-builder pass on node d, 2026-12-23, over base `43acb3c600`, each probe running the
step's `up` verb over a thin scratch repository holding only `.memory-tree.conf` with
`ROW_DUPLICATE_PIN` and the memory-tree kit's `kit.toml`, committed, with no `memory/project`. No
gate, suite or bar ran in the pass: the walk's cases and the new arm's RED-first observation are the
main loop's at the close.

The bar-fix pass, same node and date, over base `0af227ed57`, moved the change out of the frozen
`conf_pins_to_ledger.py`, restored to blob `3f2c3ea1`, into `conf_pins_home_dir.py`, the up of the
three counted pins' `-2` successor steps (deviations 28 to 30). Its probes ran the same thin
repository shape: the frozen program's up still refuses with `no directory memory/project`, and the
new program's up gets past that arm.

**Evidences:** TOOL-dMendedShelf-5
- AC1 — `no directory memory/project` — at BASE, blob `3f2c3ea1`, run from a committed copy of BASE's `tools/`, the up refuses with `unarmed row-duplicates no directory memory/project` and leaves no `memory/`; at the tip `conf_pins_home_dir.py up --key ROW_DUPLICATE_PIN` gets past that arm, creating `memory/project`, and refuses for the thin repository's own reason, as the spec's design foresaw. The walk's `python tools/govkit/upgrade_walk.py --case up` run, which now reaches `memory-tree/row-duplicate-pin-to-ledger-2`, is OWED to the close, so the step's exit 0 on the release-0 fixture is not claimed here.
- AC2 — `python tools/govkit/upgrade_walk.py --case down` — OWED to the close; the probe observed only that the refused up leaves `memory/project` empty and `git status --short` clean, the directory untracked, and that the row's down, the frozen program's, restores nothing where no up applied.
- AC3 — `grep -n "directory" tools/govkit/steps/conf_pins_to_ledger.py` now reads the frozen program's BASE docstring, so the paragraph moved with the change (deviation 30): `grep -n "directory" tools/govkit/steps/conf_pins_home_dir.py` prints the docstring's up paragraph, lines 13 to 19, naming the home's parent directory the up creates and the empty directory a down or a refused up leaves.

