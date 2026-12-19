# TOOL-dLinkedLibrary-50 — acceptance ledger

**Serves:** log TOOL-dLinkedLibrary-50
**Caused-by:** TOOL-dLinkedLibrary-50

No merge bar, no self-test suite and no gate leg ran in this pass. Its probes ran on 2026-12-06 from base
`80a4eb95fc7221c055c98e11e61d58d7baac7ee9`: `python tools/codebase-map/dossier_move.py --fixture` over
every plant and with `--plant missing-argument` and `--plant other-slug`, every case building its map under
the system temp directory and removing it after; the CLI calls and greps the criteria spell, over this
tree; and in-process probes staging a break in `tools/codebase-map/dossier_move.py` for each new plant.
Every line marked OWED is the main loop's at the close, as are the gates of the spec's section 7 and the
RED-first observation of its `New arm:` line.

**Evidences:** TOOL-dLinkedLibrary-50
- AC1 — `missing-argument` — `python tools/codebase-map/dossier_move.py --fixture --plant missing-argument` printed `fixture missing-argument · PASS`: `tools/codebase-map/dossier_move.py#main` for `apply` and for `plan`, each without `--build` and each without `--unit`, exited 2 printing `the following arguments are required:` and the missing flag (DERIVED by the plant's own assertion). `python tools/codebase-map/dossier_move.py apply --unit TOOL-x-1` in gov exited 2 with `--build` on its stderr. Staged in process, a parser defaulting `--build` with `tools/codebase-map/map_lib.py#require_adopted_root` refusing failed the plant (DERIVED from the builder's probe). OWED: the selftest arm seen RED at the close.
- AC2 — `other-slug` — `python tools/codebase-map/dossier_move.py --fixture --plant other-slug` printed `fixture other-slug · PASS`: `apply --build tMissing` exited 2 printing `dossier-move: refused · --build tMissing names no build folder memory/builds/tMissing · nothing written`, made no such folder, called no stub and left `tools/codebase-map/dossier_move.py#read_snapshot` unchanged; `apply --build tOther --unit TOOL-tOther-1` wrote the moved record under `memory/builds/tOther/build/` serving `TOOL-tOther-1`, every stub call carrying both flags and every proposal record under that folder (DERIVED by the plant's own assertion). Staged in process, a build-folder check that creates the folder, a record path under `tFixture`, a `propose` call naming `TOOL-tFixture-1` and a `**Serves:**` line naming `TOOL-dLinkedLibrary-19` each failed the plant (DERIVED from the builder's probe). OWED: the selftest arm seen RED at the close.
- AC3 — `0 part(s) to move` — the grep `grep -nE '"dLinkedLibrary"|"TOOL-dLinkedLibrary-[0-9]+"|^(BUILD|UNIT) = ' tools/codebase-map/dossier_move.py` printed nothing on the staged tree, and `python tools/codebase-map/dossier_move.py plan --build dLinkedLibrary --unit TOOL-dLinkedLibrary-19` in gov exited 0 printing `dossier-move: plan · 0 part(s) to move · 87 seam(s) to propose` (the seam figure DERIVED at observation, as the criterion's figure line says).
- AC4 — `dossier_move.py apply --build <your build> --unit <your unit>` — `git grep -n` of that string over `tools/codebase-map/README.md`, `tools/codebase-map/test_codebase_map.py` and `tools/codebase-map/test_codebase_map.template.py` printed the `## Contents` bullet's upgrade sentence and the remedy line of each test file (DERIVED by the criterion's own command).
- S6 — `KIT_CODEBASE_MAP_VERSION` — met by this run already: `tools/codebase-map/map_lib.py#KIT_CODEBASE_MAP_VERSION` reads 1.43 (PINNED, at `ea9e93438cece52a11833bd5acbfe83d8281e7ca`) where origin/main reads 1.42 (PINNED), moved by TOOL-dLinkedLibrary-19's pass, so this pass left the constant and the `gov:kit` markers alone. OWED: the leg `kit epoch (shipped bytes move, the version moves)` at the close.
