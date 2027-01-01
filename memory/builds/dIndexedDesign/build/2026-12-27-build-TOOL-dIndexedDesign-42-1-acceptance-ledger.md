# TOOL-dIndexedDesign-42 — acceptance ledger

**Serves:** log TOOL-dIndexedDesign-42
**Caused-by:** TOOL-dIndexedDesign-42

Every observation is the builder's, on 2026-12-27, node d, over this tree at base `41d783c7aa` with the pass's edits in
place. Each scratch repository stood under `%TEMP%`, and the plants are the ones `design_lib.py --decompose-fixture` writes.

**Evidences:** TOOL-dIndexedDesign-42
- AC1 — `python design_lib.py --decompose tFix` — over `--plant fork-two-units` it exited 0 with no finding, both F1 forks
  counted as resolved; `tree_lib.read_bindings` read `-1-fork-1.md` and `-2-fork-2.md` as `bound`, kind `fork`, each to its own
  unit. With the two records' answers swapped between the units it exited 1, naming `Options` and `Pick` of each.
  Note, TOOL-dIndexedDesign-53 S15: AC1 to AC3 ran in the two-command form, `--decompose-fixture <dir> --plant <case>`, then
  `--decompose tFix` in the repository it wrote.
- AC2 — `python -c` — with both records numbered `-fork-1.md`, `build_records.read_records` over the kind marked each
  malformed, "shares fork-1 with" the other; as the plant writes them it marked neither. With a second record of
  `TOOL-tFix-1` reading `Fork: F1`, `--decompose tFix` exited 1: "TOOL-tFix-1 F1 has two records", both paths named.
- AC3 — `python design_lib.py --decompose tFix` — over `--plant fork-unrecorded`, whose third unit's fork is recorded as
  `-fork-1.md`, the first finding named `-fork-2.md` and `Fork: F1`, and the command exited 1.
  Note, TOOL-dIndexedDesign-53 S13: the findings of the run named `-1-fork-2.md`, `-1-fork-3.md` and `-2-fork-4.md`, in print
  order, and `git status --porcelain` showed no new file.
  Note, TOOL-dIndexedDesign-53 S4: the count reads the files on disk. With an untracked `-fork-5.md` in the build's folder the
  findings started at `-fork-6.md`. The count stays in `design_lib.py` until `TOOL-dIndexedDesign-46` lifts the factory's.

The other fork plants, `feature` and `unclaimed-unit` gave the exit code, the text and the finding count their rows in
`tools/memory-tree/check-memory-hygiene.test.sh` state, read by the verb alone.

Owed to the close: the legs of the spec's Gates section; check 12 over the `fork-two-units` and `fork-unrecorded` plants, which
the memory-hygiene suite runs; and the RED-first reading of the new arm, the `fork-two-units` plant, staged by numbering a fork
file by its F-item.
