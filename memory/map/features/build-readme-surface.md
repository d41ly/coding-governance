# build README surface — the slot contract, the heading canon and the four generated regions

```toml
feature = "build-readme-surface"
title = "A build README is mostly generated, and its authored slots are positional and named"
status = "shipped"
streams = ["tooling"]
decisions = []

stage = ["step.test"]

[claims]
gate-legs = ["build README slot contract"]
kits = []
git-hooks = []
harness-hooks = []
workflow-scripts = []
skill-engines = []
rendered-skills = []
gotcha-classes = ["check-format-grades-two-populations.md"]
guides = []
backlog-shards = []
lexicon-verbs = []
[paths]
globs = [
  "tools/memory-tree/gen_build_index.py",
]
```

Prose: memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-build-readme-surface.md

## Reuse affordance

seam: `apply_region(text, region, path, mark_open, mark_close)` — splice a marker-delimited region in
any authored markdown file, with three refusals (no pair, more than one pair, inverted order) that
name the pair they were called with.
seam: `slot_violations(text, path)` — the two-trigger slot walk, returning `(line, reason)` pairs.
seam: `GEN_REGIONS` — the canonical order of the four generated regions; appending an entry registers
a new region for both creation and rendering.
