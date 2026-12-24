# TOOL-dMendedShelf-7 — acceptance ledger

**Serves:** log TOOL-dMendedShelf-7
**Caused-by:** TOOL-dMendedShelf-7

Observed by the gov-builder pass on node d, 2026-12-23, over base `e0fb14437b`, whose
`tools/playbook/pins.py` is blob cc2055a1; the tip's is blob dbdbd218. AC1's fixture is two scratch
repositories under `%TEMP%`, each holding the whole tool tree at a `scripts/` prefix: one from
`git archive` of BASE, one from the worktree after the edit. No gate, suite or bar ran in the pass:
the playbook render selftest whole, and the `New arm:` line's RED-first observation, are the main
loop's at the close, and the held suite's run is owed to the owner's `slow suites:`.

**Evidences:** TOOL-dMendedShelf-7
- AC1 — `python scripts/playbook/pins.py --fixture --plant unit-class`, then `--plant new-beside` — at BASE `unit-class` printed FAILED for `the reader returns every gov unit tag` and `ValueError: the unit plant found no gov unit row`, and `new-beside` FAILED its one arm with an empty `lines`; at the tip every arm of both printed `ok`, and `--fixture` with no plant printed `green · 0 expectation(s) failed` at the `scripts/` prefix and at the worktree's `tools/` prefix alike.
- AC2 — `grep -rn --include=BACKLOG.md 51049694464 memory/builds/dMendedShelf/` — one hit, the ask row TOOL-dMendedShelf-13, naming `tools/run-gates/selftest-budgets.txt` and the held log line `held: playbook render selftest KILLED at its 180s bound, exit 124`, filed through `gov_record.py new ask`.
- AC3 — `git log --grep=TOOL-dMendedShelf-7 --format=%h e0f261ed..HEAD -- tools/run-gates/selftest-budgets.txt` — no line, and the pass's staged set holds no path of `tools/run-gates/`; the spec's status line reads `advances TOOL-aCarriedStop-6` and carries no `closes`.
