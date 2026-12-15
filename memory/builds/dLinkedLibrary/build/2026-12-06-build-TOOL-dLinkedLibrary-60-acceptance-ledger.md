# TOOL-dLinkedLibrary-60 — acceptance ledger

**Serves:** journal TOOL-dLinkedLibrary-60
**Caused-by:** TOOL-dLinkedLibrary-60

No merge bar, no self-test suite and no gate leg ran in this pass. Its probes ran on 2026-12-06 from base
`926092dac697d9b0666a73fde4c95f4264433bf4`, each the module's own fixture command in `tools/memory-tree/`,
the case building its tree under the system temp directory and removing it after. Every plant of
`tools/memory-tree/reuse_entries.py#PLANTS`, and the run with no plant, printed PASS (DERIVED by
`python reuse_entries.py --fixture` and `--fixture --plant <case>` over each). Every line marked OWED is the
main loop's at the close, as are the `memory hygiene` and `spec tokens` legs of the spec's Gates section.

**Evidences:** TOOL-dLinkedLibrary-60
- AC1 — `alpha.1.reuse.toml` — `python reuse_entries.py --fixture --plant seam-call` parsed unit 19's call as spelled through `tools/memory-tree/reuse_entries.py#build_parser`, `propose` exited 0 and printed `wrote memory/builds/tFix/build/2026-12-06-build-TOOL-tFix-1-reuse-proposal-alpha-1.md · part alpha.1`; the record names `memory/map/features/alpha.1.reuse.toml`, and its `toml` fence parses to the tag `unit.reuse.alpha.1` and the `reuse.tag` `feature.alpha`; PASS (DERIVED by the criterion's own command). The record's fence holds the part's content and the record's body line and apply command name its file, so "the fenced part names" is read as that pair (DERIVED: `tools/memory-tree/reuse_entries.py#render_proposal_record`). The New arm's failing case was staged in process: with `--feature` put back to unit 1's bare-only form (`nargs` 0), `run_fixture('seam-call')` printed `… does not parse` and `fixture seam-call · FAIL`, exit 1; with `tools/memory-tree/reuse_entries.py#derive_part_name` patched to read no feature, the plant printed FAIL (DERIVED from the builder's probe). OWED: the arm seen RED at the close.
- AC2 — `beta-1` — the same plant ran the call with `--name beta-1`: `refused · --name beta-1 names no part of --feature alpha: …`, exit 2, the build's proposal records and the fixture's map unchanged; PASS (DERIVED by the criterion's own command). OWED: the arm seen RED at the close.
- AC3 — `--name alpha.1` — the plant ran the call twice: the first wrote `…-reuse-proposal-alpha-1.md`, the second exited 2 printing `refused · memory/builds/tFix/build/2026-12-06-build-TOOL-tFix-1-reuse-proposal-alpha-1.md exists`, and `--name alpha.1` after it exited 2 naming the same record, the record's bytes unchanged; PASS (DERIVED by the criterion's own command). OWED: the arm seen RED at the close.
