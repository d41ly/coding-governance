# spec tokens — a spec's machine-facing names resolve against the tree that owns them

```toml
feature = "spec-tokens"
title = "The joins that resolve a live spec's leg names, witness paths and line citations, refuse a bar invocation as an observation, owe a guarded leg its name, refuse a dossier claim the map cannot hold, and hold a hands-off edge to the sibling it names"
status = "shipped"
streams = ["tooling"]
decisions = []

stage = ["step.test"]

[claims]
gate-legs = ["spec tokens (a spec's own names resolve)", "spec tokens (the pass's own spec)", "spec-tokens self-test", "chain-packet self-test"]
kits = []
git-hooks = []
harness-hooks = []
workflow-scripts = []
skill-engines = []
rendered-skills = []
gotcha-classes = ["a-terminal-spec-named-by-a-pass-splits-the-waiver-joins.md", "compare-sides-read-a-moving-ref.md",
  "hot-path-reads-its-input-twice.md"]
guides = []
backlog-shards = []
lexicon-verbs = []
[paths]
globs = [
  "tools/check-spec-tokens.py",
  "tools/check-spec-tokens.test.sh",
  "tools/chain-packet.py",
  "tools/chain-packet.test.sh",
  "memory/project/spec-token-waivers.txt",
  "memory/project/ended-legs.txt",
]
```

Prose: memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-spec-tokens.md

## Reuse affordance

seam: the SKIP-AND-COUNT arm — reuse for any lint whose honest population is a subset of what it
can see; extend via the printed counter, which is what stops a scoped green row reading as full
coverage. The pattern is that the skipped count rides every run, not a comment.

seam: the shape-based exclusion set (`NOT_A_TOKEN`, `NOT_A_LEG`, `LEG_LINE`) — reuse for any join
over house-style markdown that must separate a machine-facing token from prose; extend by adding a
shape, never a waiver row, because a shape generalises to specs nobody has written yet.

seam: the ENDED-LEG record, `memory/project/ended-legs.txt`, which `read_ended_legs` reads: a live
spec dated on or before a leg's retirement keeps naming it, held by the leg's row, and a later spec
naming it is a hit. A row whose first cell is a path holds a DELETED path on the same terms in the
paths join, its successor a tracked path or `none`. Reuse when a unit retires a leg or deletes a path
an older live spec still names; extend by a row naming the date, the successor and the retiring unit,
and delete the row once the join reds it as `ENDED`.
