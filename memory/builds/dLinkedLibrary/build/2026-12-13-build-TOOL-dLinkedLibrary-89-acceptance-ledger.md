# TOOL-dLinkedLibrary-89 — acceptance ledger

**Serves:** log TOOL-dLinkedLibrary-89
**Caused-by:** TOOL-dLinkedLibrary-89

No merge bar, no self-test suite and no gate leg ran in this pass. Its probes ran on 2026-12-13 from base
`e550e0966c7c00fcc74350fea485983a08eec2f3` under `python3`: the criterion's own command,
`python3 tools/memory-tree/adopt_program.py --fixture --plant ci-census`, whose scratch trees the plant builds
under the system temp directory, one per case of `tools/memory-tree/adopt_program.py#FX_CI_HEADERS`, and an
in-process read of each such tree through `tools/memory-tree/adopt_program.py#read_ci_jobs`. The red halves ran a
scratch copy of the kits under the system temp directory, initialised as a git repository, with one staged break
each. Every line marked OWED is the main loop's at the close, as are the legs of the spec's Gates section.

**Evidences:** TOOL-dLinkedLibrary-89
- AC1 — `refused: opaque step inputs cmd` — the plant printed `TOOL-dLinkedLibrary-89 AC1 · held`: `release`, whose script runs `"$[[ inputs.cmd ]]"`, reads that state and `test` beside it reads `importable` through `adopt census`. OWED: the arm's RED-first observation inside the plant, and `spec tokens (a spec's own names resolve)` and `memory hygiene`.
- AC2 — `DEPLOY_CMD: $[[ inputs.cmd ]]` — the plant printed `TOOL-dLinkedLibrary-89 AC2 · held`: both plain jobs of the tree whose top-level `variables:` maps it read `refused: opaque step inputs cmd`, the hit routed through `tools/memory-tree/adopt_program.py#derive_ci_file_refusal`. OWED: as AC1.
- AC3 — `importable` — the plant printed `TOOL-dLinkedLibrary-89 AC3 · held`: both plain jobs of the tree whose header gives `stage` the default `test` read `importable`, and every `FX_CI_HEADERS` tree's rows are its jobs alone, so no row named `spec` or `inputs`. Red when staged: a scratch mutant dropping `spec` from `tools/memory-tree/adopt_program.py#GITLAB_JOB_WIDE_KEYS` and the header's blanking read a `spec` row in each tree, the AC1 tree's grading `npm publish` (DERIVED). OWED: as AC1.
- AC4 — `python -I` — a scratch copy of `tools/memory-tree/adopt_program.py` whose `read_ci_interpolation` returns None before its scan, the one `$[[` test both S2 and S3 call, ran the plant by `python3 -I`: `release` of AC1's tree read `importable`, and the AC2 tree's two jobs too, each case printing MISSED while every other case held (DERIVED). OWED: none beyond AC1's.
- AC5 — `interpolation refuses` — `grep -n 'interpolation refuses'` over `help/adopt.md` at this tip prints S5's sentence in the census section, and over `git show e550e0966:help/adopt.md` it prints nothing, exit 1. OWED: none.

Every plant case held at the tip, the 83 and 84 cases included, and the plant closed `ci-census · held`.
