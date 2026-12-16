# TOOL-dLinkedLibrary-87 — acceptance ledger

**Serves:** journal TOOL-dLinkedLibrary-87
**Caused-by:** TOOL-dLinkedLibrary-87

No merge bar, no self-test suite and no gate leg ran in this pass. Its probes ran on 2026-12-14 in the
pass tree cut from `684b91c40`: `python tools/memory-tree/adopt_program.py --fixture --plant ci-census`
over its scratch adopters under `%TEMP%`, and a scratch script run by `python -I` that loaded
`tools/memory-tree/adopt_program.py` and two scratch copies of it and read every case of
`tools/memory-tree/adopt_program.py#FX_CI_APPLIED_BLOCKS` through
`tools/memory-tree/adopt_program.py#read_ci_jobs`. The pass changed no code branch, so the reader at
`684b91c40` is the reader at this pass's tip. The `New arm:` line of the spec's Gates section is OWED to the
main loop at the close: its red on the two staged breaks named there, then its green. Every line marked OWED
belongs to the main loop at the close.

**Evidences:** TOOL-dLinkedLibrary-87
- AC1 — `foo` — the plant printed `TOOL-dLinkedLibrary-87 AC1 · held` and `ci-census · held`: the case's `azure-pipelines.yml`, a pipeline-level `- name: CONFIG` control then `- foo: bar` over `tools/memory-tree/adopt_program.py#FX_CI_AZURE_PLAIN_JOBS`, read `publish` and `test` each `refused: unreadable variables item foo` through `adopt census`. OWED: the `adopt program selftest` leg and the arm's red.
- AC2 — `expression` — the plant printed `TOOL-dLinkedLibrary-87 AC2 · held`: the case's `parameters:` list holding `- name: vars` and the line `variables: ${{ parameters.vars }}` read `publish` and `test` each `refused: unreadable variables item expression` through `adopt census`. OWED: the `adopt program selftest` leg and the arm's red.
- AC4 — `importable` — over the scratch copy whose first-key branch gives a reason for `expression` only, `TOOL-dLinkedLibrary-87 AC1` read `publish` and `test` `importable`; over the copy lacking the scalar branch, `TOOL-dLinkedLibrary-87 AC2` read both `importable`. Over each copy every other case of `FX_CI_APPLIED_BLOCKS`, those of `TOOL-dLinkedLibrary-79`, `TOOL-dLinkedLibrary-81` and `TOOL-dLinkedLibrary-82`, read as it reads at the head, and the case the other copy breaks kept its refusal. Each break reds only its own tree. OWED: the arm's red observed by the main loop on those two staged breaks.
- AC5 — `TOOL-dLinkedLibrary-81` — 81 S2's unknown-key branch is observed by AC1 here and its scalar branch by AC2 here.
- S3 — `held` — held by the built case `TOOL-dLinkedLibrary-82 AC1` (spec section Open questions, F2); it carries no criterion and this pass wrote nothing for it.
