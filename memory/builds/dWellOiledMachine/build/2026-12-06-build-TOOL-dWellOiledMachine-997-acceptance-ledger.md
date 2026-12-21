# TOOL-dWellOiledMachine-997 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-997
**Caused-by:** TOOL-dWellOiledMachine-997

No merge bar and no self-test suite ran in this pass. A hook refused the bare `workspace.py --fixture`, the argv of
the 'runtime workspace fixtures' leg, so single plants ran in its place. The rest was observed on 2026-12-19 over
base `70737e988` with this pass's change applied.

**Evidences:** TOOL-dWellOiledMachine-997
- AC1 — `python tools/runtime/workspace.py --fixture --plant remote` printed `PASS remote`. The clone with no
  `origin/HEAD` was refused with the `build branch start` line naming `GOV_DEFAULT_BRANCH`, the two-remote clone
  with the `remote` line naming `GOV_REMOTE`, neither held a build branch, and the repository with no remote
  started it at its `HEAD`. With the plant written and S1 and S2 not yet, the same command printed `FAIL remote`,
  both clones `NOT refused`, and a build branch left in each.
- AC2 — the same run showed `integrate — refused · TOOL-fx-1 · remote` naming `GOV_REMOTE`. Before S2 it showed
  `no branch gov/fx/TOOL-fx-1 here or on the remote`.
- AC3 — `python tools/runtime/workspace.py --fixture --plant build-sweep` printed `PASS build-sweep`: `_build` kept
  with `the build lease reads live`, then reaped under `released`. Before S4 it printed `FAIL build-sweep`, the
  first sweep reaping `_build` with `no record names it`.
- AC4 — `git grep -l "closes TOOL-dWellOiledMachine-62"` over the build's spec folder printed this unit's spec and no
  other. `gen_build_index.py --asks TOOL-dWellOiledMachine-62 --tsv` read `INPROGRESS` and
  `TOOL-dWellOiledMachine-997` before the spec closed, and `CLOSED` and the same id after.
- AC5 — owed: `backlog.py --selftest` is a suite. In its place a direct call of the two new arms' fixtures through
  `derive_verdicts` read `[10]` for the DEFERRED row and `[]` for the `KEEP` row, and over the `backlog.py` of base
  `[]` for both. The same call with a BLOCKED row read `[10]`. The `grep` for `KEEP` printed the V10 line of
  `tools/memory-tree/README.md`.
- AC6 — `python tools/memory-tree/gen_build_index.py --check` with S7 in place and no S8 row printed 13 V10 lines,
  one for each ask of §4's table, and with the rows none (PINNED 2026-12-19). The `grep -c` over the build's
  `BACKLOG.md` printed 13 (PINNED 2026-12-19).
- AC7 — `git grep -n RESUME_SCHEDULE` over the adopt suite printed nothing, and spec 28's AC8 probe listed the four homes the criterion
  names and no fifth.
- AC8 — `gotchas.py --for-paths` over the adopt suite listed the class, the `grep -c` over `memory/gotchas/INDEX.md`
  printed 1 (PINNED 2026-12-19), and the last `grep` printed the dossier's claim and the `MAP.md` row naming
  `unattended`.
- AC9 — both `grep -c` over `help/runtime.md` printed 1, and the one over `tools/runtime/workspace.py` printed 7, two
  of them in the docstring, two in the code and three in the plants (PINNED 2026-12-19).

The existing `sweep` and `integrate` plants, which run the two functions S2 and S4 change, each printed `PASS` when
run alone.

**Owed to the close (M6):** AC5 by its own command, with its staged break. The RED then GREEN of the three arms the
spec's §7 declares, and the 'runtime workspace fixtures' leg whole: its `values`, `workspace`, `queue` and
`second-node` plants did not run here.

## Deviation — the workspace leg's budget row still counts six plants

`tools/run-gates/selftest-budgets.txt` prices 'runtime workspace fixtures' from six plants run together, and the leg
now runs eight. Files touched does not list that file, so it is unchanged. The check that compares a row's `plants=`
token with its module reads the loop kit's rows only, so nothing grades this one. Run alone, the two new plants took
about 3 s and 6 s (PINNED 2026-12-19). The close's first reading of the leg is what should re-price the row.
