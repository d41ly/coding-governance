# TOOL-dLinkedLibrary-105 — acceptance ledger

**Serves:** journal TOOL-dLinkedLibrary-105
**Caused-by:** TOOL-dLinkedLibrary-105

No merge bar, no self-test suite and no gate leg ran in this pass, and `gotchas.py --selftest` did not
run. Its probes ran on 2026-12-06 from base `67f0e0a8b61e09bb55e46b60de43fd0683aea138` on node a
(Windows), where the spec names node d: two scratch probes that build catalogues with
`tools/memory-tree/gotchas.py#_scratch` in a fixture repository under `%TEMP%` and run the kit's CLI
over them, and the CLI and the criteria's greps at the worktree root. Every line marked OWED is the
main loop's at the close, as are the legs of the spec's Gates section this ledger names nowhere else.

**Evidences:** TOOL-dLinkedLibrary-105
- AC1 — `bit at` — `gotchas.py --for-paths memory/builds/bOne/reviews/r.md tools/x/target.sh` over a scratch catalogue holding `a-rec`, anchored only on that record, and `b-tool`, anchored on the tool path, listed `- [ ] b-tool (path) · bit at tools/x/target.sh` first and `- [ ] a-rec (record) · bit at memory/builds/bOne/reviews/r.md` second, under the header `# by anchor specificity: 1 path · 0 directory · 0 basename · 1 record` (DERIVED from the builder's probe). OWED: the `New arm:` arm `TOOL-dLinkedLibrary-105 AC1` in `tools/memory-tree/gotchas.py#cmd_selftest` seen RED at the close, its staged breaks the record arm of `tools/memory-tree/gotchas.py#derive_anchor_tier` dropped and the `bit at` suffix dropped, and the `gotchas selftest` leg.
- AC2 — `gated` — `gotchas.py --check` over a scratch catalogue whose class `nf` names only `no/such/thing.sh` exited 1 printing the check-19 red (`doc.hygiene#the-check-catalog-all-in-tools-memory-tree-check-memory-hygiene-sh-this-file-is-the-prose-home`) that `memory/gotchas/nf.md` has no anchor that selects a tracked path and is not gated; a second scratch catalogue whose class names only that dead path, carries `gate: stub leg` and a plant `--observe` recorded `refused`, read `gated 1` in `--report` and exited 0 under `--check` with the advisory alone (DERIVED from the builder's probes). At the pass tip `python tools/memory-tree/gotchas.py --check` exited 0. OWED: the two `New arm:` arms `TOOL-dLinkedLibrary-105 AC2` in `tools/memory-tree/gotchas.py#cmd_selftest` seen RED at the close, their staged breaks S4's arm dropped from `tools/memory-tree/gotchas.py#cmd_check` and its `gated` exemption dropped, and the `gotchas selftest` and `memory hygiene` legs.
- AC3 — `Bit at` — `grep -c "| Class | Kind | Bit at | Universal | Description |" memory/gotchas/INDEX.md` printed 1 at the pass tip, the INDEX re-rendered by `gotchas.py --write`, and `gotchas.py --check` printed no check 17 line (DERIVED from the builder's probe).
- AC4 — `where it bit` — `grep -n "where it bit" tools/memory-tree/HYGIENE.template.md memory/HYGIENE.md` printed the catalogue's anchor paragraph in both files; `memory/HYGIENE.md` was re-rendered by `adopt-memory-tree.sh --render`, and its diff's changed lines equal the template's, check entry 19's red included (DERIVED from the builder's probe). OWED: the `kit/dogfood doc parity` leg.
