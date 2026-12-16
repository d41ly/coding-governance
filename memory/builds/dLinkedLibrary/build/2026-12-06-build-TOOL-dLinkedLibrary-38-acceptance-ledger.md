# TOOL-dLinkedLibrary-38 — acceptance ledger

**Serves:** journal TOOL-dLinkedLibrary-38
**Caused-by:** TOOL-dLinkedLibrary-38

No merge bar, no self-test suite and no gate leg ran in this pass. Its probes ran on 2026-12-06 from base
`80a4eb95fc7221c055c98e11e61d58d7baac7ee9`, each the module's own fixture command in `tools/memory-tree/`,
the case building its tree under the system temp directory and removing it after. Every plant of
`tools/memory-tree/reuse_entries.py#PLANTS`, and the run with no plant, printed PASS (DERIVED by
`python reuse_entries.py --fixture` and `--fixture --plant <case>` over each). The live `check` over this
tree printed `reuse-entry: 0 finding(s)`, exit 0 (DERIVED by `python reuse_entries.py check`). Every line
marked OWED is the main loop's at the close, as are the `build-index selftest`, `memory hygiene` and
`spec tokens` legs of the spec's Gates section.

**Evidences:** TOOL-dLinkedLibrary-38
- AC1 — `feature-parts` — `python reuse_entries.py --fixture --plant feature-parts` ran `check` over `alpha.md`, `alpha.reuse.toml`, `alpha.1.reuse.toml` and `alpha.2.reuse.toml`, each `reuse.tag` `feature.alpha`, and printed `reuse-entry: 0 finding(s)` and `fixture feature-parts · PASS` (DERIVED by the criterion's own command). OWED: the arm seen RED at the close, staged by keying the feature on the whole stem in `tools/memory-tree/reuse_entries.py#check_reuse_entries`.
- AC2 — `part-ordinal` — the plant printed one finding each for `alpha.01.reuse.toml` and `alpha.x.reuse.toml` (`ordinal '01' after alpha is no positive integer with no leading zero`, and `'x'` the same), `check` reading 1, and `fixture part-ordinal · PASS`; `--plant part-tag` printed the one finding `alpha.1.reuse.toml · reuse.tag 'feature.alpha.1' is not feature.alpha` and `fixture part-tag · PASS` (DERIVED by the criterion's own commands). The ordinal is `tools/memory-tree/reuse_entries.py#ORDINAL_RE`, which `tools/memory-tree/reuse_entries.py#derive_part_name` also reads; a probe of it still refused `alpha.01`, `alpha-0` and `alpha.x` (DERIVED from the builder's probe). OWED: the arm seen RED at the close, staged by admitting any rest after the first dot.
- AC3 — `seam-call` — the plant wrote the part its first call's record fences to `alpha.1.reuse.toml` beside `alpha.md` and ran `check` over it: `reuse-entry: 0 finding(s)`, then `fixture seam-call · PASS` (DERIVED by the criterion's own command). OWED: the arm seen RED at the close, against the check at `2412059c1`.
