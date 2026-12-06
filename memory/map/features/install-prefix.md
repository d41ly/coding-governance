# install prefix — one declared home for every kit an adopter lands

```toml
feature = "install-prefix"
title = "dead paths in shipped text — the wrong-prefix half and the deleted-file half, and the two gates that hold them"
status = "shipped"
streams = ["tooling"]
decisions = []

stage = ["step.test"]

[claims]
gate-legs = [
  "install-prefix (shipped surface)",
  "install-prefix self-test",
  "dead-path carriers (deleted files still named)",
  "dead-path carriers self-test",
  "remote literals (kit code names no remote)",
  "remote literals self-test",
  "foreign-prefix parity (every self-test at three prefixes)",
]
kits = []
git-hooks = []
harness-hooks = []
workflow-scripts = []
skill-engines = []
rendered-skills = []
gotcha-classes = ["inline-marker-breaks-a-line-continuation.md",
  "a-spelling-change-strands-its-readers.md"]
guides = []
backlog-shards = []
lexicon-verbs = []
[paths]
globs = [
  "tools/check-install-prefix.sh",
  "tools/check-install-prefix.test.sh",
  "tools/run-gates/foreign-prefix.gov.test.sh",
  "tools/check-dead-paths.sh",
  "tools/check-dead-paths.test.sh",
  "memory/project/dead-path-waivers.txt",
  "tools/check-remote-literals.sh",
  "tools/check-remote-literals.test.sh",
]
```

Prose: memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-install-prefix.md

## Reuse affordance

seam: check-dead-paths.sh — reuse whenever a repo must forbid naming something it DELETED or
renamed away: derive the needle set from `git log --diff-filter=D` plus the source of every
`--diff-filter=R` row outside `memory/`, subtract every basename the tree still carries, and anchor
each half on its own frozen sentinel so an empty read reds instead of reporting clean. Extend by
widening the haystack; the sentinels are what stop it going quietly vacuous.

seam: check-install-prefix.sh — reuse whenever a repo must forbid a SPELLED path in files it ships
rather than in files it runs: derive the population from `git ls-files`, derive the alternation from
the tree, leave out only a file that matches its declared template whole, and grant no exception at
all. Extend by widening the population, never by relaxing the predicate.
