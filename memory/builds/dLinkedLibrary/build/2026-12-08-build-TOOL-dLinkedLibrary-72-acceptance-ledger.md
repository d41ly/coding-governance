# TOOL-dLinkedLibrary-72 — acceptance ledger

**Serves:** log TOOL-dLinkedLibrary-72
**Caused-by:** TOOL-dLinkedLibrary-72

No merge bar, no self-test suite and no gate leg ran in this pass but the naming lexicon's `--suggest`. The
pass built rev-3 of the spec over `tools/memory-tree/adopt_program.py`, `help/adopt.md` and the `adopt program
selftest` row of `tools/run-gates/selftest-budgets.txt`, minting the nested `read_parent_key` of
`tools/memory-tree/adopt_program.py#read_ci_jobs` and the in-process texts
`tools/memory-tree/adopt_program.py#FX_CI_AZURE_TEMPLATES`, and calling
`tools/memory-tree/adopt_program.py#derive_ci_file_refusal` as TOOL-dLinkedLibrary-71 landed it. Its probes ran on
2026-12-08 on node a from base `acc9a2ad811c61aa5fbce1100072dbef1be2d30d` under `python`, each the criterion's own
fixture command or an in-process call of `tools/memory-tree/adopt_program.py#read_ci_jobs`, the fixture repository
built under the system temp directory and removed after. The base's reader was read in process before the change
for each red half. Every line marked OWED is the main loop's at the close, as are the legs of the spec's Gates
section this ledger names nowhere else.

**Evidences:** TOOL-dLinkedLibrary-72
- AC1 — `TOOL-dLinkedLibrary-72 AC1` — `python tools/memory-tree/adopt_program.py --fixture --plant ci-census` printed `TOOL-dLinkedLibrary-72 AC1 · held` and `TOOL-dLinkedLibrary-72 stages · held` and ended `ci-census · held`, exit 0; in process `read_ci_jobs` over the plant's Azure text gave `("template publish-job.yml", "opaque step template publish-job.yml")` and over the stage text gave `("template release-stage.yml", "opaque step template release-stage.yml")`, and the base's reader gave neither template a row (DERIVED). OWED: the `adopt program selftest` arm seen RED and GREEN.
- AC2 — `TOOL-dLinkedLibrary-72 extends` — the same plant printed `TOOL-dLinkedLibrary-72 extends · held`; in process `read_ci_jobs` over the `extends:` text gave `[("unit", "opaque step extends base.yml")]`, and the base's reader gave `[("unit", None)]` (DERIVED). OWED: the arm.
- AC3 — `one record per job` — the same plant printed `one record per job · held`, `TOOL-dLinkedLibrary-63 AC2 · held`, `TOOL-dLinkedLibrary-63 AC4 · held` and `TOOL-dLinkedLibrary-63 AC5 · held`, and the stage text gave `unit` None and `lint` `opaque step template lint-steps.yml`. The staged break was probed in process on a scratch copy of the module whose `read_parent_key` answers `jobs` for every item: the stage case's rows gained `("template lint-steps.yml", "opaque step template lint-steps.yml")` and no longer equal the case's rows (DERIVED). OWED: the arm, its RED observed through the plant.
- AC4 — `stage template` — `grep -c "stage template"`, `grep -c "job template"` and `grep -c "extends:. template"` over `help/adopt.md` each printed 1, and over the base blob each printed 0; `python -c "import adopt_program as a; print('stage template' in a.__doc__)"` in `tools/memory-tree/` printed `True` (DERIVED). OWED: the `docs` leg.

The `adopt program selftest` row was re-priced from the plant alone, 114.6 s before the change and 140.3 s after, both by the direct `--fixture` CLI beside other units' passes (PINNED): 25.7 s x1.5 added, 856 to 895, still an ESTIMATE until the main loop's first reading of the leg.
