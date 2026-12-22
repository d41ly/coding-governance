# playbook — the governance template, its companions, and the gates that hold their claims

```toml
feature = "playbook"
title = "The governance playbook — the shipped template + companions, and the gates over their claims"
status = "shipped"
streams = ["playbook", "tooling"]
decisions = ["TOOL-aSiftedPlaybook-1"]

stage = ["step.test"]

[claims]
gate-legs = ["template size gate selftest", "playbook parity", "playbook parity selftest", "playbook render wiring", "agent-instructions wiring", "playbook render selftest", "charter size", "micro-format definitions", "micro-format gate selftest", "line length", "line-length gate selftest", "layer dependencies (the core never depends on an expansion)", "instruction units (schema, one fact)", "instruction render (one renderer of record)", "help reference pages", "instruction units selftest", "instruction edits (manifest checks)", "instruction edits selftest", "tags (the resolver's checks)", "positional (the citation check alone)", "tags positional selftest", "tags bundle selftest", "edges (every declared edge parses, is registered and resolves)", "edge cardinality (per source and per target, over the merged tree)", "writing practice (records and units)", "one-owner", "core meta-check", "core kinds", "core skills conformance", "core practices conformance", "core selftest", "instruction ladder (level is the one term)", "instruction grammar (statement types, provenance lock)", "instruction envelopes", "code record", "adopt instructions selftest"]
kits = ["playbook"]
git-hooks = []
harness-hooks = []
workflow-scripts = []
skill-engines = []
rendered-skills = []
gotcha-classes = ["fixture-value-equals-the-fallback-it-must-tell-apart.md", "path-list-input-read-as-options.md", "splitlines-cuts-a-record-at-a-unicode-break.md"]
guides = []
backlog-shards = []
lexicon-verbs = []
[paths]
globs = [
  "tools/check-template-size.sh",
  "tools/check-template-size.test.sh",
  "tools/template-size-highwater.txt",
  "tools/check-playbook-parity.sh",
  "tools/check-playbook-parity.test.sh",
  "memory/project/playbook-kit-waivers.txt",
  "tools/template-size-limits.txt",
  "tools/playbook/*",
]
```

Prose: memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-playbook.md

## Reuse affordance

seam: check-template-size.sh subject resolution — reuse for gating ANY file's byte size on the
merge bar without writing a sibling script; extend via one `tools/gate-legs.json` entry naming the
subject alone, one row in `tools/template-size-limits.txt` giving its ceiling and the reason for
it, one `[[cap]]` row in `tools/policy/caps.toml` naming the subject by the same key with a
`limits:` home and `ships = false`, because the gate is a registry exemption no install holds and
`budgets-ships-join` reds a row whose flag disagrees, and one `--bump` to seed its high-water row. A limits row with no census row is
read by nothing, and `arm_cap_census` names it. The limit is no longer passed positionally —
that spelling was this affordance's own text until the declaration replaced it.
seam: the high-water record — reuse for pricing growth in any tracked artifact where a fixed
threshold is either silent or permanently red; extend via a `<path>\t<bytes>` row, remembering that
`--bump` writes the key through the same derivation the reader uses, so a new consumer needs an arm
comparing its key to a LITERAL.
