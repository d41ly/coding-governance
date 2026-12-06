# policy — one file for a repository's policy, and the catalogue that is its schema

```toml
feature = "policy"
title = "The policy file .governance/policy.toml, the policy kit's catalogue that is its schema, the value check and shape audit over them, and the shrink-only list of keys that carry no summary or usage"
status = "shipped"
streams = ["tooling"]
decisions = ["TOOL-dGroundRules-1"]

stage = ["step.test"]

[claims]
gate-legs = ["policy check", "policy fixtures"]
kits = ["policy"]
git-hooks = []
harness-hooks = []
workflow-scripts = []
skill-engines = []
rendered-skills = []
gotcha-classes = ["check-grades-one-layer-of-a-layered-config.md", "off-switch-leaves-new-output-standing.md",
  "budget-row-not-remeasured-after-added-arms.md", "kit-argument-dropped-at-an-inner-call.md"]
guides = []
backlog-shards = []
lexicon-verbs = []
[paths]
globs = ["tools/policy/**", ".governance/policy.toml", ".governance/policy.json", "help/policy.md"]
```

Prose: memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-policy.md

## Reuse affordance

seam: `policy.check_value` — reuse for any question of whether a value is one a policy key admits;
extend via a new `type` in the `allowed` grammar, never a second value checker.

seam: `policy.scan_keys` — reuse for any walk of a parsed policy document to its graded keys and the
catalogue rows naming them; extend via the row matcher `read_catalogue_row`, never a joined-string compare.

seam: `tools/policy/policy.py#resolve` — reuse for any read of a policy key's value, at the landed revision or a
named one, parsed and never sourced; extend via a step named in `RESOLUTION_ORDER`, never a second
order, a second reader or a working-tree read.

seam: `tools/policy/policy.py#validate` — reuse for any verdict on a whole policy file's text, problems with their
lines; extend via `check_value` for a value rule, never a second judge, and never read a default
for text it refuses (`read_last_valid_value` is the one fallback).

seam: `policy.render_mirror` — reuse for any copy of the policy a non-Python consumer reads; extend
via the keys and blob fields of the one render, never a second renderer or a hand-edited mirror.

seam: `policy-mirror.js readPolicy` — reuse for any read of a policy key from JavaScript; extend via
its evaluation order, never a read of the working-tree mirror or a JavaScript port of the ladder.
