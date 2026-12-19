# row grammar — one id, one row per document (hygiene check 20)

```toml
feature = "row-grammar"
title = "Check 20: id collisions inside a single row document"
status = "shipped"
streams = ["tooling"]
decisions = []

stage = ["step.test"]

[claims]
gate-legs = ["row-grammar selftest", "marker contracts"]
kits = []
git-hooks = []
harness-hooks = []
workflow-scripts = []
skill-engines = []
rendered-skills = []
gotcha-classes = ["append-without-an-idempotence-key.md", "content-key-omits-a-supplied-input.md"]
guides = []
backlog-shards = []
lexicon-verbs = []
[paths]
globs = [
  "tools/memory-tree/row_grammar.py",
  "tools/memory-tree/tree_lib.py",
]
```

Prose: memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-row-grammar.md

## Reuse affordance

seam: `id_pattern(conf)` — reuse for building an id matcher from the DECLARED families rather than
importing the recall kit's grammar; extend via the `FAMILIES` key in `.memory-tree.conf`, which is the
one declaration this module and the index generator both read.
seam: `GENERIC_ID` — reuse for a vacuity precondition that must NOT be derived from the thing under
test; extend by widening the family character class, never by rebuilding it from the conf.
