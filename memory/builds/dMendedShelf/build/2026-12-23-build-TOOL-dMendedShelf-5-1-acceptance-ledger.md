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

**Evidences:** TOOL-dMendedShelf-5
- AC1 — `no directory memory/project` — at BASE, blob `3f2c3ea1`, run from a committed copy of BASE's `tools/`, the up refuses with `unarmed row-duplicates no directory memory/project` and leaves no `memory/`; at the tip the up gets past that arm, creating `memory/project`, and refuses for the thin repository's own reason, as the spec's design foresaw. The walk's `python tools/govkit/upgrade_walk.py --case up` run is OWED to the close, so the step's exit 0 on the release-0 fixture is not claimed here.
- AC2 — `python tools/govkit/upgrade_walk.py --case down` — OWED to the close; the probe observed only that the refused up leaves `memory/project` empty and `git status --short` clean, the directory untracked.
- AC3 — `grep -n "directory" tools/govkit/steps/conf_pins_to_ledger.py` — prints the docstring's up paragraph, lines 16 to 18, naming the home's parent directory the up creates and the empty directory a down or a refused up leaves.

