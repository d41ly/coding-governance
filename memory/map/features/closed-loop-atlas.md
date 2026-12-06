# closed loop atlas — the chain's build state, the page that states it, and the page kept current

```toml
feature = "closed-loop-atlas"
title = "The chain build state the schedule and the Closed Loop Atlas share, the page's stamp and stale check, and its regeneration on node d after main moves"
status = "shipped"
streams = ["tooling"]
decisions = ["TOOL-dTrackedAtlas-1", "TOOL-dTrackedAtlas-2", "TOOL-dTrackedAtlas-3",
  "TOOL-dTrackedAtlas-4"]

stage = ["step.plan", "step.deploy"]

[claims]
gate-legs = []
kits = []
git-hooks = []
harness-hooks = ["PostToolUse memory/builds/dTrackedAtlas/build/2026-11-19-build-TOOL-dTrackedAtlas-4-regen.js"]
workflow-scripts = []
skill-engines = []
rendered-skills = []
gotcha-classes = []
guides = []
backlog-shards = []
lexicon-verbs = []
[paths]
globs = [
  "memory/builds/dTrackedAtlas/build/2026-11-19-build-TOOL-dTrackedAtlas-1-build-state.py",
  "memory/builds/dTrackedAtlas/build/2026-11-19-build-TOOL-dTrackedAtlas-4-regen.js",
  "memory/builds/dTrackedAtlas/build/2026-11-19-build-TOOL-dTrackedAtlas-4-regen.json",
  "memory/builds/dClosedLoop/build/2026-10-16-build-PLAY-dClosedLoop-1-atlas.py",
  "memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-schedule.py",
]
```

Prose: memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-closed-loop-atlas.md

## Reuse affordance

seam: memory/builds/dTrackedAtlas/build/2026-11-19-build-TOOL-dTrackedAtlas-1-build-state.py#derive — reuse for any reader of chain build state; extend via a new field of its result.
