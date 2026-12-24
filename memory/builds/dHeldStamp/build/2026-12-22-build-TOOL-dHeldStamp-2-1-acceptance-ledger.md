# TOOL-dHeldStamp-2 — acceptance ledger

**Serves:** journal TOOL-dHeldStamp-2
**Caused-by:** TOOL-dHeldStamp-2

This pass ran no merge bar and no self-test suite, and no gate: it mints no function, so the naming
lexicon had nothing to grade. The pass started from base `02e2694bdb`. Every command ran from the
repository root in Git Bash; the plant's scratch repository is the one `run_plant` makes under the
system temp directory. Each staged break below was applied in memory to the loaded module by a scratch
probe, never to the tree.

**Evidences:** TOOL-dHeldStamp-2
- AC1 — `python tools/playbook/code_enrich.py --fixture --plant held` printed `arm ok    code-enrich held main's
  row`, `a.py::h` at count 2, M1 and `widened:x` (PINNED 2026-12-22). Liveness: with `write_list`'s base carry
  read as `(1, (base[k][1][0], "seeded"))`, the plant printed `arm FAIL  code-enrich held main's row` with
  `a.py::h` at count 1 and exited 1 (PINNED 2026-12-22).
- AC2 — the same run printed `arm ok    code-enrich held held row` (PINNED 2026-12-22). Liveness: with the held
  carry read as `(1, (held[k][1][0], "seeded"))`, it printed `arm FAIL  code-enrich held held row` with `a.py::g`
  at count 1 and `seeded` (PINNED 2026-12-22).
- AC3 — the same run printed `arm ok    code-enrich held unparsable base` (PINNED 2026-12-22). Liveness: with
  `read_base_list` raising `ti.TagError` where `read_base_rows` answers None for a home that does not parse,
  it printed `arm FAIL  code-enrich held unparsable base` naming the count `x` (PINNED 2026-12-22). Keyed on
  every None answer, the break fires at the first render instead, recorded as
  `2026-12-22-build-TOOL-dHeldStamp-2-deviation-1.md`.
- AC4 — the same run printed six `arm ok` lines and `P` exited 0 (PINNED 2026-12-22). Liveness: with the
  plant's `write_rows` writing a tail one field left, `no home` and four other rows printed `arm FAIL`
  (PINNED 2026-12-22).
- AC5 — `grep -n -e "a committed merge" -e "still in progress" tools/playbook/README.md` printed lines 543 and
  545 of the `code_enrich.py` paragraph, and `grep -n "so a merge or"` over the same file printed nothing
  (PINNED 2026-12-22).
- AC6 — `python tools/memory-tree/gotchas.py --for-paths tools/playbook/code_enrich.py` printed
  `fixture-value-equals-the-fallback-it-must-tell-apart (path) · bit at tools/playbook/code_enrich.py`
  (PINNED 2026-12-22).
- AC7 — `grep -n fixture-value-equals-the-fallback-it-must-tell-apart` over `memory/map/features/playbook.md`
  and `memory/gotchas/INDEX.md` printed the dossier's `gotcha-classes` line and the INDEX row, and
  `python tools/memory-tree/gotchas.py --check` printed no line naming the record and exited 0
  (PINNED 2026-12-22).
- seen-red — `playbook render selftest` — red `99296d0a8a` — green `99296d0a8a` — `write_list`'s base carry read as `(1, (base[k][1][0], "seeded"))` in a clone of 99296d0a8a; `code_enrich.py --fixture --plant held` printed `arm FAIL  code-enrich held main's row` and exited 1, then all six arms ok and exit 0 once restored, a direct check standing for the suite the owner did not opt into

Owed to the close: the arm `tools/playbook/code_enrich.py plant held` observed RED on its first staged break
and GREEN restored, recorded as a seen-red line; `playbook render selftest` runs the plant only on the
owner's typed opt-in.
