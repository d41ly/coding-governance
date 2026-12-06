# memory-tree backlog — per-build asks, and the family files that are their views

```toml
feature = "memory-tree-backlog"
title = "The backlog in both modes: authored family shards, or asks filed per build with generated family views"
status = "shipped"
streams = ["tooling"]
decisions = ["TOOL-dDerivedDocket-19", "TOOL-dDerivedDocket-33", "TOOL-dDerivedDocket-34"]

stage = ["none"]

[claims]
gate-legs = []
kits = []
git-hooks = []
harness-hooks = []
workflow-scripts = []
skill-engines = []
rendered-skills = []
gotcha-classes = []
guides = []
backlog-shards = ["DEPL.md", "KICK.md", "PLAY.md", "TOOL.md"]
lexicon-verbs = []
[paths]
globs = [
  "tools/memory-tree/backlog.py",
  "tools/memory-tree/migrate_backlog.py",
  "tools/memory-tree/transition_audit.py",
  "memory/backlog/*.md",
  "memory/builds/*/BACKLOG.md",
]
```

Prose: memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-memory-tree-backlog.md

## Reuse affordance

seam: `gen_build_index.py --asks --json` — reuse for reading ask status from a program; extend via the pinned field names `build_ask_row` returns.
seam: `backlog.extract_row` — reuse for classifying any backlog line; extend via a new verb constant, which the drift arm then requires a README line for.
