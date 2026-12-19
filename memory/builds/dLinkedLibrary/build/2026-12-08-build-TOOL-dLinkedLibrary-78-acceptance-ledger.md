# TOOL-dLinkedLibrary-78 — acceptance ledger

**Serves:** log TOOL-dLinkedLibrary-78
**Caused-by:** TOOL-dLinkedLibrary-78

No merge bar, no self-test suite and no gate leg ran in this pass. The pass built rev-3 of the spec over
`tools/memory-tree/adopt_program.py` alone: the nested `derive_block_lines` of
`tools/memory-tree/adopt_program.py#read_ci_jobs` (S1 to S3), which `read_job_refusal` and the `default:` reader's
`joined` now read in place of the nested `read_block`, itself unchanged; the plant jobs `fold-script`, `fold-tagged`,
`fold-blank` and `split-item` in the `.gitlab-ci.yml` of `tools/memory-tree/adopt_program.py#FX_CI_TREE` and
`continued-run` in its `.github/workflows/ci.yml`; the keys `TOOL-dLinkedLibrary-78 AC1` to `AC4` of
`tools/memory-tree/adopt_program.py#FX_CI_STATES`; and the comments above both and the docstring of
`tools/memory-tree/adopt_program.py#check_ci_census_plant` naming this unit's criteria, the check's code unchanged.
Its probes ran on 2026-12-08 from base `c2d8a0184e9d8f0494701ab4a7761cf73d9ea10b` under `python`: the criterion's own
fixture command, `python tools/memory-tree/adopt_program.py --fixture --plant ci-census`, printed `held` for every
case, unit 77's included; in-process calls of `read_ci_jobs` over every CI text of the edited `FX_CI_TREE` graded
against `FX_CI_STATES`; and the same calls through the module as base held it, a scratch copy. The staged break of
AC3 was probed in process on a scratch copy of the module whose fold drops a block's empty lines before it folds.
Every line marked OWED is the main loop's at the close, as are the legs of the spec's Gates section.

**Evidences:** TOOL-dLinkedLibrary-78
- AC1 — `TOOL-dLinkedLibrary-78 AC1` — the plant printed the case `held`: `fold-script` and `fold-tagged` read `refused: npm publish`; under the base reader both read `importable` (DERIVED). OWED: the `adopt program selftest` arm seen RED through the plant and GREEN.
- AC2 — `TOOL-dLinkedLibrary-78 AC2` — the plant printed the case `held`: `continued-run` reads `refused: npm publish`; under the base reader it read `importable` (DERIVED). OWED: the arm, its RED observed through the plant.
- AC3 — `TOOL-dLinkedLibrary-78 AC3` — the plant printed the case `held`: `fold-blank` reads `importable`; under the staged fold across an empty line it read `refused: npm publish` (DERIVED). OWED: the arm, its RED observed through the plant.
- AC4 — `TOOL-dLinkedLibrary-78 AC4` — the plant printed the case `held`: `split-item` reads `refused: unreadable multi-line scalar script`; under the base reader it read `importable` (DERIVED). OWED: the arm, its RED observed through the plant.

The `adopt program selftest` row of `tools/run-gates/selftest-budgets.txt` was not edited and no leg time was
measured in this pass: the plant keeps one tree and one census run, and the five jobs add five census records to it
(`tools/memory-tree/adopt_program.py#FX_CI_STATES`, DERIVED); the main loop's first reading of the leg re-declares
the row if it moved.
