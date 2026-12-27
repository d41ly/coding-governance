# improve — is one commit a proven improvement over its parent

```toml
feature = "improve"
title = "One command that runs a commit's old and new code over the same inputs and says whether it is proven smaller, faster or cheaper to run, with a planted red for each gate file it touches"
status = "shipped"
streams = ["tooling"]
decisions = ["TOOL-aHonedEdge-1"]

stage = ["step.build", "step.test"]

[claims]
gate-legs = ["improve selftest"]
kits = ["improve"]
git-hooks = []
harness-hooks = []
workflow-scripts = []
skill-engines = []
rendered-skills = []
gotcha-classes = []
guides = []
backlog-shards = []
lexicon-verbs = []
[paths]
globs = ["tools/improve/**"]
```

Prose: memory/builds/aHonedEdge/build/2026-12-27-build-TOOL-aHonedEdge-1-dossier-improve.md

## Reuse affordance

seam: `prove.measure_commit` — reuse for any question of whether one commit leaves behaviour alone and improves a
count, a time or a size; extend via a key of its result, never a second grader.

seam: `prove.run_command` — reuse for the processes a Python command starts and the files it opens, per path; extend via
the observer's rows, never a second audit hook.
