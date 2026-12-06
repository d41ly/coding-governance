# run-gates-turnstile — how many gate bars a host admits, and what two concurrent bars share

```toml
feature = "run-gates-turnstile"
title = "The host turnstile: the slots that admit gate bars, the docs key beside them, and the files two concurrent bars share"
status = "shipped"
streams = ["tooling"]
decisions = ["TOOL-aFrugalTurnstile-5", "TOOL-aPairedSlots-1", "TOOL-aPairedSlots-2",
  "TOOL-aPairedSlots-3", "TOOL-aPairedSlots-4", "TOOL-aPairedSlots-5", "TOOL-aPairedSlots-6",
  "TOOL-aPairedSlots-7", "TOOL-aPairedSlots-9", "TOOL-dDerivedDocket-64"]

stage = ["step.test"]

[claims]
gate-legs = ["run-gates turnstile"]
kits = []
git-hooks = []
harness-hooks = []
workflow-scripts = []
skill-engines = []
rendered-skills = []
gotcha-classes = ["record-file-read-by-line-position.md", "overlap-judged-from-the-invocation-interval.md",
  "predicate-bounded-by-its-own-count.md", "invariant-held-on-one-admission-path.md",
  "floor-left-below-the-arms-it-guards.md", "allocation-knob-without-a-ceiling.md",
  "beacon-published-before-it-is-complete.md"]
guides = []
backlog-shards = []
lexicon-verbs = []
[paths]
globs = [
  "tools/run-gates/run-gates.sh",
  "tools/run-gates/gate-profiles.txt",
  "tools/run-gates/run-gates.turnstile.test.sh",
]
```

Prose: memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-run-gates-turnstile.md

## Reuse affordance

seam: `GATE_TURNSTILE_DIR` — reuse whenever a harness must run real bars against a private turnstile;
extend by pointing it at a fixture directory, never by adding a second lock.
