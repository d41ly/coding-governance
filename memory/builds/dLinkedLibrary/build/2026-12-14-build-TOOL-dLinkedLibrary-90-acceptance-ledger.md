# TOOL-dLinkedLibrary-90 — acceptance ledger

**Serves:** journal TOOL-dLinkedLibrary-90
**Caused-by:** TOOL-dLinkedLibrary-90

No merge bar, no self-test suite, no plant run and no gate leg ran in this pass. Its probes ran on 2026-12-14 in
the pass tree cut from `15feb28c4`: a scratch script run by `python -I` that loaded
`tools/memory-tree/adopt_program.py` by its path, first at the pass base and then at the pass tip, and read each
BOM-led CRLF tree of the spec's S3 twice: in process through `tools/memory-tree/adopt_program.py#read_ci_jobs`, and
committed with `core.autocrlf` false to a scratch repository under the short temp root and read through
`tools/memory-tree/adopt_program.py#scan_practices` at the commit, so every byte passed through
`tools/memory-tree/adopt_program.py#read_blob`. Each committed blob opened with the bytes `EF BB BF` and held CR LF.
At the base every tree read red both ways, as each criterion's red clause states: the GitLab jobs `importable`, the
Azure job `importable`, and no GitHub row. That is the red of the `New arm:` line's failing case, observed by
probe. At the tip every tree read its `State` both ways, the trees being the cases of
`tools/memory-tree/adopt_program.py#FX_CI_BOM_TREES`. A second probe loaded the base and tip copies of the module
side by side and read every earlier `ci-census` fixture text through `read_ci_jobs` in each, the texts of
`tools/memory-tree/adopt_program.py#FX_CI_TREE`, `FX_CI_DEFAULT`, `FX_CI_INCLUDE`, `FX_CI_AZURE_TEMPLATES`,
`FX_CI_GITLAB_DEFAULTS`, `FX_CI_DEFAULT_LINES`, `FX_CI_JOB_WIDE`, `FX_CI_HEADERS` and `FX_CI_APPLIED_BLOCKS`: every
text read the same rows at both. The `New arm:` line is OWED to the main loop at the close: its red on the staged
break, the split keeping the leading U+FEFF, then its green through `adopt_program.py --fixture --plant ci-census`.
Every line marked OWED belongs to the main loop at the close.

**Evidences:** TOOL-dLinkedLibrary-90
- AC1 — `refused: npm publish` — the case `TOOL-dLinkedLibrary-90 AC1`, a BOM-led CRLF `.gitlab-ci.yml` opening `before_script: [npm publish]` over the plain jobs `test` and `lint`, read both jobs `refused: npm publish` at the tip, in process and through `scan_practices`; both read `importable` at the base. OWED: the `adopt program selftest` leg and the arm's red.
- AC2 — `refused: opaque step extends base.yml` — the case `TOOL-dLinkedLibrary-90 AC2`, a BOM-led CRLF `azure-pipelines.yml` opening `extends:` with `template: base.yml` over the job `test`, read `test` `refused: opaque step extends base.yml` at the tip, both ways; `importable` at the base. OWED: the `adopt program selftest` leg and the arm's red.
- AC3 — `importable` — the case `TOOL-dLinkedLibrary-90 AC3`, a BOM-led CRLF `.github/workflows/release.yml` opening `jobs:`, read a row for `release`, `refused: npm publish`, and for `test`, `importable`, at the tip, both ways; no row printed at the base. OWED: the `adopt program selftest` leg and the arm's red.

**Held and dropped, copied from the spec, nothing written for them:**
- S2 — held by the built reader: `tools/memory-tree/adopt_program.py#read_ci_jobs` is the one reader of all three dialects, splitting the text once before any dialect branch, and that split folds each CRLF and strips each line's tail, so the CR strip already happens once, ahead of every reader.
- The CR-strip criterion rev-3 carried after AC3 — dropped at rev-4, it has no row; the spec numbers no criterion past AC3, so this ledger evidences none.
