# unattended — the run that merges and pushes with no owner turn

```toml
feature = "unattended"
title = "Unattended runs — a mandate on disk, not a block of chat"
status = "shipped"
streams = ["tooling", "playbook", "kickoff", "deployer"]
decisions = ["TOOL-aOrientedCast-22"]

stage = ["step.plan", "step.design", "step.build", "step.test", "step.deploy"]

[claims]
gate-legs = ["unattended kit gate", "unattended skill wiring", "pass-order history", "brief-recorded", "unattended protocol size", "unattended skill size", "driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)"]
kits = ["unattended"]
git-hooks = []
harness-hooks = []
workflow-scripts = ["plan-streams.js", "plan-streams.template.js", "unattended-build.js", "unattended-unit.js", "unit-harness-probe.js"]
skill-engines = ["session-kickoff"]
rendered-skills = ["unattended"]
gotcha-classes = ["reflowed-prompt-string-reads-as-a-deleted-stop.md", "text-mode-read-eats-a-bare-cr.md",
  "path-identity-compared-by-its-spelling.md", "remedy-rewrites-the-sha-a-record-is-keyed-on.md",
  "new-record-overwrites-the-one-of-its-name.md",
  "assertion-between-two-derived-values.md", "second-implementation-is-not-a-second-opinion.md",
  "inputs-inside-the-subjects-reach.md", "fixture-inherits-ambient-machine-state.md",
  "borrowed-seed-inherits-its-head-state.md", "bounded-through-a-pipe-is-unbounded.md",
  "status-set-in-a-subshell.md", "id-matched-as-a-substring.md", "containment-tested-one-way.md",
  "structured-record-split-on-whitespace.md", "staged-break-substitutes-a-synthetic-value.md",
  "spec-names-code-its-base-lacks.md", "two-guards-one-question-two-answers.md",
  "process-creation-is-the-suite-cost.md", "trace-profile-measures-itself.md",
  "fallback-fabricates-the-passing-value.md", "two-readers-of-one-config-one-re-derived.md",
  "destructive-step-before-its-precondition.md", "line-count-reads-empty-capture-as-one.md",
  "guard-fed-the-value-it-supersedes.md", "witness-graded-against-a-fact-written-after-it.md",
  "porcelain-diff-names-a-rename-by-its-destination.md", "a-helper-extraction-blinds-a-per-function-rule.md",
  "agent-output-interpolated-into-an-instruction.md", "fixed-base-assumes-one-commit-per-pass.md",
  "refusal-branch-with-no-arm.md", "trailer-parse-reads-only-the-final-block.md",
  "usage-exit-list-lags-its-function.md", "header-rationale-contradicts-the-registration.md",
  "retired-name-reintroduced-by-a-fix-pass.md"]
guides = ["UNATTENDED-PROTOCOL.md", "UNATTENDED-VERBS.md", "UNATTENDED-STOPS.md", "UNATTENDED-ASKS.md"]
backlog-shards = []
lexicon-verbs = []
[paths]
globs = [
  "tools/unattended/*",
  "memory/guides/UNATTENDED-*.md",
  ".unattended.conf",
]
```

Prose: memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-unattended.md

## Reuse affordance

seam: `.unattended.conf` — the project declaration surface. Anything that needs to know this repo's
lander, merge bar, wiring check, bypass ban, scheduler tool names or authorizing token reads it from
here rather than re-deriving or hardcoding. `AUTH_PARAM` and `ANCHOR_SCOPE` read a BLANK
declaration as the kit default, not "off". `PHASES_EXTRA` and `DOD_EXTRA` are the sanctioned
extension points; the core sets are not editable from the project layer.
