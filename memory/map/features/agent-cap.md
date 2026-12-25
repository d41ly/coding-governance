# agent-cap — the hooks kit: two PreToolUse guards, each one predicate over two modalities

```toml
feature = "agent-cap"
title = "PreToolUse guards — fan-out bounded across Workflow+Agent, scratch bounded across Bash+PowerShell"
status = "shipped"
streams = ["tooling"]
decisions = ["TOOL-aOrientedCast-21"]

stage = ["step.plan", "step.design", "step.build", "step.test", "step.deploy"]

[claims]
gate-legs = [
  "scratch-guard self-test",
  "format-guard self-test",
  "verifier fan-out",
  "verifier fan-out self-test",
  "review-protocol parity (kit vs dogfood)",
  "agent-cap restatement",
  "agent-cap restatement self-test",
  "hook destinations (every declared hook path ships)",
  "hook destinations self-test",
]
kits = ["hooks"]
git-hooks = []
harness-hooks = ["PreToolUse tools/hooks/scratch-guard.js", "SubagentStart tools/hooks/scratch-guard.js", "UserPromptSubmit tools/hooks/scratch-guard.js", "Stop tools/hooks/format-guard.js"]
workflow-scripts = ["check-verifier-fanout.js"]
skill-engines = []
rendered-skills = []
gotcha-classes = ["bash-c-multiline-flattens-under-msys.md", "held-suite-guard-misses-a-sibling-kit.md", "git-rm-cached-refuses-a-diverged-index-blob.md",
  "trailing-comma-counted-as-an-element.md",
  "allowlist-narrower-than-the-root-it-guards.md",
  "a-pair-exists-and-it-is-the-wrong-one.md",
  "a-view-fix-trades-one-blindness-for-another.md",
  "settings-edit-takes-effect-mid-session.md",
  "conf-value-interpolated-into-a-regex.md",
  "carried-forward-row-read-as-current.md",
  "caller-checked-but-not-its-argument.md",
  "command-guard-reads-one-spelling.md",
]
guides = ["REVIEW-PROTOCOL.md"]
backlog-shards = []
lexicon-verbs = []
[paths]
globs = [
  "tools/hooks/*",
  ".claude/hooks/scratch-guard.js",
  "tools/check-agent-cap-restatement.sh",
  "tools/check-agent-cap-restatement.test.sh",
  "tools/agent-cap-restatement-waivers.txt",
  "tools/workflows/check-verifier-fanout.sh",
  "tools/workflows/check-verifier-fanout.js",
  "tools/workflows/check-verifier-fanout.test.sh",
  "tools/workflows/check-protocol-parity.test.sh",
  "tools/workflows/REVIEW-PROTOCOL.template.md",
  "memory/guides/REVIEW-PROTOCOL.md",
]
```

Prose: memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-agent-cap.md

## Reuse affordance

seam: agent-cap.topLevelArgs — reuse whenever source text must be split into positional items (call
arguments, array elements, parameter lists) and the count matters; extend by calling it, never by
re-deriving `1 + count(commas)`, which reads a trailing comma as an item.
seam: agent-cap.boundedK — reuse to resolve a source token to an integer bound that is either a
literal or a file-bound constant never reassigned; extend by adding a CALL SITE, never a second
resolver, and note that it deliberately refuses an `<expr> || <int>` fallback as a bound.
seam: check-verifier-fanout.delegation — reuse the shape whenever a merge-bar gate and a live hook
must apply ONE rule: the gate builds the hook's payload and runs the hook, so there is never a second
implementation to drift.
