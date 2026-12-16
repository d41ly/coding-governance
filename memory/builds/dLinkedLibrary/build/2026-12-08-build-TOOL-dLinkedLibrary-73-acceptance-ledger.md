# TOOL-dLinkedLibrary-73 — acceptance ledger

**Serves:** log TOOL-dLinkedLibrary-73
**Caused-by:** TOOL-dLinkedLibrary-73

No merge bar, no self-test suite and no gate leg ran in this pass. The pass built rev-3 of the spec over
`tools/memory-tree/adopt_program.py` alone: the plant jobs `blank-script` and `item-script` in the `.gitlab-ci.yml`
of `tools/memory-tree/adopt_program.py#FX_CI_TREE`, the plant job `blank-run` in its `.github/workflows/ci.yml`, the
keys `TOOL-dLinkedLibrary-73 AC1` and `TOOL-dLinkedLibrary-73 AC2` of
`tools/memory-tree/adopt_program.py#FX_CI_STATES`, and the comments above both and the docstring of
`tools/memory-tree/adopt_program.py#check_ci_census_plant` naming this unit's criteria. The reader
`tools/memory-tree/adopt_program.py#read_ci_jobs` and the check's code are unchanged, and no name was minted. Its
probes ran on 2026-12-08 from base `5a197fc70ecb2a0abb0f25d5ba7811fa4ee27c47` under `python`, each the criterion's own
fixture command or an in-process call of `tools/memory-tree/adopt_program.py#read_ci_jobs`, the fixture repository
built under the system temp directory and removed after. The staged break was probed in process on a copy of
`read_ci_jobs` whose nested `read_block` lost its `ln.strip() and` clause, so a blank line ends a block. Every line
marked OWED is the main loop's at the close, as are the legs of the spec's Gates section this ledger names nowhere
else.

**Evidences:** TOOL-dLinkedLibrary-73
- AC1 — `TOOL-dLinkedLibrary-73 AC1` — `python tools/memory-tree/adopt_program.py --fixture --plant ci-census` printed `TOOL-dLinkedLibrary-73 AC1 · held` and `one record per job · held` and ended `ci-census · held`, exit 0; in process `read_ci_jobs` over the plant's GitLab text gave `("blank-script", "npm publish")` and over its GitHub text `("blank-run", "npm publish")`, and under the staged break gave `("blank-script", None)` and `("blank-run", None)`, which the case's `refused: npm publish` does not hold (DERIVED). OWED: the `adopt program selftest` arm seen RED through the plant and GREEN.
- AC2 — `TOOL-dLinkedLibrary-73 AC2` — the same plant printed `TOOL-dLinkedLibrary-73 AC2 · held`; in process `read_ci_jobs` over the plant's GitLab text gave `("item-script", "cargo publish")`, and under the staged break `("item-script", None)`, which the case's `refused: cargo publish` does not hold (DERIVED). OWED: the arm, its RED observed through the plant.

The `adopt program selftest` row of `tools/run-gates/selftest-budgets.txt` was not edited: the plant alone took 213.5 s wall by the direct `--fixture` CLI after the change, beside other units' passes, and no before-reading was taken on this node, so the difference from TOOL-dLinkedLibrary-72's 140.3 s after-reading is load, not a measured cost of the three jobs (PINNED); the main loop's first reading of the leg re-declares the row.
