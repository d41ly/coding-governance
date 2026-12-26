# playbook mode — the `recipe` authorization discipline and its validity gate

```toml
feature = "playbook-mode"
title = "A third authorization mode for repeatable content, and the playbook it follows"
status = "building"
streams = ["tooling"]
decisions = []

stage = ["step.test"]

[claims]
gate-legs = ["playbook validity gate", "playbook set check"]
kits = []
git-hooks = []
harness-hooks = []
workflow-scripts = []
skill-engines = []
rendered-skills = []
gotcha-classes = []
guides = ["PLAYBOOK-TEMPLATE.md"]
backlog-shards = []
lexicon-verbs = []
[paths]
globs = [
  "tools/unattended/check-playbook.sh",
  "tools/unattended/check-playbook.test.sh",
  "tools/unattended/PLAYBOOK-TEMPLATE.template.md",
  "tools/unattended/playbook.fixture.md",
  "tools/unattended/fixture-pieces/",
  "tools/unattended/fixture-records/",
]
```

Prose: memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-playbook-mode.md

## Reuse affordance

seam: `check-playbook.sh` canon derivation — reuse for any gate whose vocabulary must come from a
  shipped document rather than a constant; extend via the template's section table, which is the one
  place the canon is written.
seam: the leg's staged-break self-test — reuse for any new gate; extend via `probe`, which asserts
  BOTH the check number and the branch message, so a wrong arm firing and a drifted message are
  distinguishable failures rather than one green.
seam: the tracked FIXTURE pattern — reuse for any leg whose population can legitimately be empty in
  the repo that ships it; extend by shipping one conforming instance so the empty-population refusal
  is a real state rather than the ordinary one.
