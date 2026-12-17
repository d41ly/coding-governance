# TOOL-dLinkedLibrary-88 — acceptance ledger

**Serves:** journal TOOL-dLinkedLibrary-88
**Caused-by:** TOOL-dLinkedLibrary-88

No merge bar, no self-test suite, no plant run and no gate leg ran in this pass. Its probes ran on 2026-12-14 in
the pass tree cut from `e2805d2e4`: a scratch script run by `python -I` that loaded
`tools/memory-tree/adopt_program.py`, first at the pass base and then at the pass tip, and read the spec's flow
trees and every case of `tools/memory-tree/adopt_program.py#FX_CI_APPLIED_BLOCKS` through
`tools/memory-tree/adopt_program.py#read_ci_jobs`, each job's reason compared with the case's `State`. At the base
every flow tree read as the spec's evidence table states: `expression` for both flow values and for `{}` and `[]`,
and a fragment such as `{ group` for a flow item. That is the red of the `New arm:` line's failing case, observed in
process. At the tip every case read its `State`, the cases of `TOOL-dLinkedLibrary-79`, `TOOL-dLinkedLibrary-81`,
`TOOL-dLinkedLibrary-82` and `TOOL-dLinkedLibrary-87` unchanged. The `New arm:` line is OWED to the main loop at the
close: its red on the staged break, then its green through `adopt_program.py --fixture --plant ci-census`. Every
line marked OWED belongs to the main loop at the close.

**Evidences:** TOOL-dLinkedLibrary-88
- AC1 — `flow` — the case `TOOL-dLinkedLibrary-88 AC1`, `variables: [ { group: release-vars } ]` over `tools/memory-tree/adopt_program.py#FX_CI_AZURE_PLAIN_JOBS`, read `publish` and `test` each `unreadable variables item flow` at the tip, `expression` at the base. OWED: the `adopt program selftest` leg and the arm's red.
- AC2 — `flow` — the case `TOOL-dLinkedLibrary-88 AC2`, `variables: { CONFIG: Release }` over the same jobs, read both jobs `unreadable variables item flow` at the tip, `expression` at the base. OWED: the `adopt program selftest` leg and the arm's red.
- AC3 — `importable` — the case `TOOL-dLinkedLibrary-88 AC3`, stage `a`'s `- { group: stage-vars }`, read `publish_a` and `test_a` `unreadable variables item flow` and `publish_b` and `test_b` with no reason at the tip; at the base stage `a` read `unreadable variables item { group`. A `- [ a, b ]` item and a `- { template: vars.yml }` item read `flow` too. OWED: the `adopt program selftest` leg and the arm's red.
- AC4 — `expression` — a scratch copy of `tools/memory-tree/adopt_program.py` whose value test reads `expression` for every non-empty value, S1's flow test removed, read the case `TOOL-dLinkedLibrary-88 AC1` by `python -I` as `publish` and `test` each `unreadable variables item expression`.
- AC5 — `importable` — the case `TOOL-dLinkedLibrary-88 AC5`, `variables: {}` over the plain jobs, read both jobs with no reason at the tip, and `variables: []` likewise; both read `expression` at the base. OWED: the `adopt program selftest` leg and the arm's red.
