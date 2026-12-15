# TOOL-dLinkedLibrary-84 — acceptance ledger

**Serves:** log TOOL-dLinkedLibrary-84
**Caused-by:** TOOL-dLinkedLibrary-84

No merge bar, no self-test suite and no gate leg ran in this pass. Its probes ran on 2026-12-13 from base
`fd2c59dabb989694904c16f00079a073a7b591f6` under `python3`: the criterion's own command,
`python3 tools/memory-tree/adopt_program.py --fixture --plant ci-census`, whose scratch trees the plant builds
under the system temp directory, and an in-process read of each `tools/memory-tree/adopt_program.py#FX_CI_JOB_WIDE`
tree, between its `tools/memory-tree/adopt_program.py#FX_CI_PLAIN_JOBS` jobs, through
`tools/memory-tree/adopt_program.py#read_ci_jobs`. The red half read the same trees through the base blob of
`tools/memory-tree/adopt_program.py`, 76's `default:`-only test and 63's job-only script keys, copied to the run's
scratch. Every line marked OWED is the main loop's at the close, as are the legs of the spec's Gates section.

**Evidences:** TOOL-dLinkedLibrary-84
- AC1 — `refused: opaque step alias variables:` — the plant printed `TOOL-dLinkedLibrary-84 AC1 · held`: both `release` and `test` of the tree holding `variables: *creds` read that state through `adopt census`. Red when observed at base: the base blob read both jobs `None`, so `importable` (DERIVED). OWED: the arm's RED-first observation inside the plant, and `spec tokens (a spec's own names resolve)` and `memory hygiene`.
- AC2 — `refused: npm publish` — the plant printed `TOOL-dLinkedLibrary-84 AC2 · held` for the tree holding a top-level `before_script: [npm publish]`. Red when observed at base: both jobs read `None` (DERIVED). OWED: as AC1.
- AC3 — `refused: opaque step !reference workflow:variables` — the plant printed `TOOL-dLinkedLibrary-84 AC3 · held` for the tree whose `workflow:` rule holds `variables: !reference [.vars, variables]`; `<child>` is the innermost key holding the token, the rule `TOOL-dLinkedLibrary-91` S6 settles at this pass. Red when observed at base: both jobs read `None` (DERIVED). OWED: as AC1.
- AC4 — `importable` — the plant printed `TOOL-dLinkedLibrary-84 AC4 · held`: both jobs of the tree holding `image: node:20` and `NODE_ENV: test` read `importable`, and every `FX_CI_JOB_WIDE` tree's rows are its two jobs alone, so no row named `variables`, `workflow`, `image` or `before_script`. Red when staged: a scratch mutant dropping the job-wide keys from `GITLAB_KEYS` read a `variables` row, and one refusing every block line read both jobs `opaque step flow image:`, so each half of the case speaks (DERIVED). At base it held, as a regression check. OWED: as AC1.

Every plant case held, the 76 and 83 cases included, and the plant closed `ci-census · held`.
