# TOOL-dLinkedLibrary-20 — acceptance ledger

**Serves:** journal TOOL-dLinkedLibrary-20
**Caused-by:** TOOL-dLinkedLibrary-20

No merge bar, no self-test suite and no gate leg ran in this pass. Its probes ran on 2026-12-06 from base
`4e98992092e0b0b48b1a8f4af9fe5fd7c0c30473` on node a (Windows), where the spec names node d, each at the
worktree root, before the edit and after it. Every line marked OWED is the main loop's at the close, as are
the legs of the spec's Gates section that this ledger names nowhere else.

**Evidences:** TOOL-dLinkedLibrary-20
- AC1 — `tomllib` — the criterion's one-liner over `tools/playbook/namespaces.toml` printed one pair, `selects` beside the source text S1 spells, and no second `feature` pair (DERIVED from the builder's probe).
- AC2 — `instructs=feature.codebase-map` — `tools/playbook/edge_grammar.py#main` with `--parse` over a scratch `site.md` holding that one line exited 1 at the base printing `is outside instructs's to [selects]`, and exited 0 after the edit printing the `instructs` edge to `feature.codebase-map` and `edges: green · 1 edge(s)` (PINNED, the builder's probe); `git diff --stat` from the base over the six readers the criterion names printed nothing (DERIVED from the builder's probe).
- AC3 — `check_namespace_joins` — a scratch probe opening the index as `tools/playbook/gov_tag.py#run_kit_verb` does, through `tools/playbook/tag_index.py#load_index`, `derive_context` and `load_view`, printed `tags: join feature · 35 unused, a descriptor (not red)` at the base (PINNED, the builder's probe), and after the edit `tags: join feature · selects · unarmed: no unit's scope names a feature tag, so no member is graded as selecting` with no red naming a `feature.` tag (DERIVED from the builder's probe). Run under the `py` launcher's Python, since the 3.12 `python` refused the extractor load in `tools/playbook/tag_index.py#load_extractors` for this out-of-kit probe; each run took under a minute on a warm index. OWED: the `tags` leg at the close.
- AC4 — `help/tags.md` — `git grep -n "feature" -- help/tags.md` prints the namespace table's `feature` row naming the map dossier's header and a unit's `scope`, and no line printing `none is written yet` or `feature` until a feature-tag anchor is written; the `selects` paragraph's example now names `session`, which `tools/playbook/namespaces.toml` does not register (DERIVED from the builder's probe).
- AC5 — `tools/playbook/README.md` — `git grep -n "feature" -- tools/playbook/README.md` prints the memory-layer sentence's `feature` clause naming each map dossier's header and `TOOL-dLinkedLibrary-20` as arming it as an instruction selector, and no line printing `until one is written` (DERIVED from the builder's probe).
