# TOOL-dGradedGrowth-3 — acceptance ledger

**Serves:** log TOOL-dGradedGrowth-3
**Made-by:** lease-dGradedGrowth
**Caused-by:** TOOL-dGradedGrowth-3

No merge bar, self-test suite or gate leg ran in this pass but the naming lexicon, which answered `OK` for each
new function name. Every observation below is a pass-time probe of this unit's own code on 2026-12-20, over base
`2b233f34` with the pass's changes in the working tree. The staged breaks ran in process, through a scratch script
outside the repository that loads the modules with one line changed and reads each plant's run by the new
`SELFTEST_ROWS` rows. The main loop still owes the seen-red lines for the three `New arm:` lines of the spec, at the
close, over the leg `tags positional selftest`.

**Evidences:** TOOL-dGradedGrowth-3
- AC1 — `gov_tag.py --fixture --plant positional-line-break` — exited 1, printed each of the four references as `unlisted` once, counted 4 unlisted, and held no `Traceback`; with the base's `gov_tag.py` and `positional.py` the plant ended in `ValueError: invalid literal for int()`, and with the shared reader split by `splitlines`, or read in text mode, the references after the breaks went unlisted.
- AC2 — `gov_tag.py --list-positional` — printed the same bytes before and after the change, compared with `cmp`, 2138 rows each (DERIVED: the command at `2b233f34` and over the working tree).
- AC3 — `positional — handed:` — AC1's run printed one such line, at line 12 of the handoff, and the plant's own `git grep -n` counted the copy at line 12; with `read_tracked_text` reading in text mode the run counted 0 handed copies and 5 unlisted, the copy among them.
- AC4 — `gov_tag.py --fixture --plant positional-handed-listed` — exited 0, printed one `positional — listed copy:` line naming the handoff, the reference and the brief, and `0 stale`, and no `gone from the tree`; after the plant's `shrink` the note was absent and the check exited 0. The base's code exited 1 with the row named `gone from the tree`.
- AC5 — `removed: rc=1, stale named` — `gov_tag.py --fixture --plant positional-stale` printed it and exited 0; with every row outside the graded population noted instead, its three rows went red.
- AC6 — `gov_tag.py --fixture --plant positional-no-roles` — printed `the tree without a handoff: rc=0`, then exited 2 with a refusal naming `roles_lib.py`; with the `except LookupError` of `load_roles_lib` removed it ended in a `LookupError` traceback, and with the loader called for every tree the twin refused and its line was absent.
- AC7 — `git grep -n 'listed copy'` — printed lines in `help/tags.md`, `tools/playbook/README.md` and the docstring of `tools/playbook/positional.py`, each saying the note is not red and that `shrink` drops the row.
- AC8 — `gotchas.py --for-paths tools/playbook/gov_tag.py` — listed `splitlines-cuts-a-record-at-a-unicode-break`, anchored at `tools/playbook/gov_tag.py#read_positional`.

Two behaviours no criterion numbers were probed too. A record holding a lone carriage return above a citation
written before the check was red at the base and is printed as grandfathered now. A `git grep` over a broken index
read as no citation at the base and raises `TagError` now.
