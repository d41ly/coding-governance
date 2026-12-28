# improve — where to look for an improvement, and is one commit a proven one

```toml
feature = "improve"
title = "A command that runs a commit's old and new code over the same inputs and says whether it is proven smaller, faster or cheaper to run, with a planted red for each gate file it touches, one that ranks the code files of a range by where to look, and one that runs the improvement step a build can owe before its closing review"
status = "shipped"
streams = ["tooling"]
decisions = ["TOOL-aHonedEdge-1", "TOOL-aHonedEdge-2", "TOOL-aHonedEdge-3"]

stage = ["step.build", "step.test"]

[claims]
gate-legs = ["improve selftest"]
kits = ["improve"]
git-hooks = []
harness-hooks = []
workflow-scripts = []
skill-engines = []
rendered-skills = []
gotcha-classes = ["added-witness-vetoes-a-sufficient-one.md", "batch-staged-without-its-graded-base.md", "composed-name-escapes-a-name-search.md", "normaliser-hides-a-changed-figure.md", "policy-answer-frozen-at-an-earlier-step.md", "printed-remedy-discards-unchecked-work.md", "refusal-counted-as-a-finding.md", "rule-driven-below-its-call-site.md", "values-compared-without-their-place.md"]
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

seam: `measure.measure_range` — reuse for which code files of a range to look at first and why; extend via a row of
`LIMITS` and its reading, never a second ranking.

seam: `improve.derive_answer` — reuse for whether a build owes the improvement step; extend via a row of its answer, never
a second reader of the README key.
