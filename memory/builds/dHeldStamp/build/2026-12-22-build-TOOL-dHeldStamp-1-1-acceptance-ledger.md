# TOOL-dHeldStamp-1 — acceptance ledger

**Serves:** journal TOOL-dHeldStamp-1
**Caused-by:** TOOL-dHeldStamp-1

This pass ran no merge bar and no self-test suite; the one gate it ran is the naming lexicon (`lexicon.py --suggest`,
OK for `read_base_list`, `check_held` and the plant's two nested helpers `read_rows` and `write_rows`). The pass
started from base `bcfa6acd19`. Every command ran from the repository root in Git Bash; the plant's scratch
repository is the one `run_plant` makes under the system temp directory.

**Evidences:** TOOL-dHeldStamp-1
- AC1 — `python tools/playbook/code_enrich.py --fixture --plant held` printed `arm ok    code-enrich held main's
  row` (PINNED 2026-12-22). Liveness: a scratch probe importing `code_enrich` with `positional.read_base_list`
  replaced by one answering `{}`, which is the old writer's behaviour, made `run_plant('held')` print `arm FAIL
  code-enrich held main's row` with `h` at C3 and return 1 (PINNED 2026-12-22). The staged break of §4, the old
  comprehension restored, is the main loop's RED observation at the close.
- AC2 — the same run printed `arm ok    code-enrich held new key` (PINNED 2026-12-22).
- AC3 — the same run printed `arm ok    code-enrich held held row` (PINNED 2026-12-22).
- AC4 — the same run printed `arm ok    code-enrich held no base` and `arm ok    code-enrich held no home`, and
  exited 0 (PINNED 2026-12-22).
- AC5 — `git grep -n "read_base_list(" -- tools/playbook/positional.py` printed the definition at line 161 and one
  call at line 197, inside `write_list`'s `if any(k not in held for k in keys):` block (PINNED 2026-12-22).
- AC6 — with the row `tools/memory-tree/ratchet.py::main` deleted from the working
  `memory/project/code-purpose-pending.txt`, `python tools/playbook/code_enrich.py --write` exited 0 and
  `git diff --exit-code -- memory/project/code-purpose-pending.txt` exited 0, the row back at
  `a052fc6b1c3de8f630a8aa83d1662f22bfc33513` against the base `743781bdbf` (PINNED 2026-12-22).
- AC7 — `git grep -n "compare base" -- tools/playbook/README.md tools/playbook/positional.py` printed the
  `code_enrich.py` paragraph of the README and the docstring of `write_list`, each saying a row the list lacks
  takes the values the compare base holds for its key; it also printed `read_base_list`'s docstring, whose text
  §4 gives, and an unrelated README line on trailers (PINNED 2026-12-22).
- seen-red — `playbook render selftest` — red `eec3edf56f` — green `eec3edf56f` — `write_list`'s last line restored to the old comprehension in a clone of eec3edf56f; `code_enrich.py --fixture --plant held` printed `arm FAIL  code-enrich held main's row` and exited 1, then all five arms ok and exit 0 once restored, a direct check standing for the suite the owner did not opt into

Owed to the close: the arm `tools/playbook/code_enrich.py plant held` observed RED on its staged break and GREEN
restored, recorded as a seen-red line; `playbook render selftest` runs the plant only on the owner's typed opt-in.
