# memory-tree merge driver — the row-keyed three-way merge for the authored indexes and each build's `BACKLOG.md`

```toml
feature = "memory-tree-merge-driver"
title = "Row-keyed merge driver for the authored indexes and each build's BACKLOG.md, and its view-against-shard refusal"
status = "shipped"
streams = ["tooling"]
decisions = []

stage = ["step.test"]

[claims]
gate-legs = ["row-keyed merge driver replay", "row-driver view refusal"]
kits = []
git-hooks = []
harness-hooks = []
workflow-scripts = []
skill-engines = []
rendered-skills = []
gotcha-classes = ["row-driver-emits-a-plausible-file-with-rows-missing.md"]
guides = []
backlog-shards = []
lexicon-verbs = []
[paths]
globs = [
  "tools/memory-tree/merge-rows.py",
  "tools/memory-tree/merge-rows.test.sh",
  "tools/lib/pyrun.sh",
]
```

Prose: memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-memory-tree-merge-driver.md

## Reuse affordance

seam: merge-rows.skeleton — reuse for any three-way merge where SOME lines must be merged by key and the rest positionally: project each input to a token list, let `git merge-file` merge that, key-merge the tokens separately, recombine. Extend via a second line-class predicate, never by re-deriving placement.
seam: pyrun.sh — reuse whenever a tool OUTSIDE `tools/run-gates/run-gates.sh` must run a python script (a git driver, a hook, an editor integration); extend by calling it, never by naming a launcher.
