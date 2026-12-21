# session kickoff — one engine, one manifest, and the list they both read

```toml
feature = "session-kickoff"
title = "the /session-kickoff engine, its project manifest, and the ratchet that keeps the manifest true"
status = "shipped"
streams = ["kickoff"]
decisions = []

stage = ["step.plan", "step.design", "step.build", "step.test", "step.deploy"]

[claims]
gate-legs = ["kickoff engine size <=18KiB"]
kits = []
git-hooks = []
harness-hooks = ["SessionStart skills/session-kickoff/manifest-check.sh"]
workflow-scripts = []
skill-engines = []
rendered-skills = []
gotcha-classes = ["shipped-checker-edit-is-an-adopter-contract-change.md", "msys-grep-counts-cr-on-every-line.md",
  "global-set-and-never-read.md", "remedy-probe-opens-an-unchecked-path.md",
  "remedy-offered-before-the-check-that-refuses-it.md"]
guides = ["SESSION-KICKOFF.md"]
backlog-shards = []
lexicon-verbs = []
[paths]
globs = [
  "memory/guides/SESSION-KICKOFF.md",
]
```

Prose: memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-session-kickoff.md

## Reuse affordance

seam: manifest-check.sh `--locations` — reuse the shape whenever two or more readers need the same
list and one of them is a document. Declare the list once in the script that enforces it, expose a
read-only verb that prints it and exits 0 before any environment probe, and have every document
invoke the verb instead of restating the list. A print-only verb adds no failure branch, so it costs
nothing against a harness meta-gate that counts them, and the not-found message can be BUILT from the
same array the search walks — which is what makes it impossible for the error to describe a different
list than the one that was searched.
