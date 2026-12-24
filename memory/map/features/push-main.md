# push-main — the lander and the pre-push hook that gates every default-branch push

```toml
feature = "push-main"
title = "the lander that reconciles, gates and pushes the default branch, and the pre-push hook that refuses any default-branch push it did not gate"
status = "shipped"
streams = ["tooling"]
decisions = ["TOOL-aLeasedGauntlet-1", "TOOL-dLoggedFlight-4", "TOOL-dDerivedDocket-26",
  "TOOL-aSignalledHook-1"]

stage = ["step.test"]

[claims]
gate-legs = ["pre-push self-test", "push-main self-test"]
kits = []
git-hooks = ["pre-push"]
harness-hooks = []
workflow-scripts = []
skill-engines = []
rendered-skills = []
gotcha-classes = ["signal-killed-hook-reads-as-success.md", "failed-stage-reads-as-nothing-staged.md",
  "a-combined-diff-read-as-what-a-merge-changed.md", "local-identity-written-to-a-published-ref.md",
  "one-failed-poll-ends-a-bounded-wait.md", "held-now-read-as-held-throughout.md",
  "remembered-state-used-past-its-own-expiry.md",
  "verdict-reads-unpinned-git-settings.md"]
guides = []
backlog-shards = []
lexicon-verbs = []
[paths]
globs = [
  "tools/push-main.sh",
  "tools/push-main.test.sh",
  ".githooks/pre-push",
  ".githooks/pre-push.test.sh",
]
```

Prose: memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-push-main.md

## Reuse affordance

seam: `write_refusal` in `.githooks/pre-push` — reuse for any new reason the hook refuses a push;
extend via a token and its run-log decision in its one `case`, which `derive_push_failure` in the
lander reads without a code change.

seam: the verdict-file set (`pre-push-refusal`, `pre-push-bar`, `pre-push-allow`) — reuse for any new
verdict the lander needs from the hook; extend via a fourth file cleared at the same two sites, never
a word parsed out of the push's output.
