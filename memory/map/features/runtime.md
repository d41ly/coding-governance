# runtime — the one act launcher, and the spike that measured what it launches

```toml
feature = "runtime"
title = "The one act launcher, launch_act, which turns an act's work order into a claude -p argv under the backend runtime.spawn-backend names, and the platform spike whose measured rows the in-flight ledger and the admission queue arm on"
status = "shipped"
streams = ["tooling"]
decisions = ["TOOL-dWellOiledMachine-1"]

stage = ["step.build", "step.test"]

[claims]
gate-legs = ["runtime selftest", "runtime points registry", "runtime next tails", "runtime bindings fixtures", "runtime session-binding fixtures", "runtime hook-cap fixtures", "runtime workspace fixtures", "runtime graph fixtures", "runtime lifecycle fixtures", "runtime limits fixtures", "runtime owner fixtures", "runtime progress fixtures", "runtime waits fixtures", "commit keys name their act", "commit-keys selftest"]
kits = ["runtime"]
git-hooks = ["prepare-commit-msg"]
harness-hooks = ["SessionStart tools/runtime/session-binding.sh", "SessionStart tools/runtime/session-tick.sh", "PreCompact tools/runtime/session-binding.sh", "SubagentStop tools/runtime/pyrun.sh", "PostToolUse tools/runtime/map-reads.js",
  "PostToolUse tools/runtime/mail-notice.js", "PreToolUse tools/runtime/breaker-gate.js", "PreToolUse tools/runtime/gate-guard.js", "Stop tools/runtime/stop-guard.js", "StopFailure tools/runtime/stall-recorder.js"]
workflow-scripts = []
skill-engines = []
rendered-skills = []
gotcha-classes = ["prefix-allowance-guard-speaks-one-shell.md",
  "tip-equality-where-containment-is-meant.md"]
guides = []
backlog-shards = []
lexicon-verbs = []
[paths]
globs = [
  "tools/runtime/**",
]
```

Prose: memory/builds/dWellOiledMachine/build/2026-12-19-build-TOOL-dWellOiledMachine-1-dossier-runtime.md

## Reuse affordance

seam: `launch.py launch_act` — reuse for starting any act's role agent; extend via the work order's
fields and `build_headless_argv`, never a second argv builder.
seam: `launch.py argv` — reuse for a caller in another kit that needs the headless argv; extend via its
`--settings` mapping, joined into the one flag rather than added beside it.
