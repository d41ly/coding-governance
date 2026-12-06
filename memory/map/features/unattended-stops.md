# unattended-stops — how a run pauses, who drives it, and which processes are its own

```toml
feature = "unattended-stops"
title = "The unattended run's stops: HELD, the lease and the process ledger"
status = "building"
streams = ["tooling"]
decisions = ["TOOL-dDerivedDocket-4", "TOOL-dDerivedDocket-28"]

stage = ["none"]

[claims]
gate-legs = []
kits = []
git-hooks = []
harness-hooks = []
workflow-scripts = []
skill-engines = []
rendered-skills = []
gotcha-classes = ["liveness-negative-from-another-population.md", "orchestrator-hand-off-owed-a-disposition.md",
  "an-attested-count-must-count-what-the-grader-counts.md", "a-spec-run-close-owes-the-closing-review-override.md",
  "boundary-arm-sits-past-its-margin.md"]
guides = []
backlog-shards = []
lexicon-verbs = []
[paths]
globs = [
  "tools/unattended/unattended.sh",
  "tools/unattended/STOPS.template.md",
  "memory/guides/UNATTENDED-STOPS.md",
  ".unattended.conf",
]
```

Prose: memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-unattended-stops.md

## Reuse affordance

seam: `run_bounded` — reuse for any project-declared command a verb must bound and be able to reap after its session dies; extend by calling it, which records the process with no code of the caller's; a verb that overlaps several bounded commands calls its two halves instead, `init_bounded` to start and record each and `read_bounded` to read each where its answer is read, as `--preflight`'s four probes do (`TOOL-aBriskPreflight-4`).
