# TOOL-dLinkedLibrary-77 — acceptance ledger

**Serves:** log TOOL-dLinkedLibrary-77
**Caused-by:** TOOL-dLinkedLibrary-77

No merge bar, no self-test suite and no gate leg ran in this pass. The pass built rev-3 of the spec over
`tools/memory-tree/adopt_program.py` alone: the plant jobs `comment-script`, `anchor-script` and `anchor-item` in the
`.gitlab-ci.yml` of `tools/memory-tree/adopt_program.py#FX_CI_TREE`, the plant job `tag-run` in its
`.github/workflows/ci.yml`, the keys `TOOL-dLinkedLibrary-77 AC1` and `TOOL-dLinkedLibrary-77 AC2` of
`tools/memory-tree/adopt_program.py#FX_CI_STATES`, and the comments above both and the docstring of
`tools/memory-tree/adopt_program.py#check_ci_census_plant` naming this unit's criteria. The reader
`tools/memory-tree/adopt_program.py#read_ci_jobs` and the check's code are unchanged, and no name was minted. Its
probes ran on 2026-12-08 from base `ec2c4c4a406f1e99d2f3c2e99791d2de437b5da2` under `python`, each an in-process call
of `tools/memory-tree/adopt_program.py#read_ci_jobs` over every CI text of the edited `FX_CI_TREE`, graded against
the `FX_CI_STATES` cases as `check_ci_census_plant` grades them. The staged break was probed in process on a scratch
copy of the module whose nested `read_block` is the spec's bare-header reader: it skips the lines under any line
holding `|` or `>` that is not a bare `[|>]` with at most two indicators. The criterion's own fixture command,
`python tools/memory-tree/adopt_program.py --fixture --plant ci-census`, did not return inside its 300 s bound (PINNED)
beside other passes and was skipped, not re-run. Every line marked OWED is the main loop's at the close, as are the
legs of the spec's Gates section this ledger names nowhere else.

**Evidences:** TOOL-dLinkedLibrary-77
- AC1 — `TOOL-dLinkedLibrary-77 AC1` — in process `read_ci_jobs` over the plant's GitLab text gave `("comment-script", "npm publish")` and `("anchor-script", "npm publish")` and over its GitHub `ci.yml` text `("tag-run", "npm publish")`, so the case holds; under the staged bare-header reader all three read `importable`, which the case's `refused: npm publish` does not hold, while `TOOL-dLinkedLibrary-73 AC1` and `TOOL-dLinkedLibrary-73 AC2` still held (DERIVED). OWED: the plant run through the CLI, and the `adopt program selftest` arm seen RED through the plant and GREEN.
- AC2 — `TOOL-dLinkedLibrary-77 AC2` — in process `read_ci_jobs` over the plant's GitLab text gave `("anchor-item", "cargo publish")`, so the case holds; under the staged bare-header reader it read `importable`, which the case's `refused: cargo publish` does not hold (DERIVED). OWED: the plant run through the CLI, and the arm, its RED observed through the plant.

The `adopt program selftest` row of `tools/run-gates/selftest-budgets.txt` was not edited and no leg time was
measured in this pass: the plant keeps one tree and one census run, and the four jobs add four census records to it
(`tools/memory-tree/adopt_program.py#FX_CI_STATES`, DERIVED); the main loop's first reading of the leg re-declares
the row if it moved.
