# memory-recall — offline retrieval over the memory tree, with a floor that can fail

```toml
feature = "memory-recall"
title = "Conf-driven retrieval over the memory tree, and a merge-bar floor over a committed question set"
status = "shipped"
streams = ["tooling"]
decisions = []

stage = ["step.plan", "step.design", "step.build", "step.test", "step.deploy"]

[claims]
gate-legs = [
  "memory-recall kit selftest",
  "memory-recall skill wiring",
  "recall floor",
  "recall floor arms",
]
kits = ["memory-recall"]
git-hooks = []
harness-hooks = ["PostToolUse tools/memory-recall/recall-opened.js"]
workflow-scripts = []
skill-engines = []
rendered-skills = ["memory-recall"]
gotcha-classes = ["anchor-literal-resolves-above-its-target.md"]
guides = []
backlog-shards = []
lexicon-verbs = []
[paths]
globs = [
  "tools/memory-recall/*",
  ".claude/skills/memory-recall/SKILL.md",
]
```

Prose: memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-memory-recall.md

## Reuse affordance

seam: `check-recall.py` — the shape for any gate that pins a MEASURED number over a matrix. Three
parts travel: the pin names a CELL as one token so value and coordinate cannot drift apart; the value
is derived from a worst case rather than read off today's run; and the arms prove each direction can
red ALONE, because two checks that only ever fail together are one check wearing two names.

seam: `recall-fixture.json` — the shape for a question set that must not be a tautology. Every
question carries a `from` naming the record a person wrote, and `--audit-fixture` measures
content-term overlap against the union of the target's homes, redding above a declared `OVERLAP_MAX`.
A fixture authored by reading what the index returns scores ~1.0 there.
