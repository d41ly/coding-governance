# TOOL-dLinkedLibrary-81 — acceptance ledger

**Serves:** journal TOOL-dLinkedLibrary-81
**Caused-by:** TOOL-dLinkedLibrary-81

No merge bar, no self-test suite and no gate leg ran in this pass. Its probes ran on 2026-12-14 in the
pass tree cut from `8b3b39a6c`, each a `python -c` or scratch-script probe of
`tools/memory-tree/adopt_program.py#read_ci_jobs` over the text of each case this pass added to
`tools/memory-tree/adopt_program.py#FX_CI_APPLIED_BLOCKS`, the base reader read from `git show` at
`8b3b39a6c` beside this pass's. The `New arm:` line of the spec's Gates section is OWED to the main loop at
the close: its red on the staged break named there, then its green. Every line marked OWED belongs to the
main loop at the close.

**Evidences:** TOOL-dLinkedLibrary-81
- AC1 — `ci-census` — the cases `TOOL-dLinkedLibrary-81 AC1 list` and `TOOL-dLinkedLibrary-81 AC1 mapping` read both `publish` and `test` as `refused: unreadable variables item expression` in process, beside a pipeline-level `${{ if }}` item over a nested `- group: release-vars` and a pipeline-level `${{ if }}` key over a nested `NUGET_API_KEY: $(nugetKey)`; the base reader read all four jobs `importable` (red first). OWED: the `adopt program selftest` leg running the `ci-census` plant, and the arm's red.
- AC2 — `${{ each }}` — the case `TOOL-dLinkedLibrary-81 AC2` read stage `a`'s `publish_a` and `test_a` as `refused: unreadable variables item expression` and stage `b`'s `publish_b` and `test_b` as `importable` in process; the base reader read all four `importable` (red first). OWED: the `adopt program selftest` leg and the arm's red.
- AC3 — `BUILD_CONFIGURATION` — the case `TOOL-dLinkedLibrary-81 AC3` read `publish` and `test` `importable` in process, at the base reader and at this pass's alike, the guard the spec keeps green at the head. A scratch probe of `read_ci_jobs` over a pipeline-level `- foo: bar` item read both jobs `refused: unreadable variables item foo`, over `- template: vars.yml` `refused: unreadable variables item template`, over `variables: ${{ parameters.vars }}` and over a job-level `${{ if }}` item `refused: unreadable variables item expression` for the jobs each block applies to, the base reader `importable` for every one. Every other case of `FX_CI_APPLIED_BLOCKS`, `FX_CI_DEFAULT_LINES`, `FX_CI_JOB_WIDE`, `FX_CI_HEADERS`, `FX_CI_AZURE_TEMPLATES`, `FX_CI_GITLAB_DEFAULTS`, `FX_CI_DEFAULT` and `FX_CI_INCLUDE` read as its constant names in process, so the `- name:`, `- group:` and GitLab reads keep their reasons. OWED: the `adopt program selftest` leg and the arm's red.
