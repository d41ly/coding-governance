# process monitor — the only deadline in this repo that is not a checker's own

```toml
feature = "process-monitor"
title = "identify, report and kill the processes an agent session launched and forgot"
status = "shipped"
streams = ["tooling"]
decisions = ["TOOL-aReapedSpinner-8", "TOOL-aReapedSpinner-9", "TOOL-aReapedSpinner-10"]

stage = ["step.plan", "step.design", "step.build", "step.test", "step.deploy"]

[claims]
gate-legs = [
  "process-monitor wiring",
  "process-monitor census selftest",
  "process-monitor adopter selftest",
  "leak shapes (every leftover ends within its bound)",
]
kits = ["process-monitor"]
git-hooks = []
harness-hooks = ["SessionStart tools/process-monitor/procmon-hook.js", "PostToolUse tools/process-monitor/procmon-hook.js"]
workflow-scripts = []
skill-engines = []
rendered-skills = []
gotcha-classes = ["merge-keeps-both-sides-of-one-derivation.md", "refusal-message-prints-a-figure-its-check-does-not-compare.md", "vacuous-any-over-an-empty-input.md"]
guides = []
backlog-shards = []
lexicon-verbs = []
[paths]
globs = [
  "tools/process-monitor/**",
  ".process-monitor.conf",
]
```

Prose: memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-process-monitor.md

## Reuse affordance

seam: `scope.py derive_scope` — reuse the shape whenever a safety property is computed in one module
and consumed in another. It returns a MAPPING carrying a per-row `killable` flag, and `run_kill`
refuses a bare set outright rather than accepting the keys. That refusal exists because the flag WAS
silently discarded at both call sites once: the fence computed the answer correctly and the boundary
threw it away, making the caller's own session an acceptable kill target. Four of that build's
closing findings were the same shape — a property computed correctly and lost at a seam — so the
durable lesson is to make the boundary carry the property, and to refuse the flattened type at the
door rather than trusting each new caller to remember.
