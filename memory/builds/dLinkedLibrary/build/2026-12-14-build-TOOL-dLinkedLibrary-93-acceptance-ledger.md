# TOOL-dLinkedLibrary-93 — acceptance ledger

**Serves:** journal TOOL-dLinkedLibrary-93
**Caused-by:** TOOL-dLinkedLibrary-93

No merge bar, no self-test suite, no plant run and no gate leg ran in this pass. Its probes ran on 2026-12-14 in
the pass tree cut from `47b60d6cb`: a scratch script run by `python -I` that loaded
`tools/memory-tree/adopt_program.py` by its path, first at the pass base and then at the pass tip, and read each
break tree of the spec's S3 through `tools/memory-tree/adopt_program.py#read_ci_jobs` in process. At the base every
tree read red, as each criterion's red clause states: both GitLab jobs of each GitLab tree `importable`, and
the GitHub and Azure `test` jobs `importable`. That is the red of the `New arm:` line's failing case, observed by
probe. At the tip every tree read its `State`, the trees being the cases of
`tools/memory-tree/adopt_program.py#FX_CI_BREAK_TREES`. A second probe committed each tree with `core.autocrlf`
false to a scratch repository under the short temp root and read it through
`tools/memory-tree/adopt_program.py#scan_practices` at the commit, so every byte passed through
`tools/memory-tree/adopt_program.py#read_blob`: each read its `State` at the tip. A third probe loaded the base and
tip copies of the module side by side and read every earlier `ci-census` fixture text through `read_ci_jobs` in
each, the texts of `tools/memory-tree/adopt_program.py#FX_CI_TREE`, `FX_CI_DEFAULT`, `FX_CI_INCLUDE`,
`FX_CI_AZURE_TEMPLATES`, `FX_CI_GITLAB_DEFAULTS`, `FX_CI_DEFAULT_LINES`, `FX_CI_JOB_WIDE`, `FX_CI_HEADERS`,
`FX_CI_APPLIED_BLOCKS` and `FX_CI_BOM_TREES`: every text read the same rows at both. The `New arm:` line is OWED to
the main loop at the close: its red on the staged break, the reader with no scan, then its green through
`adopt_program.py --fixture --plant ci-census`. Every line marked OWED belongs to the main loop at the close.

**Evidences:** TOOL-dLinkedLibrary-93
- AC1 — `refused: unreadable line break` — the cases `TOOL-dLinkedLibrary-93 AC1 U+0085`, `U+2028` and `U+2029`, each a `.gitlab-ci.yml` whose job `test`'s line `  script: [npm test]` is followed by the planted character and `include: remote.yml`, then a job `lint`, read both jobs `refused: unreadable line break` with `U+0085`, `U+2028` and `U+2029` in turn at the tip, in process and through `scan_practices`; both read `importable` at the base. OWED: the `adopt program selftest` leg and the arm's red.
- AC2 — `refused: unreadable line break U+0085` — the cases `TOOL-dLinkedLibrary-93 AC2 GitHub`, a `.github/workflows/ci.yml` whose job `test`'s step `- run: npm test` is followed by U+0085 and `permissions: write-all`, and `TOOL-dLinkedLibrary-93 AC2 Azure`, an `azure-pipelines.yml` whose `trigger: none` is followed by U+0085 and `extends:`, each read `test` `refused: unreadable line break U+0085` at the tip, both ways; `importable` at the base. OWED: the `adopt program selftest` leg and the arm's red.
- AC5 — `unreadable line break` — `grep -n 'unreadable line break'` over `help/adopt.md` at the tip prints S5's sentence, and over the page at the pass base, read with `git show`, prints nothing.

**Held, copied from the spec, nothing written for it:**
- S4 — held by the built plants: `tools/memory-tree/adopt_program.py#FX_CI_BOM_TREES` holds 90 S3's three BOM-led CRLF trees, graded by 90 AC1 to AC3 in `tools/memory-tree/adopt_program.py#check_ci_census_plant`, so a CR LF misread as a break already reds them. S1's scan reads no CR. AC3 has no row.
