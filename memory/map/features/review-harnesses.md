# review-harnesses — the workflow scripts, and the trust accounting they do or do not carry

```toml
feature = "review-harnesses"
title = "Workflow review harnesses — one pipeline, three implementations, one hardened"
status = "shipped"
streams = ["tooling"]
decisions = []

stage = ["step.plan", "step.design", "step.build", "step.test", "step.deploy"]

[claims]
gate-legs = [
  "workflow script syntax",
  "review-join ban (no ref-keyed join)",
  "review-join self-test",
  "spec-audit opt-in pack self-test",
  "review-replay selftest",
  "tier2-review self-test",
  "unattended-build self-test",
]
kits = []
git-hooks = []
harness-hooks = ["PreToolUse tools/workflows/spec-audit-optin.js"]
workflow-scripts = [
  "check-review-join.js",
  "check-workflow-syntax.js",
  "drift-audit-code.js",
  "drift-audit-code.template.js",
  "drift-audit-state.js",
  "drift-audit-state.template.js",
  "orient-counterfactual.js",
  "script-views.js",
  "spec-audit-optin.js",
  "tier2-review.js",
  "tier2-review.template.js",
  "unattended-build.template.js",
]
skill-engines = []
rendered-skills = []
gotcha-classes = ["degradation-known-but-unreported.md", "node-check-is-not-a-syntax-gate.md", "observed-by-claim-no-arm-discharges.md", "test-oracle-read-from-a-historical-sha.md",
  "portability-sweep.md", "topology-sweep.md", "adopter-migration-sweep.md", "read-allowlist-admits-a-writing-option.md",
  "record-omits-a-figure-its-spec-names.md"]
guides = []
backlog-shards = []
lexicon-verbs = []
[paths]
globs = [
  "tools/workflows/*",
]
```

Prose: memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-review-harnesses.md

## Reuse affordance

seam: tier2-review.js — reuse as the reference implementation of the pipeline and of every trust
counter; extend by copying a guard together with the comment naming the unit that earned it, because
the provenance is the only thing that stops the guard being deleted as noise later.
seam: check-review-join.sh — reuse for a source-level absence assertion over the harness population.
It no longer HOLDS a predicate: it selects the population and delegates to `check-review-join.js`,
so extend it by adding a rule to the hook and a member to that closed set, never by re-implementing
one here. Literal blanking is load-bearing and lives in the hook, because the reference harness
necessarily spells the banned expression while documenting it.
seam: script-views.js — reuse as the single scanner for any fan-out rule that must reach an inline
script; extend by delegating from a file gate rather than re-implementing, the way
check-verifier-fanout.sh already does.
seam: check-protocol-parity.test.sh — reuse as this kit's ONLY renderer, and as the leg that grades
what it rendered; extend by adding a `PAIRS` row and a `rendered` rule in `kit.toml`, never by
writing a second renderer. A template in the kit dir with no row reds, so a new one cannot ship
ungraded. A token only some templates carry is resolved PER PAIR: an unanswered probe skips, by name
and out loud, only the pairs whose template needs it, so a new token cannot cost an install the
pairs that never use it (`TOOL-dPolishedVitrine-1`, round 1 F3).
