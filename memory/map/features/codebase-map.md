# codebase-map — the self-verifying feature/inventory map

```toml
feature = "codebase-map"
title = "Codebase map — CI-verified inventory claims + the reuse recall index"
status = "shipped"
streams = ["tooling"]
decisions = []

stage = ["step.build", "step.test"]

[claims]
gate-legs = ["codebase-map coverage + freshness", "codebase-map gate coverage", "codebase-map kit selftest", "codebase-map adopter e2e"]
kits = ["codebase-map"]
git-hooks = []
harness-hooks = []
workflow-scripts = ["experiment.js", "experiment.template.js"]
skill-engines = []
rendered-skills = []
gotcha-classes = ["refinement-replaces-the-rule-it-refines.md", "tree-removal-path-from-an-unvalidated-input.md"]
guides = []
backlog-shards = []
lexicon-verbs = []
[paths]
globs = [
  "tools/codebase-map/*",
  "memory/map/*",
  ".codebase-map.conf",
]
```

Prose: memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-codebase-map.md

## Reuse affordance

seam: map_lib — reuse for dossier/baseline parsing, path attribution, dossier freshness
(`measure_dossier_staleness`), deterministic rendering, coverage asserts and fan-in ranking; extend
via a new helper in `map_lib.py` plus its case in `selftest.py`.
seam: map_extractors.EXTRACTORS — reuse for declaring a new enumerable surface of this repo; extend
via a new key whose callable fails closed, then claim its keys in a dossier.
