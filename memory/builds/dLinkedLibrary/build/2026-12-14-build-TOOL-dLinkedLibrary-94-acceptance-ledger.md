# TOOL-dLinkedLibrary-94 — acceptance ledger

**Serves:** journal TOOL-dLinkedLibrary-94
**Caused-by:** TOOL-dLinkedLibrary-94

No merge bar, no self-test suite, no plant run and no gate leg but the naming lexicon ran in this pass. Its probes
ran on 2026-12-14 in the pass tree cut from `9e18a4576`: a scratch script run by `python -I` that loaded
`tools/memory-tree/adopt_program.py` by its path, first at the pass base and then at the pass tip, and passed each
next-line tree of the spec's S4, with `tools/memory-tree/adopt_program.py#FX_CI_AZURE_PLAIN_JOBS` after it, to
`tools/memory-tree/adopt_program.py#read_ci_jobs` as `azure-pipelines.yml`. At the base the S4 trees read the
reasons the spec's Evidence table gives, `unreadable variables item [ { group`, `unreadable variables item { config`
and `unreadable variables item {}`: the red of the `New arm:` line's failing case, observed by probe. At the tip they
read `flow`, `flow` and no reason, the trees being the cases `TOOL-dLinkedLibrary-94 AC1`, `AC2` and `AC4` of
`tools/memory-tree/adopt_program.py#FX_CI_APPLIED_BLOCKS`, and every case of that table and of
`tools/memory-tree/adopt_program.py#FX_CI_BOM_TREES` read its `State` in process. The same probe read the edges the
spec's production-readiness checklist names: a next-line `[]` and a `{}` with a trailing comment read no reason, a next-line `[ ]` with a space
reads `flow` (the spec's open question F2), a `- {}` item reads `flow`, a next-line `${{` reads `expression`, and a stage's and a
job's own next-line flow value read `flow` and `{}` none. A second probe loaded the base and tip copies side by side
and read every string of every `FX_CI_*` table of the base through `read_ci_jobs` under each dialect's path: every
text read the same rows at both. The code the spec pinned at blob `2ceea1c215f4` was re-read at the base: the
key-line strip and empty set, the expression test and the flow test of the nested `read_ci_credential` stood lower
after unit 90, unchanged in form. The `New arm:` line is OWED to the main loop at the close: its red on the
staged break, the flow test requiring a dash and no item test passing over `{}`, then its green through
`adopt_program.py --fixture --plant ci-census`. Every line marked OWED belongs to the main loop at the close.

**Evidences:** TOOL-dLinkedLibrary-94
- AC1 — `refused: unreadable variables item flow` — the case `TOOL-dLinkedLibrary-94 AC1`, a bare `variables:` over `  [ { group: release-vars } ]`, read both jobs `unreadable variables item flow` at the tip in process; `unreadable variables item [ { group` at the base. OWED: the `ci-census` plant through `adopt census` and the arm's red.
- AC2 — `refused: unreadable variables item flow` — the case `TOOL-dLinkedLibrary-94 AC2`, `variables: # vars` over a blank line, `  # release settings` and `  { CONFIG: Release }`, read both jobs `unreadable variables item flow` at the tip in process; `unreadable variables item { config` at the base. OWED: the `ci-census` plant through `adopt census` and the arm's red.
- AC4 — `importable` — the case `TOOL-dLinkedLibrary-94 AC4`, a bare `variables:` over `  {}`, read both jobs with no reason at the tip in process; `unreadable variables item {}` at the base. OWED: the `ci-census` plant through `adopt census` and the arm's red.

**Held and dropped, copied from the spec, nothing written for them:**
- S1 — held by the built reader: a `variables:` key with nothing after its colon is a bare key whose block is every deeper line after it, and the nested `read_ci_credential` drops its blank and comment-only lines, so its first item is the next content line.
- S3 — held by the built reader: the item read's expression test makes the dash optional, so a next-line `${{ parameters.vars }}` reads `expression`; its criterion has no row.
- The criteria rev-3 dropped with S1 and S3 have no row in the spec, and this ledger evidences none.
