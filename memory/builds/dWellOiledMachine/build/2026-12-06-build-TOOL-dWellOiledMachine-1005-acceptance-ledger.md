# TOOL-dWellOiledMachine-1005 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-1005

No merge bar and no self-test suite ran in this pass, and no command carrying a `--selftest` flag. The rest was
observed on 2026-12-19 and 2026-12-20 over base `d662dc8ec` with this pass's change applied, on node a. Each staged
break was made in the working tree, observed, and undone from a copy that compared equal afterwards.

**Evidences:** TOOL-dWellOiledMachine-1005
**Caused-by:** TOOL-dWellOiledMachine-1005
- AC1 — the plant `made-by-not-local` printed `does not resolve: not-local` for the first record, `does not resolve:
  malformed` for the second and `2 act id(s) in Made-by · 0 resolved`, exit 1 (PINNED 2026-12-19). With `check_causes`
  skipping the `made-by` edge it printed `0 act id(s)`, `green` and exit 0 (PINNED 2026-12-19).
- AC2 — the plant `made-by-bound` printed no `record causes: causes ·` line and `2 act id(s) in Made-by · 2 resolved`,
  exit 0 (PINNED 2026-12-19). With `check_act_binding` accepting `local` alone it printed `1 resolved`, a finding for
  the act only the remote holds, and exit 1 (PINNED 2026-12-19).
- AC3 — with `KIT` an empty scratch directory the answer opened `refused: no runtime kit holding bindings.py`; with
  `subprocess.run` stubbed to exit 1 printing nothing it read `refused: bindings.py --read exited 1: it printed
  nothing`. A stubbed timeout and an id that is not act-shaped each opened `refused: ` too.
- AC4 — over the live tree, 14,862 graded records with 11,697 legacy rows, `check_causes` gave no `Made-by` finding
  and no refused header; it asked of 0 act ids and the headers name 0 (PINNED 2026-12-19). The population is empty, so
  this proves only that no landed record turns red.
- AC5 — the `grep -c` over the kit descriptor printed 1 (PINNED 2026-12-19), and `help/runtime.md` holds a `Made-by`
  line naming `not-local`, which it did not at the base.

S2's branches no plant reaches were probed over a hand-built grading, the binding read stubbed: a root kind's record
is graded, a root kind's refused header is one finding, a refused header the cause arm prints is not printed twice,
an act id in prose or in a legacy record is not asked, and one act named by two records is asked once.

**Owed to the close (M6):** the legs of the spec's section 7, and the RED-first observation of the two new arms as
their suite runs them. The live `--check` is red for a reason this pass did not make: four build READMEs, `aMutedBox`,
`aNamedWedge`, `dFreeFlow` and `dQuickFold`, opened after the root drain and name no `caused-by` (PINNED 2026-12-20).

## Deviation — the plants' bindings are written by the runtime kit's own writer

The spec's S4 says `write_fixture` writes the plants, and its inventory names one new function. The gotcha
`fixture-plants-a-state-no-writer-makes`, which bit this file, asks that a fixture reach a state through the writer
production uses. So a second function, `write_made_by_bindings`, called by `write_fixture`, runs `bindings.sh
write_binding` for each well-formed binding. The malformed one is made by git plumbing, since that writer refuses it.

## Deviation — the hygiene suite's assertion floor

The spec does not name `FLOOR_ASSERTIONS` in `tools/memory-tree/check-memory-hygiene.test.sh`, a file it lists. The new
arms add seven assertions, so the floor moves from 919 to 926 (DERIVED), counted by reading and owed to the close.
