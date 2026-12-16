# TOOL-dLinkedLibrary-76 — acceptance ledger

**Serves:** log TOOL-dLinkedLibrary-76
**Caused-by:** TOOL-dLinkedLibrary-76

No merge bar, no self-test suite and no gate leg ran in this pass. The pass built rev-3 of the spec over
`tools/memory-tree/adopt_program.py` and `help/adopt.md`: the per-line test TOOL-dLinkedLibrary-71 landed inside the
nested `read_job_refusal` is lifted into the nested `read_opaque_step` of
`tools/memory-tree/adopt_program.py#read_ci_jobs`, which `read_job_refusal` calls where its scan stood; the GitLab
branch runs it over every line below `default:` and, on a hit, `read_ci_jobs` returns
`tools/memory-tree/adopt_program.py#derive_ci_file_refusal` over its job heads with `opaque step <key>
default:<child>`, after the top-level `include:` test and before any per-job rule. The cases are
`tools/memory-tree/adopt_program.py#FX_CI_GITLAB_DEFAULTS`, graded in process by
`tools/memory-tree/adopt_program.py#check_ci_census_plant`; `FX_CI_TREE` and `FX_CI_STATES` are unchanged. Its probes
ran on 2026-12-08 from base `5be88fb48fadcff8f6814d74a334a55fbb0cf4c6` under `python`, each the criterion's own
fixture command or an in-process call of `read_ci_jobs` at the pass tree and at the base blob, the fixture repository
built under the system temp directory and removed after. Every line marked OWED is the main loop's at the close, as
are the legs of the spec's Gates section this ledger names nowhere else.

**Evidences:** TOOL-dLinkedLibrary-76
- AC1 — `TOOL-dLinkedLibrary-76 AC1` — `python tools/memory-tree/adopt_program.py --fixture --plant ci-census` printed `TOOL-dLinkedLibrary-76 AC1 · held` and ended `ci-census · held`, exit 0; in process `read_ci_jobs` over the case's text gave `("test", "opaque step !reference default:before_script")`, and the base blob's reader gave `("test", "opaque step !reference [.publish, script]")`, 71's per-job reason, which the case does not hold (DERIVED). OWED: the `adopt program selftest` arm seen RED through the plant and GREEN.
- AC2 — `TOOL-dLinkedLibrary-76 AC2` — the same plant printed `TOOL-dLinkedLibrary-76 AC2 · held`; in process the case's text gave `("test", "opaque step << default:<<")`, and the base blob's reader gave `("test", None)` (DERIVED). OWED: the arm, its RED observed through the plant.
- AC3 — `TOOL-dLinkedLibrary-76 AC3` — the same plant printed `TOOL-dLinkedLibrary-76 AC3 · held`; in process the case's text gave `("test", None)` alone, and with `default` removed in process from `GITLAB_KEYS` it gave `("default", None)` and `("test", None)`, which the case does not hold (DERIVED). OWED: the arm, its staged RED observed through the plant.
- AC4 — `refuses every job` — `grep -n 'under .default:. refuses every job' help/adopt.md tools/memory-tree/adopt_program.py` printed the `ci-job` row of `help/adopt.md` and two docstring lines of `tools/memory-tree/adopt_program.py`, the module docstring's census paragraph and the docstring of `read_ci_jobs`; `git grep` of the same pattern at the base printed nothing, exit 1 (DERIVED). OWED: the `docs` leg over the page.

Regression, in process: `read_ci_jobs` over every text of `FX_CI_TREE`, `FX_CI_DEFAULT`, `FX_CI_INCLUDE` and
`FX_CI_AZURE_TEMPLATES` gave the same rows at the pass tree as at the base blob (DERIVED), and the same plant run
printed `held` for every case of TOOL-dLinkedLibrary-51, TOOL-dLinkedLibrary-63, TOOL-dLinkedLibrary-71,
TOOL-dLinkedLibrary-72 and TOOL-dLinkedLibrary-73.

The `adopt program selftest` row of `tools/run-gates/selftest-budgets.txt` regained its empty third (argv) field,
which TOOL-dLinkedLibrary-71's `a1722d0d2` dropped; no other byte of the row moved, and its budget figure stands.
