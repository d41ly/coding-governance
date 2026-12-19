# TOOL-dLinkedLibrary-82 — acceptance ledger

**Serves:** journal TOOL-dLinkedLibrary-82
**Caused-by:** TOOL-dLinkedLibrary-82

No merge bar, no self-test suite and no gate leg ran in this pass. Its probes ran on 2026-12-14 in the
pass tree cut from `e94e7af5a`, each a `python -c` or scratch-script probe of
`tools/memory-tree/adopt_program.py#read_ci_jobs` over the text of each case this pass added to
`tools/memory-tree/adopt_program.py#FX_CI_APPLIED_BLOCKS`, the same probe run at `e94e7af5a` before the first
edit and again after it. The `New arm:` line of the spec's Gates section is OWED to the main loop at the close:
its red on the staged break named there, then its green. Every line marked OWED belongs to the main loop at the
close.

**Evidences:** TOOL-dLinkedLibrary-82
- AC1 — `release-vars.yml` — the case `TOOL-dLinkedLibrary-82 AC1` read both `publish` and `test` as `refused: unreadable credentials template release-vars.yml` in process, beside a pipeline-level `- template: release-vars.yml` item; the base reader read both `refused: unreadable variables item template`, the interim reason of `TOOL-dLinkedLibrary-81` (red first). OWED: the `adopt program selftest` leg running the `ci-census` plant, and the arm's red.
- AC2 — `stage-vars.yml` — the case `TOOL-dLinkedLibrary-82 AC2` read stage `a`'s `publish_a` and `test_a` as `refused: unreadable credentials template stage-vars.yml` and stage `b`'s `publish_b` and `test_b` as `importable` in process; the base reader read `publish_a` and `test_a` as `refused: unreadable variables item template` (red first). A scratch probe of a job-level `- template: job-vars.yml` read that job `opaque step template job-vars.yml` and its sibling `importable` at the base reader and at this pass's alike, an empty `- template:` read `unreadable credentials template`, and a GitLab `- template:` item under `variables:` stayed `importable`. Every other case of `FX_CI_APPLIED_BLOCKS`, `FX_CI_AZURE_TEMPLATES`, `FX_CI_GITLAB_DEFAULTS`, `FX_CI_DEFAULT` and `FX_CI_INCLUDE` read as its constant names in process. OWED: the `adopt program selftest` leg and the arm's red.
