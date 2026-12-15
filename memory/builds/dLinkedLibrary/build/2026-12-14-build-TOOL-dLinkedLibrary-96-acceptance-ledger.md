# TOOL-dLinkedLibrary-96 — acceptance ledger

**Serves:** journal TOOL-dLinkedLibrary-96
**Caused-by:** TOOL-dLinkedLibrary-96

No merge bar, no self-test suite and no gate leg ran in this pass. Its probes ran on 2026-12-14 in the pass tree
cut from `80d3d7b09`. The in-process probe, a scratch script run by `python -I`, loaded
`tools/memory-tree/adopt_program.py` by its path two ways, as it stands and as a scratch copy whose
`tools/memory-tree/adopt_program.py#GITLAB_JOB_WIDE_KEYS` lacks `spec`, and read the separator-less tree and every
case of `tools/memory-tree/adopt_program.py#FX_CI_HEADERS` through
`tools/memory-tree/adopt_program.py#read_ci_jobs`. At the pass base the separator-less tree read rows `release`
and `test` alone under the reader as it stands, and rows `spec`, `release` and `test` under the copy, so the
copy is the `New arm:` line's staged failing case, red by probe at the base before the case was built. At the
tip the same probe read the case `TOOL-dLinkedLibrary-96 AC15` rows `release` and `test` alone, and under the
copy rows `spec`, `release` and `test`, which the plant's exact row comparison reds; every case of
`TOOL-dLinkedLibrary-89` read its own rows under both. A second probe ran the plant's own steps for the new case
alone, its whole-file scratch tree under the system temp directory through `core.py adopt census`, and read
`.gitlab-ci.yml#release` and `.gitlab-ci.yml#test` each `importable` and no other row: held. The whole plant,
`adopt_program.py --fixture --plant ci-census`, overran the pass's 600 s bound (PINNED, the pass's tool bound)
with its output buffered, so it was skipped; its run and the arm's red through it are OWED to the main loop at
the close. Every line marked OWED belongs to the main loop at the close.

**Evidences:** TOOL-dLinkedLibrary-96
- AC15 — `GITLAB_JOB_WIDE_KEYS` — the case `TOOL-dLinkedLibrary-96 AC15` read rows `release` and `test` alone, each `importable`, through `read_ci_jobs` and through `adopt census` at the tip, no row named `spec` or `inputs`; the scratch copy lacking `spec` read a row `spec`, and every `FX_CI_HEADERS` case of `TOOL-dLinkedLibrary-89` still read its own rows. OWED: the `adopt program selftest` leg, the plant's `TOOL-dLinkedLibrary-96 AC15 · held` line, and the arm's red through the plant.
