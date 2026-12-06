# unattended-mandate — what authorizes a run, and what it was pointed at

```toml
feature = "unattended-mandate"
title = "The unattended run's authorization: the observed anchor and the ask mandate"
status = "building"
streams = ["tooling"]
decisions = ["TOOL-aStandingWrit-2", "TOOL-dNarrowedAnchor-1", "TOOL-dDerivedDocket-19", "TOOL-aHomedAnchor-1"]

stage = ["none"]

[claims]
gate-legs = []
kits = []
git-hooks = []
harness-hooks = []
workflow-scripts = []
skill-engines = []
rendered-skills = []
gotcha-classes = ["a-merged-in-check-can-refuse-a-pinned-record.md", "concurrent-runs-are-announced-not-refused.md", "inherited-git-dir-pins-the-work-tree-to-the-cwd.md"]
guides = []
backlog-shards = []
lexicon-verbs = []
[paths]
globs = [
  "tools/unattended/unattended.sh",
  "tools/unattended/check-unattended.sh",
  "tools/unattended/lib-unattended.sh",
  "memory/guides/UNATTENDED-PROTOCOL.md",
  "memory/guides/UNATTENDED-ASKS.md",
  ".unattended.conf",
]
```

Prose: memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-unattended-mandate.md

## Reuse affordance

seam: `asks:` — reuse for pointing a run at filed asks rather than a roster it writes itself; extend via `ASKS_CMD`'s `--tsv` columns.
